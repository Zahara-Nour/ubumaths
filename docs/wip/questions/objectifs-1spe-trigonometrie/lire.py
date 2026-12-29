"""Un tirage par forme d'énoncé, tiré des journaux de specs.sh : python3 lire.py [filtre] [tirages par forme]"""
import re,glob,os,sys
filtre=sys.argv[1] if len(sys.argv)>1 else ''; N=int(sys.argv[2]) if len(sys.argv)>2 else 1
for f in sorted(glob.glob(os.environ['LOGS']+'/*.log')):
    if filtre not in f: continue
    print('=====',os.path.basename(f)[:-4]); vus={}
    for b in open(f).read().split('--- Aperçu, tirage ')[1:]:
        b=b.split('---\n',1)[-1].strip().split('\n\nSpecs')[0]
        v=re.search(r'Variables : (.*)',b); c=re.sub(r'[-\d,\s]+','#',b.split('Correction')[0])
        c=tuple(re.findall(r'(\w+)=',v[1])) if v else c
        if vus.get(c,0)<N: vus[c]=vus.get(c,0)+1; print(b,'\n')
