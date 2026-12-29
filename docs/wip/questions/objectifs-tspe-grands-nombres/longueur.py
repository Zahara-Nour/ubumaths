"""Estime la largeur (px, iPhone) de chaque formule des aperçus : longueur.py [seuil]. Au-delà de 300 px, coupée à droite."""
import re,glob,sys
seuil=int(sys.argv[1]) if len(sys.argv)>1 else 300
def groupe(s,i):
    n=0
    for j in range(i,len(s)):
        if s[j]=='{': n+=1
        if s[j]=='}':
            n-=1
            if n==0: return s[i+1:j],j+1
    return s[i+1:],len(s)
def L(s):
    s=re.sub(r'\\placeholder\[\d+\]\{\}','¤',s); s=re.sub(r'\\text\{([^}]*)\}',r'\1',s).replace(r'\left','').replace(r'\right','').replace(r'\mathcal','').replace(r'\{','(').replace(r'\}',')')
    w=i=0
    while i<len(s):
        if s.startswith(r'\dfrac',i):
            a,j=groupe(s,s.index('{',i)); b,j=groupe(s,s.index('{',j)); w+=max(L(a),L(b))+6; i=j; continue
        if s.startswith(r'\sqrt',i): w+=14; i+=5; continue
        if s[i]=='^':
            if s[i+1]=='{': a,i=groupe(s,i+1); w+=.7*L(a)
            else: w+=6; i+=2
            continue
        m=re.match(r'\\([a-zA-Z]+)',s[i:])
        if m: w+=20 if m[1] in('times','approx','leqslant','geqslant','cdot','cup','in') else 24 if m[1]=='cdots' else 9; i+=m.end(); continue
        c=s[i]; i+=1
        if c=='\\': i+=1; w+=3; continue
        w+=60 if c=='¤' else 20 if c in '=+<>' else 18 if c=='-' else 8.2 if c.isdigit() else 4 if c in ',.;|' else 6 if c in '()[]' else 0 if c in ' {}_' else 11
    return w
vus={}
for f in glob.glob('/tmp/logs-grands-nombres-*/*.log'):
    for m in re.finditer(r'\$([^$\n]+)\$',open(f).read()):
        w=L(m[1]); k=f.split('/')[-1][:-4]
        if w>seuil:
            o=vus.setdefault((k,re.sub(r'[\d.,{} ]+','#',m[1])),[0,'']); o[:]=[w,m[1]] if w>o[0] else o
for (k,_),(w,t) in sorted(vus.items()): print(round(w),k,t[:170])
print(len(vus),'formes trop longues')
