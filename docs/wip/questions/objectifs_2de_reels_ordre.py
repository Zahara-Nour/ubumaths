import json,sys,itertools,subprocess,re,os
f=sys.argv[1]; d=json.load(open(f)); js=[s for s in d['testSpecs'] if s['description']=='juste']
sp=[]
for s in js:
    if 'ranger' not in d['variations'][s['variationIndex']]['statement']: continue
    for p in itertools.permutations('0123'):
        sp.append({**s,'description':f"P {s['variationIndex']} {''.join(p)}",'answers':list(p)})
d['testSpecs']=sp; t=os.path.join(os.path.dirname(os.path.abspath(__file__)),'essai.json'); json.dump(d,open(t,'w'))
o=subprocess.run(['pnpm','-s','question:specs','--file',t],capture_output=True,text=True).stdout
print(re.findall(r'✅ P (\d) (\d{4})',o))
