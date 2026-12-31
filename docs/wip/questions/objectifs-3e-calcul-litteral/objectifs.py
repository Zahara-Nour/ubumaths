import json,glob,os,sys
S=os.path.dirname(os.path.abspath(__file__))
pub={}
for l in open(S+'/publies.txt'):
    i,t=l.rstrip('\n').split('|'); pub[i[:8]]=(i,t)
neuf={}
for f in glob.glob('scripts/questions/3e-objectifs-calcul-litteral-*/O*.json'):
    d=json.load(open(f)); neuf[os.path.basename(f).split('-')[0]]=(d['id'],d['title'])
G=[("Réduire une expression",[
("Dire si une expression est une somme ou un produit","ee9256c0 39f4bee0","O1"),
("Réduire un produit","93a5f7a9","O2a O2b O2c"),
("Réduire une somme","77b82211 378f7535","O3a O3b"),
("Simplifier un quotient avec des lettres","9282919f O4a","O4a O4b O4c"),
("Écrire l'opposé d'une expression sans parenthèses","aeb86af9 843c3186","O5"),
("Supprimer les parenthèses dans une somme ou une différence, puis réduire","c32ebff9","O6a O6b")]),
("Développer",[
("Développer un produit de deux parenthèses","62528060 1703620c 9fefb94c","O7a O7b"),
("Développer le carré d'une somme ou d'une différence","66de03a6 18e2afca","O8a O8b"),
("Développer un produit comme (x + 5)(x − 5)","a6a6c491 32cf5766","O9"),
("Développer et réduire une expression qui contient plusieurs termes","152d379c 47c6c1b7 8c291e87","O10a O10b O10c")]),
("Factoriser",[
("Factoriser avec un facteur commun","2120ce5f c86f2b5e 50b73c29 dcaabf69","O11a O11b O11c O11d O11e"),
("Factoriser une différence de deux carrés","ff8082bd ff9bb2fb","O12"),
("Factoriser une expression comme x² + 6x + 9","eef988e6 60720d45","O13a O13b"),
("Choisir la méthode pour factoriser une expression","70b88da1 1ea30a49","3db7c66c 449c5001 d8ff76a3 36952adc")]),
("Utiliser le calcul littéral",[
("Choisir l'écriture la plus pratique pour calculer la valeur d'une expression","O15a O15b O15c","O15a O15b O15c"),
("Calculer sans calculatrice avec une identité remarquable","ea76da91 b3f6aaf8","O16a O16b O16c"),
("Exprimer une aire en fonction de x","8def23f0 b3df9a4b","O17a O17b"),
("Dire si deux programmes de calcul donnent toujours le même résultat","bfbd40fc","50c173cb e86789c7")]),
("Variables dans un programme",[
("Trouver la valeur d'une variable à la fin d'un programme","20cb9b55 O19a","O19a O19b O19c"),
("Écrire en fonction de x le résultat d'un programme","15dd2a0f 793d322e","O20a O20b"),
("Écrire un programme avec deux variables","01109f75 dbab36af a0b27395","O21a O21b")])]
vus=set()
def m(s):
    r=[]
    for k in s.split():
        i,t=(neuf.get(k) or pub[k]); vus.add(k); r.append({"templateId":i,"modele":t})
    return r
obj=[{"content":c,"group_name":g,"entrainer":m(e),"tester":m(t)} for g,l in G for c,e,t in l]
ser=json.load(open('scripts/series/chapitres/3-calcul-litteral.json'))
cand="c299d831 6d93799e 6a519132 88fa0ced 4055d384 a37ddcdf 70d3262d".split()
S2={}
def w(o):
    if isinstance(o,dict):
        t=o.get('titre') or o.get('title')
        if o.get('id') and t: S2[o['id'][:8]]={"id":o['id'],"titre":t}
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(ser)
out={"modeleDeChapitre":ser['modeleDeChapitre'],"section":"Les exercices","seriesRemplacees":[S2[c] for c in cand],"objectifs":obj}
json.dump(out,open(sys.argv[1],'w'),ensure_ascii=False,indent='\t')
print(len(obj),"objectifs ; neufs",len(neuf),"inutilisés",sorted(set(neuf)-vus),"; publiés",len(pub),"inutilisés",sorted(set(pub)-vus))
for s in out['seriesRemplacees']: print(s['id'][:8],s['titre'])
