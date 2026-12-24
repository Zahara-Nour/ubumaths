Soit $f$ une fonction définie et deux fois dérivable sur $\mathbb{R}$. On note $f'$ sa fonction dérivée et $f''$ sa dérivée seconde.

Dans le repère orthonormé ci-dessous ont été représentés :

- la courbe représentative $\mathcal{C}_f$ de la fonction $f\,;$
- la tangente $T$ à $\mathcal{C}_f$ en son point $N(0\,;\,2)$ ;
- le point $M(-2\,;\,0)$ appartenant à $\mathcal{C}_f$ et $P(2\,;\,0)$ appartenant à la tangente $T$.

On précise que la fonction $f$ est strictement positive sur l'intervalle $[0\,;\,+\infty[$ et qu'elle est strictement croissante sur l'intervalle $]-\infty\,;\,-1]$.

```courbe
x: -2.5 ; 5.5
y: -2.2 ; 3.8
grille: 1 ; 1
taille: grande
f(x) = (x+2)*exp(-x)   rouge   nom=\mathcal{C}_f
t(x) = 2-x   noir   nom=T
points: M(-2 ; 0), N(0 ; 2), P(2 ; 0)
description: La courbe de f monte, coupe l'axe des abscisses au point M(-2 ; 0), atteint son point le plus haut à l'abscisse -1, un peu en dessous de 3, puis redescend en passant par N(0 ; 2) et se rapproche de l'axe des abscisses en restant au-dessus. La droite T passe par N et par P(2 ; 0) ; elle est au-dessus de la courbe avant N et en dessous après N.
```

**Partie A : étude graphique**

On répondra aux questions suivantes en utilisant le graphique.

1.
   1. Donner $f(0)$.
   2. Déterminer $f'(0)$.
2. Résoudre l'équation $f(x)=0$.
3. La fonction $f$ est-elle convexe sur $\mathbb{R}$ ? Justifier.
4. Parmi les courbes suivantes, indiquer laquelle peut représenter une primitive de la fonction $f$ sur $\mathbb{R}$. Justifier.

   **Courbe 1**

   ```courbe
   x: -2.5 ; 8
   y: -8 ; 3
   grille: 1 ; 1
   p(x) = -(x+1)*exp(-x)   rouge
   description: Courbe 1. Elle descend depuis le haut, coupe l'axe des abscisses en -1, atteint son point le plus bas en (0 ; -1), puis remonte vers l'axe des abscisses en restant en dessous.
   ```

   **Courbe 2**

   ```courbe
   x: -4 ; 6
   y: -8 ; 3
   grille: 1 ; 1
   q(x) = -(x+3)*exp(-x)   rouge
   description: Courbe 2. Elle descend depuis le haut, coupe l'axe des abscisses en -3, atteint son point le plus bas à l'abscisse -2, vers -7,4, puis remonte en passant par (0 ; -3) et se rapproche de l'axe des abscisses en restant en dessous.
   ```

   **Courbe 3**

   ```courbe
   x: -2.5 ; 8
   y: -8 ; 3
   grille: 1 ; 1
   r(x) = -(x-1)*exp(-x)   rouge
   description: Courbe 3. Elle descend depuis le haut, passe par (0 ; 1), coupe l'axe des abscisses en 1, atteint son point le plus bas à l'abscisse 2, un peu en dessous de l'axe, puis remonte très lentement vers cet axe.
   ```

**Partie B : recherche d'une expression algébrique**

On admet que la fonction $f$ est de la forme

$$f(x)=(ax+b)\,\mathrm{e}^{\lambda x},$$

où $a$, $b$ et $\lambda$ sont des constantes réelles.

Pour répondre aux questions suivantes, on utilisera les résultats de la partie A.

1. Justifier que $b=2$.
2. Justifier que $-2a+b=0$ puis en déduire la valeur de $a$.
3. Déterminer une expression algébrique de $f$. Justifier.

**Partie C : étude algébrique**

On admet que la fonction $f$ est définie sur $\mathbb{R}$ par

$$f(x)=(x+2)\,\mathrm{e}^{-x}.$$

1. Déterminer la limite de $f$ en $-\infty$.
2. On admet que $f'(x)=(-x-1)\,\mathrm{e}^{-x}$. Dresser le tableau de variations complet de $f$.

   Justifier.
3.
   1. Étudier la convexité de $f$.
   2. Préciser les coordonnées des éventuels points d'inflexion de la courbe $\mathcal{C}_f$.
4. Pour tout nombre réel $t\geqslant0$, on pose :

   $$I(t)=\displaystyle\int_{-2}^tf(x)\,\mathrm{d}x.$$

   1. En utilisant une intégration par parties, montrer que :

      $$I(t)=(-t-3)\,\mathrm{e}^{-t}+\mathrm{e}^2.$$
   2. En déduire un exemple de surface non limitée dont l'aire est finie.
