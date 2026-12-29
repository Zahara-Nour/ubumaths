"""Relève l'ordre affiché des étiquettes (ranger, associer) pour le tirage des specs : python3 ordres.py <fichier O….json>…"""
import json,sys,itertools,subprocess,os,re,tempfile
D=os.path.dirname(os.path.abspath(__file__)); p=D+'/ordres.json'
o=json.load(open(p)) if os.path.exists(p) else {}
for f in sys.argv[1:]:
    d=json.load(open(f)); n=os.path.basename(f)[:-5]; justes=[s for s in d['testSpecs'] if s['description']=='juste']
    d['testSpecs']=[{**s,'description':'PERM '+' '.join(x),'answers':list(x)} for s in justes for x in itertools.permutations('0123')]
    t=tempfile.mkdtemp()+'/'+n+'.json'; json.dump(d,open(t,'w'))
    r=subprocess.run(['pnpm','-s','tsx','scripts/question-specs.ts','--file',t,'--instances','1'],cwd=D+'/../../../..',capture_output=True,text=True).stdout
    faux=[x.strip() for x in re.findall(r'❌ PERM ([0-3 ]+)',r)]; toutes=[' '.join(x) for x in itertools.permutations('0123')]
    # les specs rouges sont écrites dans l'ordre du fichier : chaque variation en a 23 sur 24
    assert len(faux)==23*len(justes),(n,len(faux),r[-600:])
    for k,s in enumerate(justes):
        bon=[x for x in toutes if x not in faux[23*k:23*k+23]]; assert len(bon)==1
        o.setdefault(n,{})[str(s['variationIndex'])]=bon[0].split()
json.dump(o,open(p,'w'),indent=0); print(o)
