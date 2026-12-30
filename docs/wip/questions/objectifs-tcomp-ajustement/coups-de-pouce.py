"""Coups de pouce ajoutés aux deux modèles PUBLIÉS a6cc7712 et 860f59fc (accord de David du 2026-12-30).
Usage : python3 <script> scripts/questions/tcomp-objectifs-ajustement-publies   (fichiers exportés de la prod)"""
import json,sys
from pathlib import Path
N="Regarde deux choses : le nuage monte-t-il ou descend-il ? Les points sont-ils presque alignés ?"
R="Le signe de $r$ donne le sens. Que signifie un nombre proche de $1$ ou de $-1$ ? Et proche de $0$ ?"
for c,h in {'a6cc7712':N,'860f59fc':R}.items():
    f=Path(sys.argv[1])/(c+'.json'); m=json.loads(f.read_text())
    for v in m['variations']:
        assert not v.get('hint') or v['hint']==h; v['hint']=h
    f.write_text(json.dumps(m,ensure_ascii=False,indent='\t')+'\n'); print(c,len(m['variations']))
