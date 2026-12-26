On sait résoudre l'équation $y'=ay+f$ quand une solution particulière est donnée. Mais comment trouver une solution quand personne ne la donne ? On étudie ici une méthode qui la fabrique : la **variation de la constante**.

**Le point de départ.** Soit ~a~ un réel non nul. Les solutions de $y'=ay$ sont les fonctions $x\mapsto Ce^{ax}$, où ~C~ est une constante réelle.

**L'idée.** Pour résoudre $y'=ay+f$, où ~f~ est une fonction qui n'est pas nulle, on garde la même écriture, mais on remplace la constante ~C~ par une **fonction** ~C~ :

$$y(x)=C(x)e^{ax}$$

La « constante » varie : c'est elle que l'on cherche. On n'oublie aucune fonction ~y~ en faisant cela, car il suffit de choisir $C(x)=y(x)e^{-ax}$.

**Le résultat.** Soit ~f~ une fonction définie sur un intervalle ~I~ et ~y~ une fonction dérivable sur ~I~. La fonction ~y~ est solution de $y'=ay+f$ sur ~I~ si, et seulement si, pour tout ~x~ de ~I~ :

$$C'(x)=f(x)e^{-ax}$$

Il ne reste donc qu'à trouver des primitives.

**Un exemple traité.** Résolvons $y'=2y+e^{3x}$ sur $\mathbb{R}$. Ici ~a=2~ et $f(x)=e^{3x}$, donc $C'(x)=e^{3x}e^{-2x}=e^x$. Les primitives sont $C(x)=e^x+K$, où ~K~ est un réel. En multipliant par $e^{2x}$, on obtient toutes les solutions : les fonctions $x\mapsto e^{3x}+Ke^{2x}$, où ~K~ est un réel.

1. **La méthode.** Démontrer le résultat énoncé ci-dessus.
2. **Une équation où l'essai naturel échoue.** On considère sur $\mathbb{R}$ l'équation $y'=2y+e^{2x}$. Démontrer qu'aucune fonction de la forme $x\mapsto\lambda e^{2x}$, où $\lambda$ est un réel, n'est solution. Résoudre ensuite l'équation.
3. **Une solution difficile à deviner.** Résoudre sur $\mathbb{R}$ l'équation :

   $$y'=-y+\dfrac{1}{1+e^x}$$

   Démontrer ensuite que toutes les solutions ont la même limite en $+\infty$. On pourra factoriser $1+e^x$ par $e^x$.
4. **Un médicament.** Une personne avale un comprimé. Le médicament passe peu à peu de l'estomac dans le sang, puis il est éliminé. On note $q(t)$ la quantité de médicament dans le sang, en milligrammes, ~t~ heures après la prise. On a $q(0)=0$ et, pour tout $t\geqslant0$ :

   $$q'(t)=-2q(t)+6e^{-t}$$

   Le terme $6e^{-t}$ est ce qui arrive de l'estomac, en mg par heure. Le terme $-2q(t)$ est ce qui est éliminé.
   a. À quel instant la quantité est-elle maximale, et combien vaut-elle alors ?
   b. Une autre personne élimine le médicament moins vite. Pour elle, $q(0)=0$ et $q'(t)=-q(t)+6e^{-t}$. Répondre à la même question, puis comparer les deux cas.
