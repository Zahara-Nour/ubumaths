# Groupe 2 « Calculer des probabilités » : O6 à O10. Loi jamais donnée : l'élève part de la situation.
from commun import *
G='calculer'
def L6(S,dec_):
    sit,vs,x,tp,tq,mot=S
    par=(lambda s:s) if dec_ else (lambda s:r'\left(%s\right)'%s)
    return V(P(sit+" $X$ est le nombre %s%s."%("d'" if mot[0]=='a' else 'de ',mot),r"Pour tout entier $k\geqslant 1$, $P(X=k)=?$"),dict(vs),
      B(par(tq)+r'^{k-1}\times '+tp,(par(tq)+r'^{k}\times '+tp,'Exposant k',"Avant le premier succès au rang $k$, il y a $k-1$ échecs, pas $k$."),(par(tp)+r'^{k-1}\times '+tq,'Succès et échec échangés',"Tu as échangé le succès et l'échec : ce sont les échecs qui se répètent."),(par(tq)+'^{k-1}','Succès oublié',"Il manque le succès final, après les échecs.")),
      ["Le succès a la probabilité $%s$, et l'échec $%s$"%(tp,tq),"$X=k$ : $k-1$ échecs de suite, puis un succès.","$P(X=k)=%s$"%(par(tq)+r'^{k-1}\times '+tp)],"Combien d'échecs avant le premier succès, si $X=k$ ?",['a != 5'] if 'a' in vs else [],[('facteurs dans l\'autre ordre',[tp+r'\times '+par(tq)+'^{k-1}'],'correct')])
M(G,'O06-exprimer-loi',"Exprimer P(X = k) à partir d'une situation","Loi géométrique non nommée : reconnaître p, puis écrire la formule.",GEO,'TCOMP-364',2,60,[L6(TIR,True),L6(APPEL,True),L6((DE[0],{'n':'4|6|8|10'},*DE[2:]),False)],products='off')

H7="Combien d'échecs de suite ? Faut-il un succès à la fin ?"
def calc(S,ph,ks,ans,errs,steps,exact,conds=(),h=H7):
    "ph : phrase avec {m} = nom d'un essai ; ans, errs : expressions avec p et q remplacés"
    sit,vs,x,tp,tq,mot=S
    sub=lambda t:re.sub(r'\bQ\b','(1-(%s))'%x,re.sub(r'\bPP\b','(%s)'%x,t))
    a=sub(ans); er=[(sub(z),l,m) for z,l,m in errs]
    puis=lambda t:t.replace('[q]',tq if not exact else r'\left(%s\right)'%tq).replace('[p]',tp).replace('[r]','={{eval:%s}}'%a if exact else r'\approx{{eval:%s;a3}}'%a)
    bl=B('{{eval:%s}}'%a,*[('{{eval:%s}}'%z,l,m) for z,l,m in er]) if exact else A(a,3,*er)
    return V(P(sit+' '+(FRA if exact else ARR),ph.replace('{m}',mot)+(" est $?$." if exact else " est environ $?$.")),{**vs,**ks},bl,["À chaque fois, la probabilité d'un succès est $%s$ et celle d'un échec est $%s$"%(tp,tq)]+[puis(s) for s in steps],h,list(conds)+([] if exact else [NX3(a)]))
EK,PK={'k':'2..3'},{'k':'4..6'}
def six(ph,ans,errs,steps,h=H7,ek=EK,pk=PK,conds=()):
    return [calc(DE,ph,ek,ans,errs,steps,True,conds,h),calc(TIR,ph,pk,ans,errs,steps,False,conds,h),calc(APPEL,ph,pk,ans,errs,steps,False,conds,h)]
KM='{{eval:k-1}}'
M(G,'O07-exactement-k',"Premier succès exactement au k-ième essai","Valeur exacte ou arrondie, à partir d'une situation.",GEO,'TCOMP-298',2,90,
 six("La probabilité qu'il faille **exactement** ${{k}}$ {m}",'Q^(k-1)*PP',[('Q^k*PP','Exposant k',"Avant le premier succès au rang ${{k}}$, il y a ${{eval:k-1}}$ échecs, pas ${{k}}$."),('Q^(k-1)','Succès oublié',"Les échecs sont suivis d'un succès : multiplie aussi par sa probabilité."),('k*Q^(k-1)*PP','Facteur k',"Un seul chemin convient : d'abord les échecs, puis le succès. Pas de facteur ${{k}}$.")],
  ["D'abord ${{eval:k-1}}$ échecs de suite, puis un succès.",r"$[q]^{ %s }\times [p][r]$"%KM],ek={'k':'3..4'}))
T8="Plus de k essais, au moins k essais : cas %d"
M(G,'O08a-plus-de-k',T8%1,"Probabilité qu'il faille plus de k essais, à partir d'une situation.",GEO,'TCOMP-298',2,90,
 six("La probabilité qu'il faille **plus de** ${{k}}$ {m}",'Q^k',[('1-Q^k','Contraire',"C'est la probabilité de l'évènement contraire : au plus ${{k}}$."),('Q^(k-1)','Borne',"Plus de ${{k}}$ : les ${{k}}$ premiers échouent tous, pas seulement ${{eval:k-1}}$."),('Q^k*PP','Succès ajouté',"C'est la probabilité que le premier succès arrive exactement au rang ${{eval:k+1}}$ : il peut arriver plus tard.")],
  ["Plus de ${{k}}$ : les ${{k}}$ premiers sont des échecs, et cela suffit.","$[q]^{ {{k}} }[r]$"]))
