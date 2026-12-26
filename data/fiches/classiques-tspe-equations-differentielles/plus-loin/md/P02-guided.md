On sait résoudre l'équation $y'=ay+f$ quand une solution particulière est donnée. Mais comment trouver une solution quand personne ne la donne ? On étudie ici une méthode qui la fabrique : la **variation de la constante**.

**Le point de départ.** Soit ~a~ un réel non nul. Les solutions de $y'=ay$ sont les fonctions $x\mapsto Ce^{ax}$, où ~C~ est une constante réelle.

**L'idée.** Pour résoudre $y'=ay+f$, où ~f~ est une fonction qui n'est pas nulle, on garde la même écriture, mais on remplace la constante ~C~ par une **fonction** ~C~ :

$$y(x)=C(x)e^{ax}$$

La « constante » varie : c'est elle que l'on cherche. On n'oublie aucune fonction ~y~ en faisant cela, car il suffit de choisir $C(x)=y(x)e^{-ax}$. On va voir que $C'$ est facile à calculer ; il ne reste alors qu'à trouver ses primitives.

1. **La méthode, démontrée.** Soit ~a~ un réel non nul, ~f~ une fonction définie sur un intervalle ~I~ et ~y~ une fonction dérivable sur ~I~. Pour tout ~x~ de ~I~, on pose $C(x)=y(x)e^{-ax}$.
   a. Justifier que ~C~ est dérivable sur ~I~ et que $y(x)=C(x)e^{ax}$ pour tout ~x~ de ~I~.
   b. Démontrer que, pour tout ~x~ de ~I~ :

      $$y'(x)-ay(x)=C'(x)e^{ax}$$

   c. En déduire que ~y~ est solution de $y'=ay+f$ sur ~I~ si, et seulement si, pour tout ~x~ de ~I~ :

      $$C'(x)=f(x)e^{-ax}$$

2. **Deux équations sur $\mathbb{R}$.**
   a. On considère l'équation $y'=2y+e^{3x}$. Calculer $C'(x)$, trouver toutes les fonctions ~C~ possibles, puis toutes les solutions de l'équation.
   b. On considère maintenant l'équation $y'=2y+e^{2x}$. Démontrer qu'aucune fonction de la forme $x\mapsto\lambda e^{2x}$, où $\lambda$ est un réel, n'est solution.
   c. Résoudre l'équation $y'=2y+e^{2x}$ par la méthode de la question 1.
3. **Une solution difficile à deviner.** On considère sur $\mathbb{R}$ l'équation :

   $$y'=-y+\dfrac{1}{1+e^x}$$

   a. Démontrer que $C'(x)=\dfrac{e^x}{1+e^x}$. Reconnaître une forme connue et en déduire toutes les solutions.
   b. Démontrer que $\ln(1+e^x)=x+\ln(1+e^{-x})$ pour tout réel ~x~.
   c. En déduire que toutes les solutions ont la même limite en $+\infty$, et la donner.
4. **Un médicament.** Une personne avale un comprimé. Le médicament passe peu à peu de l'estomac dans le sang, puis il est éliminé. On note $q(t)$ la quantité de médicament dans le sang, en milligrammes, ~t~ heures après la prise. On a $q(0)=0$ et, pour tout $t\geqslant0$ :

   $$q'(t)=-2q(t)+6e^{-t}$$

   Le terme $6e^{-t}$ est ce qui arrive de l'estomac, en mg par heure. Le terme $-2q(t)$ est ce qui est éliminé.
   a. Déterminer $q(t)$ par la méthode de la question 1. La variable s'appelle ici ~t~ au lieu de ~x~.
   b. Étudier les variations de ~q~ sur $[0\,;+\infty[$. À quel instant la quantité est-elle maximale ? Combien vaut-elle alors ?
   c. Une autre personne élimine le médicament moins vite. Pour elle, $q(0)=0$ et $q'(t)=-q(t)+6e^{-t}$. Répondre aux mêmes questions, puis comparer les deux cas.
5. **Quand ~a~ n'est plus un nombre fixe.** Sur l'intervalle $]0\,;+\infty[$, on considère l'équation :

   $$y'=-\dfrac{1}{x}\,y+4x^2$$

   Le nombre ~a~ est remplacé par $-\dfrac{1}{x}$, qui dépend de ~x~. La même idée fonctionne encore.
   a. Soit ~K~ un réel. Vérifier que la fonction $x\mapsto\dfrac{K}{x}$ est solution de $y'=-\dfrac{1}{x}\,y$ sur $]0\,;+\infty[$.
   b. Soit ~y~ une fonction dérivable sur $]0\,;+\infty[$. On écrit $y(x)=\dfrac{C(x)}{x}$, avec $C(x)=x\,y(x)$. Démontrer que ~y~ est solution de l'équation si, et seulement si, $C'(x)=4x^3$ pour tout ~x>0~. En déduire toutes les solutions.
   c. Parmi ces solutions, lesquelles ont une limite finie en ~0~ ?
