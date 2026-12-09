import pathlib,re,json,subprocess
p=pathlib.Path(__file__).parent
s=(p/'index.html').read_text();f=re.search(r'function varga\(x,d\)\{[^\n]+?\}',s).group()
# Reference start signs for each natal sign, zero-based Aries.
starts={1:list(range(12)),9:[0,9,6,3]*3,10:[0,9,2,11,4,1,6,3,8,5,10,7]}
rows=[]
for d,ss in starts.items():
 for sign,start in enumerate(ss):
  for q in range(d):
   for fraction in [0.00001,0.5,0.99999]:
    rows.append([sign*30+(q+fraction)*30/d,d,(start+q)%12])
js='const norm=x=>(x%360+360)%360;'+f+';const rows='+json.dumps(rows)+';for(const [x,d,e] of rows){if(varga(x,d)!==e)throw Error(JSON.stringify([x,d,e,varga(x,d)]));}for(const [x,d] of [[NaN,9],[Infinity,10],[0,2]]){let ok=false;try{varga(x,d)}catch(e){ok=true}if(!ok)throw Error("invalid accepted")}console.log(JSON.stringify({reference_cases:rows.length,invalid_cases:3,scope:"conventional sign mapping, interior and near-boundary samples"}));'
r=subprocess.run(['node','-'],input=js,text=True,capture_output=True,check=True);print(r.stdout);(p/'varga_result.json').write_text(r.stdout)
