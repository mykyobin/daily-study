"""push된 커밋을 노션 '매일 공부 기록' DB에 한 줄씩 추가한다.

커밋 1개 = 행 1개
- 한 일: 커밋 메시지 첫 줄
- 날짜: 커밋 날짜 (한국 시간)
- 태그: 커밋 머리말로 결정 ([BOJ]/[SWEA]/[PGS] → 알고리즘, [SQL] → SQL, [CS] → CS, [LOG] → 프로젝트)
- GitHub: 커밋 링크

머리말이 없는 커밋(README 수정 등)은 건너뛴다.
"""

import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo

NOTION_VERSION = "2022-06-28"
KST = ZoneInfo("Asia/Seoul")

TAGS = {
    "BOJ": "알고리즘",
    "SWEA": "알고리즘",
    "PGS": "알고리즘",
    "SQL": "SQL",
    "CS": "CS",
    "LOG": "프로젝트",
}
PREFIX = re.compile(r"^\[(\w+)\]")


def parse_commit(commit):
    """커밋 하나를 노션 행 정보로 바꾼다. 기록 대상이 아니면 None."""
    if not commit.get("distinct", True):
        return None
    title = commit["message"].splitlines()[0].strip()
    match = PREFIX.match(title)
    if not match or match.group(1).upper() not in TAGS:
        return None
    date = datetime.fromisoformat(commit["timestamp"]).astimezone(KST).date()
    return {
        "title": title,
        "date": date.isoformat(),
        "tag": TAGS[match.group(1).upper()],
        "url": commit["url"],
    }


def notion(method, path, token, body=None):
    req = urllib.request.Request(
        f"https://api.notion.com/v1/{path}",
        data=json.dumps(body).encode() if body else None,
        method=method,
        headers={
            "Authorization": f"Bearer {token}",
            "Notion-Version": NOTION_VERSION,
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as res:
        return json.load(res)


def already_saved(row, token, db_id):
    """같은 커밋 링크가 이미 있으면 True (워크플로를 다시 돌려도 중복 안 생기게)."""
    result = notion("POST", f"databases/{db_id}/query", token, {
        "filter": {"property": "GitHub", "url": {"equals": row["url"]}},
        "page_size": 1,
    })
    return bool(result["results"])


def save(row, token, db_id):
    notion("POST", "pages", token, {
        "parent": {"database_id": db_id},
        "properties": {
            "한 일": {"title": [{"text": {"content": row["title"]}}]},
            "날짜": {"date": {"start": row["date"]}},
            "태그": {"multi_select": [{"name": row["tag"]}]},
            "GitHub": {"url": row["url"]},
        },
    })


def main():
    with open(os.environ["GITHUB_EVENT_PATH"], encoding="utf-8") as f:
        event = json.load(f)

    rows = [r for r in map(parse_commit, event.get("commits", [])) if r]
    if not rows:
        print("기록할 커밋 없음")
        return

    token = os.environ.get("NOTION_TOKEN")
    db_id = os.environ.get("NOTION_DATABASE_ID")
    dry_run = os.environ.get("DRY_RUN") == "1"

    if dry_run or not (token and db_id):
        if not dry_run:
            print("::warning::NOTION_TOKEN 또는 NOTION_DATABASE_ID가 없어서 노션 기록을 건너뜀")
        for row in rows:
            print("[미리보기]", row)
        return

    failed = False
    for row in rows:
        try:
            if already_saved(row, token, db_id):
                print("이미 있음:", row["title"])
                continue
            save(row, token, db_id)
            print("기록함:", row["title"])
        except urllib.error.HTTPError as e:
            failed = True
            print(f"::error::{row['title']} 기록 실패 ({e.code}): {e.read().decode()}")
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
