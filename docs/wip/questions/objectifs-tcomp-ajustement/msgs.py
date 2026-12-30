import re,json,glob,os
D=os.path.dirname(os.path.abspath(__file__)); p=D+'/msgs-'+os.environ['G']+'.json'
m=json.load(open(p)) if os.path.exists(p) else {}
nz=lambda s:re.sub(r'\\left|\\right|\\dfrac|\\frac|\\times|\\,|[\s{}]','',s.replace('{,}','.')).replace('\\cdot','')
autres=0
for f in sorted(glob.glob(os.environ.get('LOGS','/tmp/logs-tcomp-ajustement')+'/*.log')):
    t=open(f).read(); n=os.path.basename(f)
    for l in t.split('\n'):
        if '✅' in l or l.strip().startswith('Correction :'): continue
        if '❌' in l or 'vertissement' in l or 'Écart' in l or 'refus' in l.lower():
            r=re.search(r'obtenu incorrect ; message attendu « (.*) », obtenu « (.*) »$',l)
            if r and nz(r[1])==nz(r[2]): m[r[1]]=r[2]
            else: autres+=1; print(n,l.strip()[:420])
    v=re.search(r'VERDICT.*',t)
    if not v: print(n,'SANS VERDICT',t[-400:])
    elif 'spec(s) rouge' not in v[0] and 'NON' in v[0]: print(n,v[0][:300])
    tr=re.search(r'Tirages : (\d+)/(\d+)',t)
    if tr and tr[1]!=tr[2]: print(n,tr[0])
json.dump(m,open(p,'w'),ensure_ascii=False,indent=0); print(len(m),'messages réécrits ;',autres,'vrais écarts')