M(G,'O08b-au-moins-k',T8%2,"Probabilité qu'il faille au moins k essais, à partir d'une situation.",GEO,'TCOMP-298',3,90,
 six("La probabilité qu'il faille **au moins** ${{k}}$ {m}",'Q^(k-1)',[('Q^k','Borne',"Au moins ${{k}}$ : le succès peut arriver au rang ${{k}}$. Seuls les ${{eval:k-1}}$ premiers sont forcément des échecs."),('1-Q^(k-1)','Contraire',"C'est la probabilité de l'évènement contraire : moins de ${{k}}$."),('Q^(k-1)*PP','Exactement k',"C'est la probabilité qu'il en faille exactement ${{k}}$ : il peut en falloir davantage.")],
  ["Au moins ${{k}}$ : les ${{eval:k-1}}$ premiers sont des échecs, et cela suffit.",r"$[q]^{ %s }[r]$"%KM],ek={'k':'3..4'}))
T9="Au plus k essais, moins de k essais : cas %d"; H9="Quel est l'évènement contraire ? Combien d'échecs de suite demande-t-il ?"
M(G,'O09a-au-plus-k',T9%1,"Probabilité de réussir en au plus k essais, à partir d'une situation.",GEO,'TCOMP-298',2,90,
 six("La probabilité qu'il faille **au plus** ${{k}}$ {m}",'1-Q^k',[('Q^k','Contraire',"C'est la probabilité de l'évènement contraire : plus de ${{k}}$."),('1-Q^(k-1)','Borne',"« Au plus ${{k}}$ » compte aussi ${{k}}$ : le contraire demande ${{k}}$ échecs de suite."),('Q^(k-1)*PP','Exactement k',"C'est la probabilité qu'il en faille exactement ${{k}}$ : le succès peut arriver plus tôt.")],
  ["Le contraire d'« au plus ${{k}}$ » est « plus de ${{k}}$ » : ${{k}}$ échecs de suite.","$1-[q]^{ {{k}} }[r]$"],H9))
M(G,'O09b-moins-de-k',T9%2,"Probabilité de réussir en moins de k essais, à partir d'une situation.",GEO,'TCOMP-298',3,90,
 six("La probabilité qu'il faille **moins de** ${{k}}$ {m}",'1-Q^(k-1)',[('1-Q^k','Borne',"« Moins de ${{k}}$ » ne compte pas ${{k}}$ : le contraire demande seulement ${{eval:k-1}}$ échecs de suite."),('Q^(k-1)','Contraire',"C'est la probabilité de l'évènement contraire : au moins ${{k}}$."),('Q^(k-1)*PP','Exactement k',"C'est la probabilité qu'il en faille exactement ${{k}}$.")],
  ["Le contraire de « moins de ${{k}}$ » est « au moins ${{k}}$ » : ${{eval:k-1}}$ échecs de suite.",r"$1-[q]^{ %s }[r]$"%KM],H9,ek={'k':'3..4'}))
ENT=('Q^(u-1)-Q^v',[('Q^u-Q^v','Première borne oubliée',"Le rang ${{u}}$ compte aussi : il faut enlever les rangs jusqu'à ${{eval:u-1}}$ seulement."),('1-Q^v','Depuis 1',"C'est la probabilité d'en avoir au plus ${{v}}$ : enlève les rangs plus petits que ${{u}}$."),('Q^(u-1)-Q^(v-1)','Dernière borne oubliée',"Le rang ${{v}}$ compte aussi.")],
 ["Il en faut au moins ${{u}}$ : probabilité $[q]^{ {{eval:u-1}} }$","On enlève les cas où plus de ${{v}}$ essais sont nécessaires : probabilité $[q]^{ {{v}} }$","$[q]^{ {{eval:u-1}} }-[q]^{ {{v}} }[r]$"])
HE="Entre ${{u}}$ et ${{v}}$ : au moins ${{u}}$, mais pas plus de ${{v}}$."
M(G,'O10a-entrainement',"Entre a et b essais : entrainement","Probabilité que le premier succès arrive entre deux rangs, bornes comprises.",GEO,'TCOMP-298',3,120,[
 calc(DE,"La probabilité qu'il faille **3 ou 4** {m}",{'u':'3','v':'4'},*ENT,True,(),HE),
 calc(TIR,"La probabilité qu'il faille **entre** ${{u}}$ **et** ${{v}}$ {m}, bornes comprises,",{'u':'3','v':'5..6'},*ENT,False,(),HE)])
M(G,'O10b-entre-a-et-b',"Entre a et b essais, bornes comprises","Probabilité que le premier succès arrive entre deux rangs, à partir d'une situation.",GEO,'TCOMP-298',3,120,[
 calc(TIR,"La probabilité qu'il faille **entre** ${{u}}$ **et** ${{v}}$ {m}, bornes comprises,",{'u':'3..4','v':'6..8'},*ENT,False,(),HE),
 calc(APPEL,"La probabilité qu'il fasse **entre** ${{u}}$ **et** ${{v}}$ {m}, bornes comprises,",{'u':'3..5','v':'7..10'},*ENT,False,(),HE)])
