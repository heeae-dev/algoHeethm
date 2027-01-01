from dashboard import *
import unittest

class Study(unittest.TestCase):
    def test_history(self):
        with tempfile.TemporaryDirectory() as root:
            git(root,'init','-q')
            git(root,'config','user.email','test@example.org')
            git(root,'config','user.name','test')
            self.assertEqual(collect(root,date.today(),date.today()),{})
            def add(n,day,ext):
                folder = Path(root)/'백준'/'Silver'/f'{n}. 문제'
                folder.mkdir(parents=True,exist_ok=True)
                (folder/'README.md').write_text(f'[문제 링크](https://www.acmicpc.net/problem/{n})\n### 제출 일자\n\n2027년 1월 {day}일 23:59:00')
                (folder/('풀이.'+ext)).write_text(str(day))
                git(root,'add','.')
                git(root,'commit','-qm','test')
            add(1,3,'py')
            add(2,10,'java')
            add(2,11,'py')
            add(3,11,'py')
            add(4,15,'py')
            today=date(2027,1,11)
            records=collect(root,date(2027,1,4),today)
            self.assertEqual(set(records),{2,3})
            self.assertEqual(records[2][0],date(2027,1,10))
            cfg=dict(start='2027-01-04',goal=7,members={'희애':'a/b','친구':'c/d'})
            output=render(cfg,{'희애':records,'친구':{}},today)
            self.assertIn('1/7 | 14% | 6 | 2 | 1 | 1',output)
            self.assertIn('0/7',output)
            self.assertIn('Java · 01/10',output)
