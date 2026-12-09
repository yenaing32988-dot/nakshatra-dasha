import json, subprocess, pathlib, re
import swisseph as swe
from server import calculate
p=pathlib.Path(__file__).parent
s=(p/'index.html').read_text()
def extract(name):
 start=s.index('function '+name+'('); end=s.index('{',start); depth=1; i=end+1
 while depth:
  depth+=(s[i]=='{')-(s[i]=='}'); i+=1
 return s[start:i]
core='\n'.join(extract(n) for n in ['children','ashtGroup','computeDasha','pathAt','varga'])
core+='\n'+re.search(r'const extra=\{.*?\};const autoRules=\{.*?\};',s).group()
rows=[]
for y in [-2999,-1000,0,1,1000,1900,1988,2026,2500,3000]:
 for month in [1,6,12]:
  b=(swe.julday(y,month,15,12)-2440587.5)*86400000
  r=calculate({'ms':[str(b)],'lat':['21.98'],'lon':['96.08']}); rows.append({'b':b,'m':r['longitude'][8],'v':r['longitude']+[r['ascendant'],r['true_ketu'],r['mean_ketu']]})
js='''const names=['Ketu','Venus','Sun','Moon','Mars','Rahu','Jupiter','Saturn','Mercury'],years=[7,20,6,10,7,18,16,19,17];let b,m,Y;const data=()=>({b,m});const norm=x=>(x%360+360)%360;const vals={lords:{value:'Sun,Moon,Mars,Mercury,Jupiter,Venus,Saturn,Rahu'},durations:{value:'10,6,7,7,10,6,10,4'},first:{value:'1'},balance:{value:'100'}};const $=k=>vals[k];\n'''+core+'\nconst rows='+json.dumps(rows)+''';let count=0,charts=0;for(const r of rows){({b,m}=r);for(const x of r.v)for(const d of [1,9,10]){let v=varga(x,d);if(!Number.isInteger(v)||v<0||v>11)throw Error('varga');charts++;}for(const mode of ['vim','yog',...Object.keys(extra)])for(const day of [365.25,360,359.06,354.367056,365.25636])for(const age of [0,1,80,150]){Y=day*86400000;let t=b+age*Y,d=computeDasha(mode,t),p=d.p;for(let i=0;i<5;i++){if(!(p.a<=t&&t<p.z))throw Error('containment '+mode);let c=children(p,d.ys,d.total);if(c[0].a!==p.a||c.at(-1).z!==p.z||c.some((v,j)=>v.z<=v.a||(j&&v.a!==c[j-1].z)))throw Error('continuity '+mode);p=c.find(v=>v.a<=t&&t<v.z);}if(pathAt(mode,t).length!==5)throw Error('path');count++;}}console.log(JSON.stringify({sample_dates:rows.length,dasha_cases:count,varga_range_checks:charts,scope:'API calculation to extracted actual JS arithmetic; manual Shashtihayani synthetic weights; no browser or independent accuracy validation'}));'''
result=subprocess.run(['node','-'],input=js,text=True,capture_output=True,check=True);print(result.stdout);(p/'combined_result.json').write_text(result.stdout)
