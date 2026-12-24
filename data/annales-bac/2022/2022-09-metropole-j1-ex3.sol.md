**Partie A**

1. Par croissances comparées :

   $$\lim\limits_{x\to+\infty}f(x)=\lim\limits_{x\to+\infty}\dfrac{\ln x}{x}=0.$$
2.
   1. La fonction $f$ est de la forme $\dfrac{u}{v},$ avec $u(x)=\ln x$ et $v(x)=x.$ On a $u'(x)=\tfrac{1}{x}$ et $v'(x)=1.$ Pour tout $x\geqslant1$ :

      $$f'(x)=\dfrac{\tfrac{1}{x}\times x-\ln x\times1}{x^2}=\dfrac{1-\ln x}{x^2}.$$
   2. Pour tout $x\geqslant1,$ on a $x^2>0,$ donc $f'(x)$ a le signe de $1-\ln x.$

      Or $1-\ln x>0$ équivaut à $\ln x<1,$ c'est-à-dire à $x<\mathrm{e},$ car la fonction $\ln$ est strictement croissante et $\ln\mathrm{e}=1.$ De même, $1-\ln x=0$ équivaut à $x=\mathrm{e}.$

      Donc $f'(x)$ est strictement positif sur $[1\,;\,\mathrm{e}[,$ nul en $\mathrm{e}$ et strictement négatif sur $]\mathrm{e}\,;\,+\infty[$ : c'est le tableau donné.
   3. Comme $\ln1=0$ et $\ln\mathrm{e}=1,$ on a $f(1)=0$ et $f(\mathrm{e})=\dfrac{1}{\mathrm{e}}.$ La limite en $+\infty$ vient de la question 1.

      ```variation
      variable: x
      domain: 1, \mathrm{e}, +inf

      sign: f'(x)
        1,\mathrm{e}: +
        \mathrm{e}: z
        \mathrm{e},+inf: -

      variation: f(x)
        1: 0, bottom
        \mathrm{e}: \dfrac{1}{\mathrm{e}}, top
        +inf: 0, bottom
      ```
3.
   1. La fonction $f$ est dérivable, donc continue, sur $[1\,;\,\mathrm{e}].$ Elle est strictement croissante sur cet intervalle, car $f'$ y est strictement positive sauf en $\mathrm{e}.$ De plus, $f(1)=0$ et $f(\mathrm{e})=\dfrac{1}{\mathrm{e}}.$

      Le nombre $k$ est compris entre $f(1)$ et $f(\mathrm{e}).$ D'après le corollaire du théorème des valeurs intermédiaires (cas des fonctions strictement monotones), l'équation $f(x)=k$ admet une unique solution sur $[1\,;\,\mathrm{e}].$
   2. D'après le tableau de variations, $\dfrac{1}{\mathrm{e}}$ est le maximum de $f$ sur $[1\,;\,+\infty[.$ Pour tout $x\geqslant1,$ on a donc :

      $$f(x)\leqslant\dfrac{1}{\mathrm{e}}<k$$

      L'équation $f(x)=k$ n'admet donc **aucune solution** sur $[1\,;\,+\infty[$ lorsque $k>\dfrac{1}{\mathrm{e}}.$

**Partie B**

1. La fonction $g$ est de la forme $\mathrm{e}^u,$ avec $u(x)=\dfrac{x}{4}$ et $u'(x)=\dfrac{1}{4}.$ Elle est dérivable sur $\mathbb{R}$ et, pour tout réel $x$ :

   $$g'(x)=\dfrac{1}{4}\,\mathrm{e}^{x/4}$$

   Une exponentielle est strictement positive, donc $g'(x)>0$ : la fonction $g$ est croissante sur $\mathbb{R}.$
2. On note $\mathcal{P}(n)$ la propriété : $u_n\leqslant u_{n+1}\leqslant\mathrm{e}.$
   - **Initialisation.** On a $u_0=1$ et $u_1=\mathrm{e}^{1/4}.$ Comme $0\leqslant\tfrac{1}{4}\leqslant1$ et que la fonction exponentielle est croissante, $\mathrm{e}^0\leqslant\mathrm{e}^{1/4}\leqslant\mathrm{e}^1,$ c'est-à-dire $u_0\leqslant u_1\leqslant\mathrm{e}$ : $\mathcal{P}(0)$ est vraie.
   - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $u_n\leqslant u_{n+1}\leqslant\mathrm{e}.$ La fonction $g$ est croissante sur $\mathbb{R},$ donc :

     $$g(u_n)\leqslant g(u_{n+1})\leqslant g(\mathrm{e})$$

     Or $g(u_n)=u_{n+1},$ $g(u_{n+1})=u_{n+2}$ et $g(\mathrm{e})=\mathrm{e}^{\mathrm{e}/4}.$ Comme $\mathrm{e}\leqslant4,$ on a $\tfrac{\mathrm{e}}{4}\leqslant1,$ donc $\mathrm{e}^{\mathrm{e}/4}\leqslant\mathrm{e}.$ On obtient $u_{n+1}\leqslant u_{n+2}\leqslant\mathrm{e}.$ Donc $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel $n,$ $u_n\leqslant u_{n+1}\leqslant\mathrm{e}.$
3. D'après la question précédente, la suite $(u_n)$ est croissante et majorée par $\mathrm{e}.$ Or toute suite croissante majorée converge : la suite $(u_n)$ est convergente.
4. Par hypothèse, $\mathrm{e}^{\ell/4}=\ell.$ La suite $(u_n)$ est croissante et majorée par $\mathrm{e},$ avec $u_0=1.$ Tous ses termes sont donc compris entre $1$ et $\mathrm{e},$ et sa limite aussi : $1\leqslant\ell\leqslant\mathrm{e}.$

   Comme $\ell>0,$ on peut prendre le logarithme de chaque membre :

   $$\dfrac{\ell}{4}=\ln\ell$$

   On divise par $\ell,$ qui n'est pas nul : $\tfrac{\ln\ell}{\ell}=\tfrac{1}{4}.$ Comme $\ell\geqslant1,$ cela s'écrit $f(\ell)=\tfrac{1}{4}$ : $\ell$ est bien solution de l'équation $f(x)=\tfrac{1}{4}.$
5. On a $0\leqslant\tfrac{1}{4}\leqslant\tfrac{1}{\mathrm{e}},$ car $\mathrm{e}\leqslant4.$ D'après la question A.3.a, l'équation $f(x)=\tfrac{1}{4}$ a une unique solution sur $[1\,;\,\mathrm{e}].$ Comme $1\leqslant\ell\leqslant\mathrm{e},$ cette solution est $\ell.$

   On encadre $\ell$ à la calculatrice, en utilisant la croissance de $f$ sur $[1\,;\,\mathrm{e}]$ :

   – $f(1{,}42)\approx0{,}2469,$ plus petit que $0{,}25$ ;

   – $f(1{,}43)\approx0{,}2501,$ plus grand que $0{,}25.$

   Donc $1{,}42<\ell<1{,}43.$ Une valeur approchée de $\ell$ à $10^{-2}$ près est $1{,}43.$
