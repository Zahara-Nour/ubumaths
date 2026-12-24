On considère la fonction $f_k$ définie sur $]0\,;\,+\infty[$ par :

$$f_k(x)=1-x+\dfrac{k(1+\ln x)}{x}$$

où $k$ est un réel strictement positif et $\ln$ désigne la fonction logarithme népérien.

On désigne par $\mathcal{C}_k$ la représentation graphique de la fonction $f_k$ dans un repère orthonormé.

On admet que la fonction $f_k$ est deux fois dérivable sur $]0\,;\,+\infty[$. On note $f_k'$ sa dérivée première et $f_k''$ sa dérivée seconde.

**Partie A : étude d'un premier cas particulier**

Dans cette partie, on se place dans le cas $k=2$.

La courbe $\mathcal{C}_2$ est représentée sur le graphique ci-dessous. On précise que :

- le point $A$ est un point d'inflexion de la courbe $\mathcal{C}_2$ ;
- $T_2$ est la tangente à la courbe $\mathcal{C}_2$ au point $A$.

```courbe
x: -0.3 ; 3.6
y: -1.52 ; 2.4
grille: 0.5 ; 0.5
f(x) = 1-x+2*(1+ln(x))/x   rouge   nom=\mathcal{C}_2
t(x) = -(1+exp(-1))*x+1+4*exp(-0.5)   bleu pointillé   nom=T_2
points: A(1.6487 ; 1.1709)
description: Courbe C2 et sa tangente T2 au point A, en pointillés. La courbe monte de très bas près de l'axe des ordonnées, coupe l'axe des abscisses vers 0,3, atteint son point le plus haut un peu après 0,7, à une hauteur d'environ 2,1, puis descend, passe par A d'abscisse environ 1,6, et coupe de nouveau l'axe des abscisses vers 2,5. Elle est sous T2 avant A et au-dessus après A.
```

1. On considère une primitive $F_2$ de la fonction $f_2$ sur $]0\,;\,+\infty[$. Avec la précision permise par le graphique, donner les variations de la fonction $F_2$ sur l'intervalle $]0\,;\,3]$.
2. Parmi les trois courbes ci-dessous, indiquer celle qui représente $f_2'$ et celle qui représente $f_2''$. Justifier.

   **Courbe 1**

   ```courbe
   x: -0.3 ; 3.6
   y: -1.52 ; 2.4
   grille: 0.5 ; 0.5
   p(x) = -1-2*ln(x)/x^2   rouge
   description: Courbe 1. Elle descend depuis le haut du cadre, coupe l'axe des abscisses un peu après 0,7, atteint son point le plus bas vers l'abscisse 1,6, à une hauteur d'environ −1,4, puis remonte lentement en restant sous l'axe.
   ```

   **Courbe 2**

   ```courbe
   x: -0.3 ; 3.6
   y: -1.52 ; 2.4
   grille: 0.5 ; 0.5
   q(x) = (4*ln(x)-2)/x^3   rouge
   description: Courbe 2. Elle monte depuis le bas du cadre, à l'abscisse 1 environ, coupe l'axe des abscisses vers 1,6, puis reste un peu au-dessus de cet axe.
   ```

   **Courbe 3**

   ```courbe
   x: -0.3 ; 3.6
   y: -1.52 ; 2.4
   grille: 0.5 ; 0.5
   r(x) = ln(0.4*x)   rouge
   description: Courbe 3. Elle monte depuis le bas du cadre, à l'abscisse 0,5 environ, de moins en moins vite, coupe l'axe des abscisses vers 2,5 et continue de monter.
   ```

**Partie B : étude d'un second cas particulier**

Dans cette partie, on se place dans le cas $k=1$.

On considère la fonction $f_1$ définie sur $]0\,;\,+\infty[$ par :

$$f_1(x)=1-x+\dfrac{1+\ln x}{x}.$$

1.
   1. Montrer que pour tout réel $x>0$ :

      $$f_1'(x)=-1-\dfrac{\ln x}{x^2}.$$
   2. Déterminer la limite de $f_1'(x)$ lorsque $x$ tend vers $+\infty$.
2. On admet que :

   – l'axe des ordonnées est une asymptote de la courbe de $f_1'$ ;

   – pour tout réel $x>0$, $f_1''(x)=\dfrac{2\ln x-1}{x^3}$.

   On donne ci-dessous le tableau de variations de $f_1'$ sur l'intervalle $]0\,;\,+\infty[$.

   ```variation
   variable: x
   domain: ]0, \mathrm{e}^{1/2}, +inf

   variation: f_1'
     0: ||, right, +inf, top
     \mathrm{e}^{1/2}: -1-\frac{1}{2\mathrm{e}}, bottom
     +inf: -1, top
   ```

   1. Justifier les variations de la fonction $f_1'$ sur l'intervalle $]0\,;\,+\infty[$ et la valeur de l'extremum.
   2. Justifier la limite de la fonction $f_1'$ en $0$.
   3. Montrer qu'il existe une unique solution $\alpha$ à l'équation $f_1'(x)=0$ sur $]0\,;\,+\infty[$.

      En déduire que $f_1$ admet un maximum sur l'intervalle $]0\,;\,+\infty[$.
   4. Recopier et compléter les pointillés du programme écrit en langage Python ci-dessous, afin qu'il renvoie une valeur approchée à $10^{-2}$ près de la solution $\alpha$ de l'équation $f_1'(x)=0$ sur $]0\,;\,+\infty[$.

      ```python
      def d(x):
          return -1-ln(x)/x**2

      def alpha():
          u = 0.5
          while d(u) ... 0:
              u = ...
          return u
      ```

      On rappelle que `x**2` désigne $x^2$.

**Partie C :** $k$ **quelconque**

On considère la fonction $h$ définie sur $]0\,;\,+\infty[$ par

$$h(x)=\dfrac{1+\ln x}{x}$$

et la fonction $H$ définie sur $]0\,;\,+\infty[$ par

$$H(x)=\dfrac{1}{2}(1+\ln x)^2.$$

On admet que $H$ est dérivable sur $]0\,;\,+\infty[$.

1. Montrer que la fonction $H$ est une primitive de $h$.

On rappelle que $k$ est un réel strictement positif et que $f_k$ est la fonction définie sur $]0\,;\,+\infty[$ par :

$$f_k(x)=1-x+\dfrac{k(1+\ln x)}{x}.$$

2. Existe-t-il une valeur de $k$ pour laquelle la valeur moyenne de la fonction $f_k$ sur l'intervalle $[1\,;\,\mathrm{e}]$ est égale à $0$ ? Justifier.
