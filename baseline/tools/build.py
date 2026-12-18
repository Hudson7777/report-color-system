"""Run with Python 3.9+ in a writable, unzipped copy. No dependencies."""
import json, sys, re
from pathlib import Path
root=Path(__file__).resolve().parent.parent
def load(path):return json.loads((root/path).read_text(encoding='utf-8'))
def enc(record):return json.dumps(record,ensure_ascii=False,indent=2)+'\n'
data=load('palette.json')
repo={}
def check(v,message):
 if not v:raise ValueError(message)
def rgb(c):
 check(re.fullmatch(r'#[0-9A-F]{6}',c),c)
 return [int(c[i:i+2],16)/255 for i in (1,3,5)]
def lum(c):
 return sum((k/12.92 if k<=.04045 else ((k+.055)/1.055)**2.4)*w for k,w in zip(rgb(c),(.2126,.7152,.0722)))
def contrast(a,b):
 lo,hi=sorted([lum(a),lum(b)])
 return (hi+.05)/(lo+.05)
def value(c):
 a=0 if c=='transparent' else 1
 return {'$value':dict(colorSpace='srgb',components=[round(x,10)for x in rgb(c if a else '#000000')],alpha=a)}
def ordered(seq):return all(lum(x)>lum(y) for x,y in zip(seq,seq[1:]))
def compile_theme(p,t):
 shared=data['shared'];own=t['values'];r={**own,**shared};pairs={}
 check(not set(shared)&set(own),'Role collision')
 check(set(r)=={k for _,g in data['groups'] for k in g},'Missing roles')
 check(all(re.fullmatch('[A-Za-z][A-Za-z0-9]*',k)for k in r),'Invalid token name')
 def test(f,b,minval=4.5):
  c=contrast(r[f],r[b])
  check(c>=minval,f'{p}: {f}/{b} = {c:.3f} below {minval}')
  if (f,b) not in pairs or pairs[(f,b)]['target']<minval:pairs[(f,b)]={'fg':f,'bg':b,'ratio':round(c,6),'target':minval}
 for bg in ['page','surface','selected','hoverRow']:
  for f in 'ink sub link visited pass fail info waitText recommend mark guide selection'.split():test(f,bg)
  for f in ['control','action','focus']:test(f,bg,3)
 for bg in ['wash','recommendBg','waitBg']:
  for f in ['ink','sub']:test(f,bg)
 for f in ['headline','deck','key']:test(f,'mast')
 for f,b in [('recommend','recommendBg'),('wait','waitBg'),('onDisabled','disabled'),('onMastAction','mastAction')]:test(f,b)
 for f in ['action','hover','pressed']:test('onAction',f)
 test('mastAction','mast',3)
 for f in ['series','barStrong','trend','trendStrong','originalSeries','extra','cat1','cat2','cat3','cat4']:
  for b in ['page','track']:test(f,b,3)
 for j in range(1,6):
  for name in ['Seq','Div']:test('on'+name+str(j),name.lower()+str(j))
 check(ordered([r['seq'+str(i)]for i in range(1,6)]),'Unordered scale')
 for ids in [[3,2,1],[3,4,5]]:check(ordered([r['div'+str(i)]for i in ids]),'Unordered half scale')
 check(all(ordered(t['ramps'][x]) and len(t['ramps'][x])==10 for x in ['primary','neutral','accent']),'Ramps')
 check(r['passBg']==r['failBg']==r['infoBg']=='transparent','Transparent bases required')
 check(r['pass']=='#0E6027' and r['fail']=='#A2191F' and len({r['fail'],r['pass'],r['recommend'],r['wait'],r['info']})==5,'Semantic roles')
 for k in ['action','series','barStrong','recommend','selection','link','cat2','div5','trend','mark']:
  check(r[k] not in [r['fail'],'#9F3F25','#BF2431','#942849'],'Red role collision: '+k)
 doc={'$description':data['version']+' '+p+' '+t['name']}
 for family,vals in [('common',shared),('theme',own)]:
  doc[family]={'$type':'color',**{k:value(c)for k,c in vals.items()}}
 doc['role']={'$type':'color',**{k:{'$value':'{'+('common'if k in shared else 'theme')+'.'+k+'}'}for k in r}}
 doc['scale']={'$type':'color'}
 cssvars=dict(r)
 for name,scale in t['ramps'].items():
  doc['scale'][name]={f's{i}':value(c)for i,c in enumerate(scale,1)}
  for i,c in enumerate(scale,1):cssvars[name+str(i)]=c
 text='[data-color="'+p+'"] {\n'+''.join('  --cc-'+k+': '+v+';\n'for k,v in sorted(cssvars.items()))+'}\n'
 repo['tokens/'+p+'.tokens.json']=enc(doc)
 return text,list(pairs.values())
def main():
 check(set(data['themes'])=={'C07','C12','C15'},'Expected three themes')
 css='/* '+data['version']+' · generated from palette.json */\n'
 audit={}
 for p,t in data['themes'].items():
  text,results=compile_theme(p,t);css+=text;audit[p]=results
 repo['styles/colors.css']=css;repo['verification.json']=enc(audit)
 demo=(root/'examples/daily.html').read_text(encoding='utf-8')
 extra=(root/'styles/components.css').read_text(encoding='utf-8')
 js=(root/'examples/interactions.js').read_text(encoding='utf-8')
 demo=demo.replace('<link rel="stylesheet" href="../styles/colors.css"><link rel="stylesheet" href="../styles/components.css">','<style>'+css+extra+'</style>').replace('<a href="index.html">示例目录</a>','<b style="margin-right:auto">配色示例</b>').replace('<script src="interactions.js"></script>','<script>'+js+'</script>')
 repo['standalone.html']=demo
 for rel,text in repo.items():
  dest=root/rel
  if '--check' in sys.argv: check(dest.exists()and dest.read_text(encoding='utf-8')==text,'Rebuild '+rel)
  else:
   dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(text,encoding='utf-8')
 print('Verified',data['version'],len(data['themes']),'themes,',sum(len(v)for v in audit.values()),'role/background pairs.')
if __name__=='__main__':main()

