# 개인 레포 관리 안내

[주간 회고 양식](templates/Week01.md) · [개념 정리 양식](templates/BFS.md) · [커밋 태그와 예시](README.md#커밋-태그)

| 저장소 | 기록할 내용 |
|---|---|
| [희애](https://github.com/heeae-dev/algoHeethm-heeae) · [희원](https://github.com/YHW07kaekae/algoHeethm-heewon) | 각자의 문제 풀이, 재풀이, 개념 정리, 주간 회고 |
| [공동 레포](README.md) | 풀이 현황과 [운영 규칙](GUIDE.md). 주간 문제 선정과 공동 회고는 [Issues](https://github.com/heeae-dev/algoHeethm/issues)에서 진행합니다. |

## 개인 레포 폴더 구성

```text
algoHeethm-heeae/          # 희원은 algoHeethm-heewon
├── 백준/                  # 백준허브 자동 생성
│   ├── Bronze/
│   ├── Silver/
│   └── Gold/
├── Study/                 # 주제별 개념 정리
│   ├── BFS.md
│   └── DFS.md
├── Retrospective/         # 주차별 회고
│   ├── Week01.md
│   └── Week02.md
└── README.md              # 개인 레포 소개
```

## 양식 사용법

양식 파일을 열고 **Raw**를 눌러 원문을 복사합니다. 개인 레포에서 **Add file → Create new file**을 선택하고 폴더명을 포함한 파일 경로를 입력합니다.

| 기록 | 파일 경로 예시 | 커밋 메시지 예시 |
|---|---|---|
| [주간 회고](templates/Week01.md) | `Retrospective/Week01.md` | `[Docs] 1주차 회고` |
| [개념 정리](templates/BFS.md) | `Study/BFS.md` | `[Study] BFS 탐색 순서 정리` |

회고는 주차별로 한 파일씩 작성합니다. 개념 정리는 같은 주제를 다시 공부할 때 기존 파일에 덧붙입니다. 두 양식 모두 풀이 개수에 포함되지 않습니다.

백준허브가 올린 커밋 메시지는 그대로 둡니다. 직접 풀이를 올릴 때는 [커밋 태그](README.md#커밋-태그)를 참고합니다. 수동 제출은 태그만으로 집계되지 않으니 [풀이 집계 기준](GUIDE.md#풀이-집계-기준)을 확인합니다.
