"""Read-only consistency, navigation and negative tests for the audit snapshot."""
from copy import deepcopy
from pathlib import Path
import re
import runpy
import unittest

BASE = Path(__file__).resolve().parents[1]
index = runpy.run_path(str(BASE / 'checks/register.py'))
primitive = runpy.run_path(str(BASE / 'audit/check_primitive.py'))


class RegisterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=index['load']('catalog.json')
        cls.editions=index['load']('editions.json')

    def test_control(self):
        index['validate'](self.data,self.editions)

    def test_mislabelled_work(self):
        d=deepcopy(self.data)
        d['occurrences'][0]['src']='JP'
        with self.assertRaisesRegex(ValueError,'Inconsistent citation|Alias'):
            index['validate'](d,self.editions)

    def test_missing_use(self):
        d=deepcopy(self.data)
        for r in d['applications'].values():
            if 'F001' in r['refs']:
                r['refs'].remove('F001')
        with self.assertRaisesRegex(ValueError,'Missing consumer|Missing application'):
            index['validate'](d,self.editions)

    def test_invalid_upper_bound(self):
        # The period-59 tip already exceeds 4.4037358. Test the intended guard.
        row=list(primitive['EXAMPLES'][0])
        row[4]='4.40'
        with self.assertRaisesRegex(ArithmeticError,'whole copy bound'):
            primitive['certificate'](*row)

    def test_center_used_as_tip(self):
        row=list(primitive['EXAMPLES'][0])
        row[2]=row[1]
        with self.assertRaises(ArithmeticError):
            primitive['certificate'](*row)

    def test_navigation(self):
        # Local Markdown links in this snapshot use simple heading IDs
        # or explicit name anchors. The check makes no network requests.
        files={p.relative_to(BASE).as_posix() for p in BASE.rglob('*')
               if p.is_file() and '.git' not in p.relative_to(BASE).parts}
        md={k:(BASE/k).read_text('utf-8') for k in files if k.endswith('.md')}
        anchors={}
        for k,t in md.items():
            headings={s.lower() for s in re.findall(r'(?m)^#+\s+([A-Za-z0-9-]+)\s*$',t)}
            named=set(re.findall(r'<a name="([^"]+)">',t))
            anchors[k]=headings|named
        total=0
        for k,t in md.items():
            for dest in re.findall(r'\]\(([^) \n]+)\)',t):
                if dest.startswith(('https://','http://','mailto:')):
                    continue
                path,_,fragment=dest.partition('#')
                target=((BASE/k).parent/path).resolve() if path else (BASE/k)
                name=target.relative_to(BASE).as_posix()
                self.assertIn(name,files,(k,dest))
                if fragment:
                    self.assertIn(fragment,anchors[name],(k,dest))
                total+=1
        self.assertGreater(total,3000)
        print(f'Checked {total} internal Markdown links and their targets.')


if __name__=='__main__':
    unittest.main(verbosity=2)
