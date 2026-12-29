import json, os, re
_B=r'(?:(?<![A-Za-z{|])[\[\]]|\{\{if:\w+==1\|[\[\]]\|[\[\]]\}\})'
_I=re.compile(r'(?<!left)(?<!right)('+_B+r')((?:\{\{(?:(?!\}\}).)*\}\}|[^\[\]$;|])*?(?:\\,)?;(?:\{\{(?:(?!\}\}).)*\}\}|[^\[\]$;|])*?)([\[\]]|\{\{if:\w+==1\|[\[\]]\|[\[\]]\}\})')
def joli(t):
    t=re.sub(r'\\cup(?=[\[\]])',r'\\cup ',t)
    parts=re.split(r'(```.*?```)',t,flags=re.S)
    def f(m):
        c=re.sub(r'(\\,)?;(\\,)?','\\\\,;\\\\,',m[2],count=1)
        return '\\left'+m[1]+c+'\\right'+m[3]
    out=[]
    for p in parts:
        if p.startswith('```'): p='\n'.join(re.sub(r'\$[^$]*\$',lambda m:_I.sub(f,m[0]),l) if l.startswith('- ') else l for l in p.split('\n'))
        else: p=re.sub(r'\$[^$]+\$',lambda m:_I.sub(f,m[0]),p)
        out.append(p)
    return ''.join(out)
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../scripts/questions/')
def ch(*opts, plusieurs=False, melanger=False):
    h='```choix\n'+('plusieurs: oui\n' if plusieurs else '')+('' if (melanger or plusieurs) else 'melanger: non\n')
    return h+''.join('- '+o+'\n' for o in opts)+'```'
class V:
    """vars: dict nom->expression ; ex: valeurs concrètes ; good: réponses concrètes ;
    blanks: [(attendu, kw, [(réponse gabarit, étiquette, message, réponse concrète)])]"""
    def __init__(s, st, vars, ex, blanks, good, steps, hint, cond=(), extra=()):
        s.__dict__.update(locals()); del s.__dict__['s']
def modele(dossier, nom, titre, desc, noeud, point, vs, level=2, delay=60, options=None, shared=None):
    out={'rangement':{'noeud':noeud,'point':point},'title':titre,'description':desc,'grades':['2'],'level':level,'delay':delay,'status':'draft'}
    if options: out['options']=options
    out['shared']=shared if shared is not None else {'cleanCoefficients':True}
    vv=[];sp=[]
    for i,v in enumerate(vs):
        ex={k:str(x) for k,x in v.ex.items()}
        assert set(ex)==set(v.vars),(nom,i,set(ex)^set(v.vars))
        bl=[]
        good=list(v.good)
        sp.append({'description':'juste','variationIndex':i,'variables':ex,'answers':good,'expected':{'status':'correct'}})
        for j,(att,kw,errs) in enumerate(v.blanks):
            b={'expectedAnswer':att,**kw}
            if errs: b['expectedErrors']=[{'answer':a,'label':l,'message':m} for a,l,m,_ in errs]
            bl.append(b)
            for a,l,m,c in errs:
                an=list(good); an[j]=c
                sp.append({'description':l,'variationIndex':i,'variables':ex,'answers':an,'expected':{'status':'incorrect','expectedErrorMessage':m}})
        for d,an,exp in v.extra:
            sp.append({'description':d,'variationIndex':i,'variables':ex,'answers':an,'expected':exp if isinstance(exp,dict) else {'status':exp}})
        o={'statement':joli(v.st),'variables':[{'name':k,'expression':x} for k,x in v.vars.items()],'conditions':list(v.cond)}
        if bl: o['blanks']=bl
        o['correction']={'steps':[joli(x) for x in v.steps]}
        o['hint']=v.hint
        vv.append(o)
    out['variations']=vv; out['testSpecs']=sp
    d=W+'2de-objectifs-reels-'+dossier; os.makedirs(d,exist_ok=True)
    p=f'{d}/{nom}.json'
    if os.path.exists(p):
        old=json.load(open(p))
        if 'id' in old: out={'id':old['id'],**out}
    json.dump(out,open(p,'w'),ensure_ascii=False,indent='\t'); open(p,'a').write('\n')
