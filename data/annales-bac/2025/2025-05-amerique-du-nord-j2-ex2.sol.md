**Partie A**

1.
   1. $u_1=\sqrt{u_0}=\sqrt{2}$ et $u_2=\sqrt{u_1}=\sqrt{\sqrt{2}}$.
   2. À la calculatrice : $u_1\approx1{,}414$, $u_2\approx1{,}189$, $u_3\approx1{,}091$, $u_4\approx1{,}044$, $u_5\approx1{,}022$.

      On conjecture que la suite $(u_n)$ est décroissante et qu'elle converge vers $1$.
2.
   1. On note $\mathcal{P}(n)$ la propriété : $1\leqslant u_{n+1}\leqslant u_n$.
      - **Initialisation.** $u_0=2$ et $u_1=\sqrt{2}\approx1{,}41$. On a bien $1\leqslant u_1\leqslant u_0$ : $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $1\leqslant u_{n+1}\leqslant u_n$. La fonction racine carrée est croissante sur $[0\,;\,+\infty[$, donc :

        $$\sqrt{1}\leqslant\sqrt{u_{n+1}}\leqslant\sqrt{u_n}$$

        c'est-à-dire $1\leqslant u_{n+2}\leqslant u_{n+1}$ : $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout entier naturel $n$, $1\leqslant u_{n+1}\leqslant u_n$.
   2. D'après la question précédente, la suite $(u_n)$ est décroissante et minorée par $1$. Or toute suite décroissante et minorée converge : $(u_n)$ est convergente.
   3. Soit $x\geqslant0$. Les nombres $\sqrt{x}$ et $x$ sont positifs, donc ils sont égaux si, et seulement si, leurs carrés sont égaux :

      $$\begin{array}{rcl}\sqrt{x}=x&\iff&x=x^2\\
      &\iff&x(1-x)=0\\
      &\iff&x=0\text{ ou }x=1\end{array}$$

      Les solutions sont $0$ et $1$.
   4. On note $\ell$ la limite de la suite $(u_n)$. Pour tout $n$, $u_n\geqslant1$, donc $\ell\geqslant1$.

      De plus, $u_{n+1}=\sqrt{u_n}$ et la fonction racine carrée est continue sur $[0\,;\,+\infty[$. La limite $\ell$ vérifie donc $\sqrt{\ell}=\ell$.

      D'après la question précédente, $\ell=0$ ou $\ell=1$. Comme $\ell\geqslant1$, on a $\ell=1$ :

      $$\lim\limits_{n\to+\infty}u_n=1.$$

**Partie B**

1.
   1. Pour tout entier naturel $n$, $u_n\geqslant1>0$, donc $v_n$ existe. De plus, comme $\ln\left(\sqrt{a}\right)=\dfrac{1}{2}\ln(a)$ pour tout réel $a>0$ :

      $$v_{n+1}=\ln\left(\sqrt{u_n}\right)=\dfrac{1}{2}\ln(u_n)=\dfrac{1}{2}v_n$$

      La suite $(v_n)$ est donc géométrique de raison $\dfrac{1}{2}$.
   2. Son premier terme est $v_0=\ln(u_0)=\ln(2)$. Donc, pour tout entier naturel $n$ :

      $$v_n=\ln(2)\times\left(\dfrac{1}{2}\right)^n=\dfrac{\ln(2)}{2^n}.$$
   3. Soit $n$ un entier naturel. On a $\ln(u_n)=v_n=\dfrac{\ln(2)}{2^n}$. En multipliant par $2^n$ :

      $$\ln(2)=2^n\ln(u_n).$$
2.
   1. À la calculatrice, $u_6\approx1{,}010\,89$ et $u_7\approx1{,}005\,43$.

      La suite est décroissante et $u_6>1{,}01$ : les termes $u_0,\,\ldots,\,u_6$ sont tous en dehors de l'intervalle. En revanche, $u_7$ appartient à $]0{,}99\,;\,1{,}01[$. Donc $k=7$ et $u_7\approx1{,}005\,43$.
   2. Comme $u_7$ appartient à $]0{,}99\,;\,1{,}01[$, on prend $u_7-1$ comme approximation de $\ln(u_7)$ :

      $$\ln(u_7)\approx0{,}005\,43.$$
   3. D'après la question **1. c)**, avec $n=7$ :

      $$\ln(2)=2^7\ln(u_7)\approx128\times0{,}005\,43$$

      On obtient $\ln(2)\approx0{,}695$.
3. La boucle remplace `a` par sa racine carrée tant que `a` est supérieur ou égal à 1,01, et `n` compte le nombre de racines carrées calculées. Comme à la question **1. c)**, le logarithme du nombre de départ est égal à $2^n$ fois le logarithme de la dernière valeur de `a`. Cette valeur est proche de $1$ : son logarithme est à peu près `a - 1`.

   ```python
   from math import *
   def Briggs(a):
       n = 0
       while a >= 1.01:
           a = sqrt(a)
           n = n + 1
       L = 2**n * (a - 1)
       return L
   ```
