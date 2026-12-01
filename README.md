# daily-study

매일 공부한 것을 기록하는 저장소입니다.
알고리즘, SQL, CS 공부와 프로젝트 개발 일지를 올립니다.

## 목표

- 알고리즘: 백준 12월까지 CLASS 1~2, 실버 진입 → 하반기 골드 / SWEA 병행
- SQL: SQLD 합격 (3월)
- CS: 운영체제 → 컴퓨터 구조 → DB → 네트워크
- 프로젝트: 매일 한 일과 판단 이유를 기록 (코드는 각 프로젝트 저장소에)

## 하루 루틴

- CS 책 1절
- SQL 1문제 + 알고리즘 1문제
- 주말: 알고리즘 2~3문제, 틀린 문제 다시 풀기, CS 정리

한 문제에 40분 넘게 막히면 풀이를 참고하고 다음 날 다시 풀어봅니다.

## 폴더

```
algorithm/      알고리즘 풀이 (baekjoon / swea / programmers)
sql/            SQL 문제 풀이
cs/             CS 정리 (os / architecture / database / network)
project-log/    프로젝트 개발 일지
templates/      정리 양식 (네 양식 모두 같은 머리말 사용)
scripts/        노션 기록 스크립트
```

## 커밋 메시지

- `[BOJ] 1000 A+B (Bronze V)`
- `[SWEA] 1204 최빈수 구하기 (D2)`
- `[PGS] 42576 완주하지 못한 선수 (Lv.1)`
- `[BOJ] retry 2839 설탕 배달 (Silver IV)`
- `[SQL] 모든 레코드 조회하기`
- `[CS] OS - 프로세스와 스레드`
- `[LOG] 프로젝트명 - 오늘 한 일`

## 노션 자동 기록

main에 push하면 GitHub Actions가 커밋마다 노션 공부 기록 DB에 한 줄씩 남깁니다.
머리말로 태그를 정합니다: `[BOJ]` `[SWEA]` `[PGS]` → 알고리즘, `[SQL]` → SQL, `[CS]` → CS, `[LOG]` → 프로젝트.
머리말이 없는 커밋은 기록하지 않습니다.

문제 본문은 올리지 않고 링크만 남깁니다. 코드와 풀이, CS 정리는 직접 작성했습니다.
