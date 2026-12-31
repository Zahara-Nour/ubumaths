"""Morceaux partagés par les cinq groupes (lois à densité)."""
from lib import *
R='Probabilités > Autres lois > '
DEN,REP,ESP,UNI,EXP,MEM=R+'densité et aire',R+'fonction de répartition',R+'espérance et variance',R+'loi uniforme continue',R+'loi exponentielle',R+'absence de mémoire'
EXA="Donne la valeur exacte."
def X_(expr,*errs):
    "réponse exacte ; erreurs données par leur expression"
    return B('{{eval:%s}}'%expr,*[('{{eval:%s}}'%a,l,m) for a,l,m in errs])
def cocher(*items): return '```choix\nplusieurs: oui\n'+'\n'.join('- '+i for i in items)+'\n```'
def courbe(x,y,g,*lignes,desc=''):
    return '```courbe\nx: %s\ny: %s\ngrille: %s\n%s\ntaille: moyenne\ndescription: %s\n```'%(x,y,g,'\n'.join(lignes),desc)
def I(a,b,f,v='x'): return r'\displaystyle\int_{ %s }^{ %s }%s\,\mathrm{d}%s'%(a,b,f,v)
def red(n,d):
    "fraction n/d, suivie de sa forme réduite seulement si elle se réduit"
    return fr('{{eval:%s}}'%n,'{{eval:%s}}'%d)+'{{if:gcd(%s,%s)>1|={{eval:(%s)/(%s)}}|}}'%(n,d,n,d)
def dens(f,a,b): return r"La variable aléatoire $X$ a pour densité la fonction $f$ définie sur $[%s\,;%s]$ par $f(x)=%s$."%(a,b,f)
