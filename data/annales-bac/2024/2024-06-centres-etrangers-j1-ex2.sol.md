1.
   1. Pour tout $x$ de $[0\,;\,1]$ :

      $$\begin{array}{rcl}f(x)=x&\iff&2x\,\mathrm{e}^{-x}-x=0\\
      &\iff&x\left(2\,\mathrm{e}^{-x}-1\right)=0\end{array}$$

      Un produit est nul si et seulement si l'un de ses facteurs est nul. Donc $x=0$ ou $2\,\mathrm{e}^{-x}=1$. On résout la seconde équation :

      $$\begin{array}{rcl}2\,\mathrm{e}^{-x}=1&\iff&\mathrm{e}^{x}=2\\
      &\iff&x=\ln(2)\end{array}$$

      Comme $\ln(2)\approx0{,}69$, ce nombre appartient à $[0\,;\,1]$. L'équation $f(x)=x$ a donc deux solutions dans $[0\,;\,1]$ : $0$ et $\ln(2)$.
   2. On dérive un produit. La dérivée de $x\mapsto\mathrm{e}^{-x}$ est $x\mapsto-\mathrm{e}^{-x}$. Pour tout $x$ de $[0\,;\,1]$ :

      $$\begin{array}{rcl}f'(x)&=&2\,\mathrm{e}^{-x}+2x\times\left(-\mathrm{e}^{-x}\right)\\
      &=&2(1-x)\,\mathrm{e}^{-x}.\end{array}$$
   3. Comme $2\,\mathrm{e}^{-x}>0$, $f'(x)$ a le signe de $1-x$ : il est strictement positif sur $[0\,;\,1[$ et nul en $1$. De plus, $f(0)=0$ et $f(1)=2\,\mathrm{e}^{-1}=\dfrac{2}{\mathrm{e}}\approx0{,}74$.

      ```variation
      variable: x
      domain: 0, 1

      sign: f'(x)
        0,1: +
        1: z

      variation: f(x)
        0: 0, bottom
        1: \frac{2}{\mathrm{e}}, top
      ```

      La fonction $f$ est strictement croissante sur $[0\,;\,1]$.
2.
   1. On note $\mathcal{P}(n)$ la propriété : $0\leqslant u_n<u_{n+1}\leqslant1$.
      - **Initialisation.** $u_0=0{,}1$ et $u_1=f(0{,}1)=0{,}2\,\mathrm{e}^{-0{,}1}\approx0{,}18$. Donc $0\leqslant u_0<u_1\leqslant1$ : $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $0\leqslant u_n<u_{n+1}\leqslant1$. La fonction $f$ est strictement croissante sur $[0\,;\,1]$, donc elle conserve l'ordre :

        $$f(0)\leqslant f(u_n)<f(u_{n+1})\leqslant f(1)$$

        Or $f(0)=0$ et $f(1)=\dfrac{2}{\mathrm{e}}\leqslant1$. Donc $0\leqslant u_{n+1}<u_{n+2}\leqslant1$ : $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout entier $n\geqslant0$, $0\leqslant u_n<u_{n+1}\leqslant1$.
   2. D'après la question précédente, pour tout entier naturel $n$, $u_n<u_{n+1}$ et $u_n\leqslant1.$ La suite $(u_n)$ est croissante et majorée par $1$. Or toute suite croissante majorée converge : la suite $(u_n)$ est **convergente**.
3. On note $\ell$ la limite de la suite $(u_n)$. Comme $0\leqslant u_n\leqslant1$ pour tout $n$, on a $0\leqslant\ell\leqslant1$.

   La fonction $f$ est dérivable sur $[0\,;\,1]$, donc continue sur cet intervalle. Comme $u_{n+1}=f(u_n)$ et que $(u_n)$ converge vers $\ell$, on obtient $f(\ell)=\ell$.

   D'après la question 1.a, $\ell=0$ ou $\ell=\ln(2)$. Or la suite $(u_n)$ est croissante, donc $u_n\geqslant u_0=0{,}1$ pour tout $n$, d'où $\ell\geqslant0{,}1$. La limite ne peut pas être $0$, donc :

   $$\lim\limits_{n\to+\infty}u_n=\ln(2).$$
4.
   1. La suite $(u_n)$ est croissante et converge vers $\ln(2)$. Tous ses termes sont donc inférieurs ou égaux à sa limite : pour tout entier naturel $n$, $u_n\leqslant\ln(2)$, c'est-à-dire $\ln(2)-u_n\geqslant0$.
   2. D'après la question précédente, chaque terme $u_n$ est une valeur approchée de $\ln(2)$ par défaut. On calcule les termes de la suite tant que l'écart $\ln(2)-u_n$ est supérieur ou égal à $10^{-4}$ :

      ```python
      def seuil():
          n = 0
          u = 0.1
          while ln(2) - u >= 0.0001:
              n = n + 1
              u = 2*u*exp(-u)
          return (u, n)
      ```

      *Remarque :* dans le module `math` de Python, le logarithme népérien s'écrit `log`. Pour exécuter ce script, on peut écrire au début `from math import exp, log as ln`.
   3. La valeur de `n` renvoyée par la fonction est $11$.

      *Vérification :* à la calculatrice,

      – pour $n=10$ : $\ln(2)-u_{10}\approx0{,}000\,15$, plus grand que $10^{-4}$ ;

      – pour $n=11$ : $\ln(2)-u_{11}\approx0{,}000\,05$, plus petit que $10^{-4}$.
