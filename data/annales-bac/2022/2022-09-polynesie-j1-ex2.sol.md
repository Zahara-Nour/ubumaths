**Partie 1**

1.
   1. La fonction $f$ est un polynôme, donc elle est dérivable sur $[0\,;\,1]$. En développant, $f(x)=1{,}9x-1{,}9x^2$, donc :

      $$f'(x)=1{,}9-3{,}8x=1{,}9(1-2x)$$

      Donc $f'(x)$ a le signe de $1-2x$, qui est positif si $x\leqslant\dfrac{1}{2}$ et négatif si $x\geqslant\dfrac{1}{2}$.

      On calcule $f(0)=0$, $f(1)=0$ et $f\left(\dfrac{1}{2}\right)=1{,}9\times\dfrac{1}{4}=0{,}475$.

      ```variation
      variable: x
      domain: 0, 1/2, 1

      sign: f'(x)
        0,1/2: +
        1/2: z
        1/2,1: -

      variation: f(x)
        0: 0, bottom
        1/2: 0.475, top
        1: 0, bottom
      ```

      La fonction $f$ est croissante sur $\left[0\,;\,\dfrac{1}{2}\right]$ et décroissante sur $\left[\dfrac{1}{2}\,;\,1\right]$.
   2. La fonction $f$ est croissante sur $\left[0\,;\,\dfrac{1}{2}\right]$. Si $0\leqslant x\leqslant\dfrac{1}{2}$, alors :

      $$f(0)\leqslant f(x)\leqslant f\left(\dfrac{1}{2}\right)$$

      c'est-à-dire $0\leqslant f(x)\leqslant0{,}475$. Comme $0{,}475\leqslant\dfrac{1}{2}$, on a bien $f(x)\in\left[0\,;\,\dfrac{1}{2}\right]$.
2. Sur le graphique, les termes $u_0$, $u_1$, $u_2$ et $u_3$ sont de plus en plus grands et se rapprochent de l'abscisse du point d'intersection de la courbe $\mathcal{C}_f$ et de la droite $D$, autre que l'origine.

   On conjecture que la suite $(u_n)$ est croissante et qu'elle converge vers un nombre proche de $0{,}47$.
3.
   1. On note $\mathcal{P}(n)$ la propriété : $0\leqslant u_n\leqslant u_{n+1}\leqslant\dfrac{1}{2}$.
      - **Initialisation.** $u_0=0{,}1$ et $u_1=1{,}9\times0{,}1\times0{,}9=0{,}171$. On a bien $0\leqslant u_0\leqslant u_1\leqslant\dfrac{1}{2}$ : $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $0\leqslant u_n\leqslant u_{n+1}\leqslant\tfrac{1}{2}$. La fonction $f$ est croissante sur $\left[0\,;\,\tfrac{1}{2}\right]$, donc :

        $$f(0)\leqslant f(u_n)\leqslant f(u_{n+1})\leqslant f\left(\dfrac{1}{2}\right)$$

        c'est-à-dire :

        $$0\leqslant u_{n+1}\leqslant u_{n+2}\leqslant0{,}475$$

        Comme $0{,}475\leqslant\dfrac{1}{2}$, la propriété $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** On a $0\leqslant u_n\leqslant u_{n+1}\leqslant\dfrac{1}{2}$ pour tout entier naturel $n.$
   2. D'après la question précédente, la suite $(u_n)$ est croissante et majorée par $\dfrac{1}{2}$. D'après le théorème de convergence monotone, elle converge.
   3. On note $\ell$ la limite de la suite. La suite est croissante, donc $u_n\geqslant u_0=0{,}1$ pour tout $n$. De plus $u_n\leqslant\dfrac{1}{2}$, donc $0{,}1\leqslant\ell\leqslant\dfrac{1}{2}$.

      La fonction $f$ est dérivable, donc continue, sur $[0\,;\,1]$, et $u_{n+1}=f(u_n)$ pour tout $n$. La limite vérifie donc $f(\ell)=\ell$, c'est-à-dire :

      $$1{,}9\,\ell(1-\ell)=\ell$$

      Comme $\ell\geqslant0{,}1$, $\ell$ n'est pas nul et on peut diviser par $\ell$ :

      $$\begin{array}{rcl}1{,}9(1-\ell)=1&\iff&1{,}9-1{,}9\,\ell=1\\
      &\iff&1{,}9\,\ell=0{,}9\\
      &\iff&\ell=\dfrac{9}{19}\end{array}$$

      La suite $(u_n)$ converge vers $\dfrac{9}{19}\approx0{,}47$, ce qui confirme la conjecture.

**Partie 2**

1. Pour tout entier naturel $n$, on admet que $0\leqslant u_n\leqslant\left(\dfrac{1}{2}\right)^n$. Comme $-1<\dfrac{1}{2}<1$, on a :

   $$\lim\limits_{n\to+\infty}\left(\dfrac{1}{2}\right)^n=0$$

   D'après le théorème des gendarmes, la suite $(u_n)$ converge et sa limite est $0$.
2. La boucle calcule les termes de la suite $(u_n)$ tant que $u_n>10^{-p}$.

   Soit $p$ un entier naturel non nul. Le nombre $10^{-p}$ est strictement positif. Comme la suite $(u_n)$ converge vers $0$, l'intervalle ouvert $\left]{-}10^{-p}\,;\,10^{-p}\right[$, qui contient $0$, contient tous les termes de la suite à partir d'un certain rang.

   Il existe donc un entier $n$ tel que $u_n<10^{-p}$. Quand ce rang est atteint, au plus tard, la condition de la boucle est fausse : la boucle s'arrête et la commande `algo(p)` renvoie la valeur de `n`.
