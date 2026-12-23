Un des objectifs de cet exercice est de déterminer une approximation du nombre réel $\ln(2)$, en utilisant une des méthodes du mathématicien anglais Henry Briggs au XVIᵉ siècle.

On désigne par $(u_n)$ la suite définie par $u_0=2$ et, pour tout entier naturel $n$,

$$u_{n+1}=\sqrt{u_n}$$

**Partie A**

1.
   1. Donner la valeur exacte de $u_1$ et de $u_2$.
   2. Émettre une conjecture, à l'aide de la calculatrice, sur le sens de variation et la limite éventuelle de la suite.
2.
   1. Montrer par récurrence que pour tout entier naturel $n$, $1\leqslant u_{n+1}\leqslant u_n$.
   2. En déduire que la suite $(u_n)$ est convergente.
   3. Résoudre dans l'intervalle $[0\,;\,+\infty[$ l'équation $\sqrt{x}=x$.
   4. Déterminer, en justifiant, la limite de la suite $(u_n)$.

**Partie B**

On désigne par $(v_n)$ la suite définie pour tout entier naturel $n$ par $v_n=\ln(u_n)$.

1.
   1. Démontrer que la suite $(v_n)$ est géométrique de raison $\dfrac{1}{2}$.
   2. Exprimer $v_n$ en fonction de $n$, pour tout entier naturel $n$.
   3. En déduire que, pour tout entier naturel $n$, $\ln(2)=2^n\ln(u_n)$.
2. On a tracé ci-dessous dans un repère orthonormé la courbe $\mathcal{C}$ de la fonction $\ln$ et la tangente $T$ à la courbe $\mathcal{C}$ au point d'abscisse $1$.

   Une équation de la droite $T$ est $y=x-1$.

   Les points $A_0$, $A_1$, $A_2$ ont pour abscisses respectives $u_0$, $u_1$ et $u_2$ et pour ordonnée $0$.

   ```courbe
   x: -0.2 ; 2.2
   y: -0.2 ; 1.2
   grille: 1 ; 0.5
   t(x) = 0.5766+0*sqrt((x-1.779)*(1.781-x)) sur [1.778 ; 1.782]   bleu   nom=T
   c(x) = 0.5+0*sqrt((x-1.999)*(2.001-x)) sur [1.998 ; 2.002]   rouge   nom=\mathcal{C}
   f(x) = ln(x)   rouge
   g(x) = x-1   bleu
   points: A0(2 ; 0), A1(1.414 ; 0), A2(1.189 ; 0)
   description: La courbe C de la fonction ln et sa tangente T au point d'abscisse 1. T est au-dessus de C, et les deux se confondent presque près de 1. Sur l'axe des abscisses, les points A0, A1 et A2, de plus en plus proches de 1.
   ```

   On décide de prendre $x-1$ comme approximation de $\ln(x)$ lorsque $x$ appartient à l'intervalle $]0{,}99\,;\,1{,}01[$.

   1. Déterminer à l'aide de la calculatrice le plus petit entier naturel $k$ tel que $u_k$ appartienne à l'intervalle $]0{,}99\,;\,1{,}01[$ et donner une valeur approchée de $u_k$ à $10^{-5}$ près.
   2. En déduire une approximation de $\ln(u_k)$.
   3. Déduire des questions **1. c)** et **2. b)** de la **partie B** une approximation de $\ln(2)$.
3. On généralise la méthode précédente à tout réel $a$ strictement supérieur à $1$.

   Recopier et compléter l'algorithme ci-dessous afin que l'appel `Briggs(a)` renvoie une approximation de $\ln(a)$.

   On rappelle que l'instruction en langage Python `sqrt(a)` correspond à $\sqrt{a}$.

   ```python
   from math import *
   def Briggs(a):
       n = 0
       while a >= 1.01:
           a = sqrt(a)
           n = n + 1
       L = ...
       return L
   ```
