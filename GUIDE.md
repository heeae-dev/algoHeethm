# 쌍희 스터디 안내

[풀이 현황](README.md) · [커밋 태그](README.md#커밋-태그) · [개인 레포 관리·양식](PERSONAL.md) · [주간 문제 목록](https://github.com/heeae-dev/algoHeethm/issues)

매주 같은 백준 문제 7개를 풉니다. 하루에 몇 문제씩 풀지는 각자 정합니다.

## 한 주 일정

| 언제 | 할 일 |
|---|---|
| 월요일 | 둘 중 한 명이 Issues에 이번 주 문제 7개를 올립니다. |
| 풀이 중 | 30분간 고민해도 막히면 힌트를 봅니다. 해설을 본 문제는 다음 날 다시 풉니다. |
| 일요일까지 | README에서 서로의 풀이를 확인하고 리뷰할 문제를 하나씩 고릅니다. |
| 주간 모임 후 | 끝난 주차의 이슈를 닫습니다. |

**주간 모임은 60분입니다.** 진도 확인 10분 → 풀이 발표 각 10분 → 코드 리뷰 15분 → Python과 Java 구현 비교 10분 → 다음 주 준비 5분

## 주간 문제 등록

1. [Issues](https://github.com/heeae-dev/algoHeethm/issues)에서 **New issue**를 누릅니다.
2. 제목은 `[Week 01] 구현·문자열·배열 (1/4~1/10)` 형식으로 씁니다.
3. 본문에 기초 2문제, 기본 2문제, 응용·심화·복습 각 1문제의 링크를 넣고 **Create**를 누릅니다.
4. 바꾸고 싶은 문제가 있으면 댓글로 제안합니다. 둘이 정한 최종 목록은 본문에 반영합니다.

## 8주 커리큘럼

표의 숫자는 언어별 권장 문제 수입니다. 각자 편한 비율로 시작하고 4주차에 난이도를 조정합니다.

| 주차 | 알고리즘 | Java 연습 | Python / Java 권장 | 목표 난이도 |
|---|---|---|---|---|
| 1 | 구현·문자열·배열 | 입출력, String | 5 / 2 | B3~S5 |
| 2 | 정렬·완전탐색 | Arrays, ArrayList | 5 / 2 | B1~S4 |
| 3 | 스택·큐·덱·해시 | ArrayDeque, HashMap, HashSet | 4 / 3 | S5~S3 |
| 4 | 재귀·순열·조합·백트래킹 | 메서드, static | 4 / 3 | S4~S2 |
| 5 | DFS·BFS | 2차원 배열, 좌표 객체 | 3 / 4 | S3~G5 |
| 6 | 그리디·이분탐색·누적합 | Comparator, long | 2 / 5 | S4~G5 |
| 7 | DP·최단경로 기초 | PriorityQueue, 클래스 | 1 / 6 | S3~G4 |
| 8 | 시뮬레이션·복합 유형 | 실전 구현과 최적화 | 0 / 7 | S1~G4 |

### 1주차 추천 문제

[10818 최소, 최대](https://www.acmicpc.net/problem/10818) · [2562 최댓값](https://www.acmicpc.net/problem/2562) · [3052 나머지](https://www.acmicpc.net/problem/3052) · [10809 알파벳 찾기](https://www.acmicpc.net/problem/10809) · [1157 단어 공부](https://www.acmicpc.net/problem/1157) · [2941 크로아티아 알파벳](https://www.acmicpc.net/problem/2941) · [1316 그룹 단어 체커](https://www.acmicpc.net/problem/1316)

## 풀이 집계 기준

처음 한 번만 [백준허브](https://chromewebstore.google.com/detail/ccammcjdkpgjmcpijpahlehmapgmphmk)를 각자의 공개 저장소에 연결합니다. 저장 경로와 커밋 메시지는 기본 설정을 사용합니다.

| 항목 | 기준 |
|---|---|
| 집계 기간 | 한국 시간 월요일 0시부터 일요일 23시 59분까지, 백준 제출일 기준 |
| 인정 범위 | 개인 저장소 기본 브랜치에 올라온 백준 Java·Python 풀이. 주간 목록 밖의 문제도 포함 |
| 재풀이 | 스터디 시작일 이후 같은 문제의 첫 제출만 인정. 언어를 바꿔도 1문제로 집계 |
| 갱신 시각 | 매시 17분에 실행 예약. GitHub 사정에 따라 지연 가능 |

**풀이가 빠졌을 때** 코드와 같은 폴더의 README에 백준 문제 링크와 제출 일자가 있는지 확인합니다. 바로 갱신하려면 [Actions](https://github.com/heeae-dev/algoHeethm/actions/workflows/study.yml)에서 **Run workflow**를 누릅니다.

집계 프로그램은 Git 기록을 읽습니다. 파일을 삭제해도 이전 기록은 남으며 정답 여부는 별도로 확인하지 않습니다.

## 설정 변경

시작일과 주간 목표는 [study.json](study.json)에서 수정합니다. README는 자동으로 갱신되므로 고정 문구는 [dashboard.py](dashboard.py)에서, 운영 규칙은 이 문서에서 수정합니다.
