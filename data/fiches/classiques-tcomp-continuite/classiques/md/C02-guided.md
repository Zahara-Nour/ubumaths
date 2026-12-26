Un ordinateur coûte ~1200~ €. Le vendeur propose de le payer en ~12~ **mensualités** de ~110~ € : on verse ~110~ € chaque mois, la première fois dans un mois. « Vous payez ~1320~ € au lieu de ~1200~ €, dit-il : c'est un crédit à ~10~ %. » A-t-il raison ?

Le jour de l'achat, on doit ~1200~ €. Chaque mois, la dette augmente de ~t~ fois elle-même : ce sont les intérêts. Elle diminue ensuite de ~110~ €. Le **taux mensuel** du crédit est le nombre ~t>0~ pour lequel la dette est nulle juste après la dernière mensualité. Par exemple, ~t=0.02~ correspond à ~2~ % par mois.

On note $D_n$ la dette, en euros, juste après la ~n~-ième mensualité, avec $D_0=1200$. On pose ~q=1+t~.

1. Suivre la dette.
   a. Justifier que $D_{n+1}=qD_n-110$ pour tout entier ~n~ de ~0~ à ~11~.
   b. Exprimer $D_1$, $D_2$ et $D_3$ en fonction de ~q~, sous forme développée.
   c. On admet que les calculs continuent de la même façon jusqu'à :

      $$D_{12}=1200q^{12}-110(q^{11}+q^{10}+\ldots+q+1)$$

      On pose $v=\dfrac{1}{q}$ et $S(v)=v+v^2+\ldots+v^{12}$. Montrer que $D_{12}=0$ équivaut à $S(v)=\dfrac{120}{11}$.
   d. On place une somme de $v^n$ euros, qui augmente chaque mois de ~t~ fois elle-même. Combien vaut-elle au bout de ~n~ mois ?
2. Un seul taux. On étudie la fonction ~S~ sur $[0\,;1]$.
   a. Montrer que ~S~ est strictement croissante sur $[0\,;1]$.
   b. Démontrer que l'équation $S(v)=\dfrac{120}{11}$ a une unique solution $\alpha$ dans $]0\,;1[$.
   c. Exprimer ~t~ en fonction de ~v~. Quand ~v~ diminue, le taux ~t~ augmente-t-il ou diminue-t-il ?
3. Calculer le taux mensuel. Voici un programme de dichotomie, à compléter :

   ```python
   def S(v):
       somme = 0
       for k in range(1, 13):
           somme = somme + v**k
       return somme

   a = 0.9
   b = 1
   i = 0
   while b - a > 10**(-6):
       c = (a + b) / 2
       if S(c) < 120/11:
           ...
       else:
           ...
       i = i + 1
   print(i, a, b)
   ```

   a. Calculer ~S(0.9)~ à la calculatrice. En déduire que $0.9<\alpha<1$.
   b. Compléter les deux lignes en pointillés.
   c. Sans exécuter le programme, déterminer la valeur de `i` qu'il affiche.
   d. Exécuter le programme. En déduire le taux mensuel, en pourcentage, arrondi au centième.
4. Le taux annuel. Le **taux annuel** ~T~ est le taux d'augmentation, en ~12~ mois, d'une dette sur laquelle on ne verse rien. C'est ainsi qu'est calculé le taux affiché dans un contrat de crédit, le TAEG (taux annuel effectif global).
   a. Montrer que $T=q^{12}-1$.
   b. Calculer ~T~, en pourcentage, arrondi au dixième. Comparer au taux annoncé par le vendeur.
   c. Les intérêts de tout le crédit s'élèvent à ~120~ €. Montrer que $D_0+D_1+\ldots+D_{11}=\dfrac{120}{t}$.
   d. En déduire la dette moyenne au cours des ~12~ mois. Où est l'erreur du vendeur ?
5. Payer en quatre fois. Un magasin propose de payer un achat de ~400~ € en quatre fois : ~108~ € le jour de l'achat (~100~ € et ~8~ € de frais), puis ~100~ € dans un mois, dans deux mois et dans trois mois. « Seulement ~2~ % de frais ! » On garde les notations ~t~, ~q~, ~v~ et ~T~ pour ce crédit.
   a. Justifier que la dette est de ~292~ € juste après le premier versement. En déduire que ~v+v^2+v^3=2.92~.
   b. Montrer que cette équation a une unique solution dans $]0\,;1[$.
   c. Encadrer cette solution par deux décimaux d'écart ~0.0001~.
   d. En déduire un encadrement du taux mensuel ~t~, puis du taux annuel ~T~. Que penser de l'argument du magasin ?
