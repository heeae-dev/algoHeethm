import json, os, re, subprocess, tempfile
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import quote

KST = timezone(timedelta(hours=9))

def git(root,*args,env=None):
    return subprocess.check_output(['git','-C',str(root),'-c','core.quotePath=false',*args],
                                   env=env).decode(errors='replace')

def collect(root,start,today):
    # Keep the first eligible submission even if a later push replaces README.
    records = {}
    if not git(root,"for-each-ref","refs/heads/").strip():
        return records
    log = git(root,'log','--first-parent','--reverse','--format=@@%H','--name-only',
              '--diff-filter=AM','--no-renames','--','*.py','*.java')
    for path in log.splitlines():
        if re.fullmatch(r'@@[0-9a-f]{40}',path):
            sha = path[2:]
            continue
        if '/' not in path or not path.endswith(('.java','.py')):
            continue
        doc = path.rsplit('/',1)[0]+'/README.md'
        try:
            body = git(root,'show',sha+':'+doc)
        except subprocess.CalledProcessError:
            continue
        num = re.search(r'(?:www\.)?acmicpc\.net/problem/(\d+)',body)
        stamp = re.search(r'###\s*(?:제출 일자|Submission Date)\s+(\d{4})[년./-]\s*(\d{1,2})[월./-]\s*(\d{1,2})',body,re.I)
        if not (num and stamp):
            continue
        day = date(*map(int,stamp.groups()))
        if start <= day <= today:
            item = (day,sha,path)
            key = int(num[1])
            if key not in records or day < records[key][0]:
                records[key] = item
    return records

def render(config,results,today):
    start = date.fromisoformat(config['start'])
    goal = config['goal']
    week = max(0,(today-start).days//7)
    monday = start+timedelta(weeks=week)
    lines = ['# algoHeethm', '🧩 쌍희의 알고리즘 스터디 | Python & Java | 7 Problems a Week', '', '[커밋 태그](#커밋-태그) · [스터디 안내](GUIDE.md) · [8주 커리큘럼](GUIDE.md#8주-커리큘럼) · [개인 레포 관리·양식](PERSONAL.md) · [주간 문제 목록 (Issues)](https://github.com/heeae-dev/algoHeethm/issues)','',
             f'**{week+1}주차{" · 시작 전" if today<start else ""}**　{monday} ~ {monday+timedelta(days=6)} (한국 시간)','',
             '| 참여자 | 이번 주 | 달성률 | 남은 문제 | 누적 | Java | Python | 달성 주차 |',
             '|---|---:|---:|---:|---:|---:|---:|---:|']
    groups = [{} for _ in range(week+1)]
    for name,records in results.items():
        repo = config['members'][name]
        counts = [0]*len(groups)
        java = 0
        for num,(day,sha,path) in records.items():
            index = (day-start).days//7
            counts[index]+=1
            lang = 'Java' if path.endswith('.java') else 'Python'
            java += lang=='Java'
            groups[index].setdefault(num,{})[name] = f'[{lang} · {day:%m/%d}](https://github.com/{repo}/blob/{sha}/{quote(path)})'
        n = counts[-1]
        lines.append(f'| [{name}](https://github.com/{repo}) | {n}/{goal} | {min(100,n/goal*100):.0f}% | {max(goal-n,0)} | {len(records)} | {java} | {len(records)-java} | {sum(x>=goal for x in counts)} |')
    lines += """
같은 문제는 처음 푼 주에 한 번만 셉니다. Java와 Python은 누적 문제 수입니다. [집계 기준](GUIDE.md#풀이-집계-기준)

## 커밋 태그

백준허브로 올린 풀이는 자동 커밋 메시지를 그대로 둡니다. 직접 커밋할 때만 아래 태그를 붙입니다.

| 태그 | 용도 | 예시 |
|---|---|---|
| `[Solve]` | 첫 풀이 수동 등록 | `[Solve] BOJ 10818 최소, 최대 - Java` |
| `[Retry]` | 다시 푼 문제 | `[Retry] BOJ 1316 그룹 단어 체커 - Python` |
| `[Refactor]` | 기존 코드 개선 | `[Refactor] BOJ 1157 중복 순회 제거` |
| `[Study]` | 개념 정리 | `[Study] Java ArrayDeque 사용법` |
| `[Docs]` | 회고·운영 문서 | `[Docs] 1주차 회고` |

""".splitlines()
    for i in reversed(range(len(groups))):
        lines += [f'## {i+1}주차','','| 백준 | '+' | '.join(results)+' |','|---|'+'---|'*len(results)]
        for num,links in sorted(groups[i].items()):
            lines.append(f'| [{num}](https://www.acmicpc.net/problem/{num}) | '+' | '.join(links.get(name,'—') for name in results)+' |')
        if not groups[i]:
            lines.append('| 제출 대기 |'+' — |'*len(results))
        lines.append('')
    return '\n'.join(lines)

def main():
    cfg = json.loads(Path('study.json').read_text())
    start = date.fromisoformat(cfg['start'])
    today = datetime.now(KST).date()
    repos = cfg['members']
    if start.weekday() or cfg['goal']<1 or len(set(repos.values()))!=2 or len(repos)!=2:
        raise ValueError('월요일 시작일, 양수 목표, 서로 다른 두 저장소를 확인하세요.')
    env = os.environ.copy()
    results = {}
    for name,repo in repos.items():
        if not re.fullmatch(r'[A-Za-z0-9-]+/[A-Za-z0-9_.-]+',repo):
            raise ValueError('소유자/저장소 형식으로 입력하세요.')
        with tempfile.TemporaryDirectory() as root:
            git(root,'clone','--quiet','--no-checkout','--single-branch','--no-tags',
                'https://github.com/'+repo+'.git','.',env=env)
            results[name] = collect(root,start,today)
    Path('README.md').write_text(render(cfg,results,today),encoding='utf8')

if __name__=='__main__':
    main()
