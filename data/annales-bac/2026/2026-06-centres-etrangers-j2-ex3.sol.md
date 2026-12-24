**Partie A**

1. La fonction $f$ est de la forme $\ln(u)$, avec $u(x)=3x^2+2x$. Pour tout $x\geqslant2$ :

   $$f'(x)=\dfrac{u'(x)}{u(x)}=\dfrac{6x+2}{3x^2+2x}$$

   Comme $x\geqslant2$, on a $6x+2>0$ et $3x^2+2x>0$, donc $f'(x)>0$. La fonction $f$ est strictement croissante sur $[2\,;\,+\infty[$.
2.
   1. La fonction $g$ est dérivable sur $[2\,;\,+\infty[$ comme différence de fonctions dérivables, donc elle est continue. Elle est aussi strictement décroissante sur cet intervalle. De plus :

      $$g(2)=\ln(16)-2\approx0{,}77$$

      Donc $g(2)>0$, et $\lim\limits_{x\to+\infty}g(x)=-\infty$ : le nombre $0$ est compris entre $g(2)$ et la limite de $g$ en $+\infty$.

      D'après le corollaire du théorème des valeurs intermédiaires, l'équation $g(x)=0$ admet une unique solution $\alpha$ sur $[2\,;\,+\infty[$.
   2. À la calculatrice, $g(4{,}045)\approx0{,}001$ et $g(4{,}055)\approx-0{,}004$. Donc $4{,}045<\alpha<4{,}055,$ et la valeur arrondie au centième est :

      $$\alpha\approx4{,}05.$$
   3. La fonction $g$ est strictement décroissante et s'annule en $\alpha$. Elle est donc positive avant $\alpha$ et négative après.

      ```variation
      variable: x
      domain: 2, \alpha, +inf

      sign: g(x)
        2,\alpha: +
        \alpha: z
        \alpha,+inf: -
      ```

**Partie B**

Pour tout entier naturel $n$, $a_{n+1}=f(a_n)$, où $f$ est la fonction de la partie A.

1. On note $\mathcal{P}(n)$ la propriété : $2\leqslant a_n\leqslant\alpha$.
   - **Initialisation.** Par hypothèse, $2\leqslant a_0\leqslant\alpha$. Donc $\mathcal{P}(0)$ est vraie.
   - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $2\leqslant a_n\leqslant\alpha$. La fonction $f$ est croissante sur $[2\,;\,+\infty[$, donc :

     $$f(2)\leqslant f(a_n)\leqslant f(\alpha)$$

     Or $f(2)=\ln(16)\approx2{,}77$, donc $f(2)\geqslant2$. De plus, $g(\alpha)=0$ signifie que $f(\alpha)=\alpha$. On obtient $2\leqslant a_{n+1}\leqslant\alpha$ : $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel $n$, $2\leqslant a_n\leqslant\alpha$.
2. Soit $n$ un entier naturel. On calcule la différence de deux termes consécutifs :

   $$a_{n+1}-a_n=f(a_n)-a_n=g(a_n)$$

   D'après la question précédente, $a_n$ appartient à $[2\,;\,\alpha]$. D'après le tableau de signes de la partie A, $g$ est positive ou nulle sur cet intervalle. Donc $a_{n+1}-a_n\geqslant0$ : la suite $(a_n)$ est croissante.
3. La suite $(a_n)$ est croissante et majorée par $\alpha$. D'après le théorème de convergence des suites monotones, elle converge.
4. On note $\ell$ la limite de la suite $(a_n)$. Pour tout $n$, $2\leqslant a_n\leqslant\alpha$, donc, par passage à la limite, $2\leqslant\ell\leqslant\alpha$.

   La fonction $f$ est dérivable, donc continue sur $[2\,;\,+\infty[$, en particulier en $\ell$. La suite de terme général $f(a_n)$ converge donc vers $f(\ell)$. Or $f(a_n)=a_{n+1}$, et la suite $(a_{n+1})$ converge aussi vers $\ell$. Par unicité de la limite, $f(\ell)=\ell$, c'est-à-dire $g(\ell)=0$.

   D'après la partie A, l'équation $g(x)=0$ a pour unique solution $\alpha$ sur $[2\,;\,+\infty[$. Donc $\ell=\alpha$ : la suite $(a_n)$ converge vers $\alpha$.

**Partie C**

1. Le premier terme $a_0=2$ vérifie $2\leqslant a_0\leqslant\alpha$ : les résultats de la partie B s'appliquent. Donc, pour tout entier naturel $n$, $a_n\leqslant\alpha$.

   La suite $(b_n)$ est décroissante et converge vers $\alpha$, donc tous ses termes sont supérieurs ou égaux à sa limite : $\alpha\leqslant b_n$.

   Ainsi, pour tout entier naturel $n$, $a_n\leqslant\alpha\leqslant b_n$, donc $a_n\leqslant b_n$.
2.
   1. On programme la fonction à la calculatrice. L'instruction `algo(2)` renvoie $n=9$ et $a\approx4{,}044$.

      *Vérification :* on arrondit les termes au millième.

      | $n$ | $a_n$ | $b_n$ | $b_n-a_n$ |
      | --- | --- | --- | --- |
      | $8$ | $4{,}039$ | $4{,}053$ | $0{,}013$ |
      | $9$ | $4{,}044$ | $4{,}050$ | $0{,}006$ |

      La boucle s'arrête dès que l'écart est inférieur ou égal à $10^{-2}$, donc à $n=9$.
   2. L'entier $9$ est le plus petit rang $n$ pour lequel $b_n-a_n\leqslant10^{-2}$. Le nombre $4{,}044$ est la valeur arrondie de $a_9$.

      Or $a_9\leqslant\alpha\leqslant b_9$. L'écart entre $a_9$ et $\alpha$ est donc lui aussi inférieur ou égal à $10^{-2}$ : la valeur renvoyée, environ $4{,}044$, est une valeur approchée de $\alpha$, par défaut, à $10^{-2}$ près.
