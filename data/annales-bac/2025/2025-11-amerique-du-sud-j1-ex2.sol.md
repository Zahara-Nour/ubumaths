1. **Affirmation 1 : fausse.**

   Une poignée de main correspond à un couple formé d'un joueur de la première équipe et d'un joueur de la seconde. D'après le principe multiplicatif, le nombre de ces couples est $22\times25=550$.

   Il y a eu 550 poignées de main, et non 47.
2. **Affirmation 2 : fausse.**

   Les trois premiers reçoivent le même prix : leur ordre ne compte pas. Distribuer les prix revient à choisir 3 concurrents parmi 18, c'est-à-dire une combinaison de 3 éléments parmi 18 :

   $$\dbinom{18}{3}=\dfrac{18\times17\times16}{3\times2\times1}=\dfrac{4\,896}{6}=816.$$

   Il y a 816 possibilités. Le nombre $4\,896$ est celui des podiums *ordonnés*.
3. **Affirmation 3 : vraie.**

   Sur un podium, l'ordre compte. On construit un podium dont Jacques fait partie :

   - on choisit la place de Jacques : 3 possibilités ;
   - on choisit, dans l'ordre, les deux autres sportifs parmi les 6 restants : $6\times5=30$ possibilités.

   D'après le principe multiplicatif, il y a $3\times30=90$ podiums dont Jacques fait partie.
4. **Affirmation 4 : vraie.**

   On cherche les valeurs de $X_1$ et $X_2$ dont la somme est $4$. Dans le tableau, seules conviennent $2+2$, $-1+5$ et $5+(-1)$.

   Les variables $X_1$ et $X_2$ sont indépendantes, donc la probabilité de chaque couple de valeurs est le produit des probabilités :

   - $P(X_1=2\,;\,X_2=2)=0{,}3\times0{,}3=0{,}09$ ;
   - $P(X_1=-1\,;\,X_2=5)=0{,}4\times0{,}2=0{,}08$ ;
   - $P(X_1=5\,;\,X_2=-1)=0{,}2\times0{,}4=0{,}08$.

   Ces trois évènements sont incompatibles, donc $P(Y=4)=0{,}09+0{,}08+0{,}08=0{,}25$.
5. **Affirmation 5 : vraie.**

   On cherche la probabilité de $X\geqslant18$ sachant $X\geqslant15$. Si $X\geqslant18$, alors $X\geqslant15$ : l'intersection des deux évènements est donc l'évènement $X\geqslant18$. Ainsi :

   $$P_{X\geqslant15}(X\geqslant18)=\dfrac{P(X\geqslant18)}{P(X\geqslant15)}$$

   À la calculatrice :

   - $P(X\geqslant18)=1-P(X\leqslant17)\approx0{,}4049$ ;
   - $P(X\geqslant15)=1-P(X\leqslant14)\approx0{,}9327$.

   Le quotient vaut environ $0{,}434$ à $10^{-3}$ près.
