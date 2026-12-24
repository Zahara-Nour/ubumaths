**Les parties A et B sont, dans une large mesure, indépendantes.**

**Partie A**

On considère la fonction $f$ définie sur l'intervalle $[1\,;\,+\infty[$ par

$$f(x)=\dfrac{\ln x}{x},$$

où $\ln$ désigne la fonction logarithme népérien.

1. Donner la limite de la fonction $f$ en $+\infty.$
2. On admet que la fonction $f$ est dérivable sur l'intervalle $[1\,;\,+\infty[$ et on note $f'$ sa fonction dérivée.
   1. Montrer que, pour tout nombre réel $x\geqslant1,$ $f'(x)=\dfrac{1-\ln x}{x^2}.$
   2. Justifier le tableau de signes suivant, donnant le signe de $f'(x)$ suivant les valeurs de $x.$

      ```variation
      variable: x
      domain: 1, \mathrm{e}, +inf

      sign: f'(x)
        1,\mathrm{e}: +
        \mathrm{e}: z
        \mathrm{e},+inf: -
      ```
   3. Dresser le tableau de variations complet de la fonction $f.$
3. Soit $k$ un nombre réel positif ou nul.
   1. Montrer que, si $0\leqslant k\leqslant\dfrac{1}{\mathrm{e}},$ l'équation $f(x)=k$ admet une unique solution sur l'intervalle $[1\,;\,\mathrm{e}].$
   2. Si $k>\dfrac{1}{\mathrm{e}},$ l'équation $f(x)=k$ admet-elle des solutions sur l'intervalle $[1\,;\,+\infty[$ ? Justifier.

**Partie B**

Soit $g$ la fonction définie sur $\mathbb{R}$ par :

$$g(x)=\mathrm{e}^{x/4}.$$

On considère la suite $(u_n)$ définie par $u_0=1$ et, pour tout entier naturel $n$ :

$$u_{n+1}=\mathrm{e}^{u_n/4}\quad\text{c'est-à-dire : }u_{n+1}=g(u_n).$$

1. Justifier que la fonction $g$ est croissante sur $\mathbb{R}.$
2. Montrer par récurrence que, pour tout entier naturel $n,$ on a : $u_n\leqslant u_{n+1}\leqslant\mathrm{e}.$
3. En déduire que la suite $(u_n)$ est convergente.

On note $\ell$ la limite de la suite $(u_n),$ et on admet que $\ell$ est solution de l'équation :

$$\mathrm{e}^{x/4}=x.$$

4. En déduire que $\ell$ est solution de l'équation $f(x)=\dfrac{1}{4},$ où $f$ est la fonction étudiée dans la **partie A**.
5. Donner une valeur approchée à $10^{-2}$ près de la limite $\ell$ de la suite $(u_n).$
