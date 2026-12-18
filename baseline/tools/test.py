"""Offline checks for an unpacked copy of the report themes."""
from pathlib import Path
from html.parser import HTMLParser
import json, re, subprocess, sys
root=Path(__file__).resolve().parent.parent
def load(file):return (root/file).read_text(encoding='utf-8')
def obj(file):return json.loads(load(file))
def require(v,s):
 if not v:raise ValueError(s)
subprocess.run([sys.executable,'-B',str(root/'tools/build.py'),'--check'],check=True)
colors=load('styles/colors.css')
palette=obj('palette.json')
for p,theme in palette['themes'].items():
 token=obj('tokens/'+p+'.tokens.json')
 block=colors.split('[data-color="'+p+'"] {')[1].split('}')[0]
 result=dict(re.findall(r'--cc-(\w+): ([^;]+);',block))
 require(len(result)==104,'Missing CSS values')
 expect={**palette['shared'],**theme['values']}
 for name,c in result.items():
  if name in expect:
   ref=token['role'][name]['$value']
   family,loc=ref[1:-1].split('.')
   dt=token[family][loc]['$value']
   require(c==expect[name],name)
  else:
   prefix,idx=re.fullmatch(r'(neutral|primary|accent)(\d+)',name).groups()
   dt=token['scale'][prefix]['s'+idx]['$value']
  restored='#'+''.join('%02X'%round(x*255)for x in dt['components'])if dt['alpha']else'transparent'
  require(restored==c and dt['colorSpace']=='srgb',p+' '+name)
 reads=set(re.findall(r'var\(--cc-([\w-]+)',load('styles/components.css')))
 require(not reads-set(result)-{'mono'},str(reads-set(result)))
class Parser(HTMLParser):
 def handle_starttag(self,tag,attrs):
  at=dict(attrs)
  if tag not in ('link','script','a'):return
  s=at.get('href',at.get('src',''))
  if s and not s.startswith('#'):require((folder/s).is_file(),s)
for f in (root/'examples').glob('*.html'):
 folder=f.parent;Parser().feed(f.read_text(encoding='utf-8'))
standalone=load('standalone.html')
require(load('styles/colors.css') in standalone and load('styles/components.css')in standalone,'Rebuild standalone')
print('OK: all 312 CSS variables and token values agree, demo links and standalone snapshot checked.')

