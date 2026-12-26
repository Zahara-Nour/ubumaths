**Partie A**

1. La fonction exponentielle est continue, donc $\lim\limits_{x\to0}\mathrm{e}^{-x}=\mathrm{e}^0=1$. De plus, $\lim\limits_{x\to0}\ln(x)=-\infty$. Par somme :

   $$\lim\limits_{x\to0}f(x)=-\infty.$$
2. La dérivée de $x\mapsto\mathrm{e}^{-x}$ est $x\mapsto-\mathrm{e}^{-x}$ et celle de $\ln$ est $x\mapsto\dfrac{1}{x}$. Donc, pour tout réel $x$ de $]0\,;\,1]$, on obtient :

   $$f'(x)=-\mathrm{e}^{-x}+\dfrac{1}{x}=\dfrac{-x\mathrm{e}^{-x}+1}{x}$$

   Donc $f'(x)=\dfrac{1-x\mathrm{e}^{-x}}{x}$.
3. Soit $x$ un réel de $]0\,;\,1]$. Comme $-x<0$ et que la fonction exponentielle est strictement croissante, $\mathrm{e}^{-x}<\mathrm{e}^0=1$. Comme $x>0$, on peut multiplier par $x$ sans changer le sens : $x\mathrm{e}^{-x}<x$. Or $x\leqslant1$, donc :

   $$x\mathrm{e}^{-x}<1.$$

   On en déduit $1-x\mathrm{e}^{-x}>0$. Comme $x>0$, on a $f'(x)>0$ pour tout $x$ de $]0\,;\,1]$ : la fonction $f$ est strictement croissante sur $]0\,;\,1]$.

   De plus, $f(1)=\mathrm{e}^{-1}+\ln(1)=\mathrm{e}^{-1}$.

   ```variation
   variable: x
   domain: ]0, 1

   sign: f'(x)
     0: ||
     0,1: +

   variation: f(x)
     0: ||, right, -inf, bottom
     1: \mathrm{e}^{-1}, top
   ```
4. La fonction $f$ est dérivable, donc continue, sur $]0\,;\,1]$. Elle y est strictement croissante. De plus :

   $$\lim\limits_{x\to0}f(x)=-\infty\quad\text{et}\quad f(1)=\mathrm{e}^{-1}>0$$

   Le nombre $0$ appartient donc à l'intervalle $]{-}\infty\,;\,\mathrm{e}^{-1}]$. D'après le corollaire du théorème des valeurs intermédiaires (cas des fonctions strictement monotones), il existe un unique réel $\ell$ de $]0\,;\,1]$ tel que $f(\ell)=0$.

**Partie B**

1.
   1. On applique les relations avec $n=0$ :

      $$a_1=\mathrm{e}^{-b_0}=\mathrm{e}^{-1}\approx0{,}37$$

      et

      $$b_1=\mathrm{e}^{-a_0}=\mathrm{e}^{-0{,}1}\approx0{,}90.$$
   2. On complète les deux lignes :

      ```python
      from math import exp

      def termes(n):
          a = 1/10
          b = 1
          for k in range(0, n):
              c = exp(-b)
              b = exp(-a)
              a = c
          return (a, b)
      ```

      *Explication :* la variable `c` garde le nouveau terme $a_{n+1}$, car l'ancienne valeur de `a` sert encore à calculer $b_{n+1}$.

      *Remarque :* la première ligne n'est pas dans le sujet. Elle est nécessaire pour exécuter le programme, car la fonction `exp` vient du module `math`.
2.
   1. On note $\mathcal{P}(n)$ la propriété : $0<a_n\leqslant a_{n+1}\leqslant b_{n+1}\leqslant b_n\leqslant1$.
      - **Initialisation.** On a $a_0=0{,}1$, $a_1\approx0{,}37$, $b_1\approx0{,}90$ et $b_0=1$. Donc $0<a_0\leqslant a_1\leqslant b_1\leqslant b_0\leqslant1$ : $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie. La fonction $x\mapsto\mathrm{e}^{-x}$ est décroissante sur $\mathbb{R}$ : elle change l'ordre. De $0<a_n\leqslant a_{n+1}\leqslant b_{n+1}\leqslant b_n$, on déduit :

        $$\mathrm{e}^{-b_n}\leqslant\mathrm{e}^{-b_{n+1}}\leqslant\mathrm{e}^{-a_{n+1}}\leqslant\mathrm{e}^{-a_n}\leqslant\mathrm{e}^0$$

        D'après les relations de définition des suites, cela s'écrit :

        $$a_{n+1}\leqslant a_{n+2}\leqslant b_{n+2}\leqslant b_{n+1}\leqslant1$$

        De plus $a_{n+1}=\mathrm{e}^{-b_n}>0$, car une exponentielle est strictement positive. Donc $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout entier naturel $n,$ $0<a_n\leqslant a_{n+1}\leqslant b_{n+1}\leqslant b_n\leqslant1$.
   2. D'après la question précédente :

      – la suite $(a_n)$ est croissante et majorée par $1$ ;

      – la suite $(b_n)$ est décroissante et minorée par $0$.

      D'après le théorème de convergence des suites monotones, les suites $(a_n)$ et $(b_n)$ sont convergentes.
3.
   1. Par définition de $f$, on a $f(A)=\mathrm{e}^{-A}+\ln(A)$. Or $\mathrm{e}^{-A}=B$ et $A=\mathrm{e}^{-B}$, donc :

      $$f(A)=B+\ln\left(\mathrm{e}^{-B}\right)=B-B=0.$$
   2. De la même façon, $\mathrm{e}^{-B}=A$ et $B=\mathrm{e}^{-A}$, donc :

      $$f(B)=\mathrm{e}^{-B}+\ln(B)=A-A=0$$

      Les réels $A$ et $B$ appartiennent à $]0\,;\,1]$ et vérifient $f(A)=0$ et $f(B)=0$. Or, d'après la question 4 de la partie A, l'équation $f(x)=0$ a une unique solution $\ell$ dans $]0\,;\,1]$. Donc $A=B=\ell$, et :

      $$A-B=0.$$
