**Partie A**

1. On dérive un produit. La dérivée de $x\mapsto\mathrm{e}^{1-x}$ est $x\mapsto-\mathrm{e}^{1-x}$. Pour tout réel $x$ de $[0\,;\,1]$ :

   $$\begin{array}{rcl}f_1'(x)&=&1\times\mathrm{e}^{1-x}+x\times\left(-\mathrm{e}^{1-x}\right)\\
   &=&(1-x)\,\mathrm{e}^{1-x}\end{array}$$

   Si $x\in[0\,;\,1[$, alors $1-x>0$. De plus, $\mathrm{e}^{1-x}>0$. Donc $f_1'(x)>0$.
2. La dérivée est strictement positive sur $[0\,;\,1[$ et s'annule en $1$. La fonction $f_1$ est donc strictement croissante sur $[0\,;\,1]$. De plus, $f_1(0)=0$ et $f_1(1)=1\times\mathrm{e}^0=1$.

   ```variation
   variable: x
   domain: 0, 1

   sign: f_1'(x)
     0,1: +
     1: z

   variation: f_1(x)
     0: 0, bottom
     1: 1, top
   ```
3. La fonction $f_1$ est dérivable, donc continue, sur $[0\,;\,1]$. Elle est strictement croissante sur cet intervalle. Enfin, $0{,}1$ est compris entre $f_1(0)=0$ et $f_1(1)=1$.

   D'après le corollaire du théorème des valeurs intermédiaires (cas d'une fonction continue strictement monotone), l'équation $f_1(x)=0{,}1$ admet une unique solution dans $[0\,;\,1]$.

**Partie B**

1.
   1. Soit $x\in[0\,;\,1]$ et $n$ un entier naturel non nul. On a $0\leqslant x\leqslant1$ et $x^n\geqslant0$. En multipliant l'encadrement par $x^n$, on obtient $0\leqslant x\times x^n\leqslant x^n$, c'est-à-dire :

      $$0\leqslant x^{n+1}\leqslant x^n.$$
   2. Soit $n$ un entier naturel non nul. Pour tout $x\in[0\,;\,1]$, $\mathrm{e}^{1-x}>0$. On multiplie l'encadrement précédent par $\mathrm{e}^{1-x}$ :

      $$0\leqslant x^{n+1}\,\mathrm{e}^{1-x}\leqslant x^n\,\mathrm{e}^{1-x}$$

      Ces fonctions sont continues sur $[0\,;\,1]$. L'intégrale conserve l'ordre, donc on peut intégrer entre $0$ et $1$ :

      $$0\leqslant\displaystyle\int_0^1x^{n+1}\,\mathrm{e}^{1-x}\,\mathrm{d}x\leqslant\displaystyle\int_0^1x^n\,\mathrm{e}^{1-x}\,\mathrm{d}x$$

      c'est-à-dire $0\leqslant u_{n+1}\leqslant u_n$.
   3. D'après la question précédente, $u_{n+1}\leqslant u_n$ pour tout $n\geqslant1$ : la suite $(u_n)$ est décroissante. De plus, tous ses termes sont positifs : elle est minorée par $0$. Une suite décroissante et minorée converge, donc $(u_n)$ est convergente.
2.
   1. Soit $n$ un entier naturel non nul. Par définition :

      $$u_{n+1}=\displaystyle\int_0^1x^{n+1}\,\mathrm{e}^{1-x}\,\mathrm{d}x$$

      On pose $a(x)=x^{n+1}$ et $b'(x)=\mathrm{e}^{1-x}$. Alors $a'(x)=(n+1)x^n$ et on peut prendre $b(x)=-\mathrm{e}^{1-x}$. Les fonctions $a$ et $b$ sont dérivables et leurs dérivées sont continues sur $[0\,;\,1]$. Par intégration par parties, $u_{n+1}$ est la différence de deux termes.

      **Premier terme :**

      $$\begin{array}{rcl}\left[a(x)b(x)\right]_0^1&=&\left[-x^{n+1}\,\mathrm{e}^{1-x}\right]_0^1\\
      &=&-1\times\mathrm{e}^0-0\\
      &=&-1\end{array}$$

      **Second terme :**

      $$\displaystyle\int_0^1a'(x)b(x)\,\mathrm{d}x=-(n+1)\displaystyle\int_0^1x^n\,\mathrm{e}^{1-x}\,\mathrm{d}x$$

      c'est-à-dire $-(n+1)u_n$. Donc :

      $$\begin{array}{rcl}u_{n+1}&=&-1-\left(-(n+1)u_n\right)\\
      &=&(n+1)u_n-1.\end{array}$$
   2. L'intégrale demandée est $u_8$. On part de $u_1=\mathrm{e}-2$ et on applique $7$ fois la relation $u_{n+1}=(n+1)u_n-1$, pour $n$ allant de $1$ à $7$. En Python, `range(1, 8)` donne bien les entiers de $1$ à $7$.

      ```python
      from math import exp

      def suite():
          u = exp(1) - 2
          for n in range(1, 8):
              u = (n + 1)*u - 1
          return u
      ```
3.
   1. Soit $n$ un entier naturel non nul. Pour tout $x\in[0\,;\,1]$, on a $1-x\leqslant1$. La fonction exponentielle est croissante, donc $\mathrm{e}^{1-x}\leqslant\mathrm{e}$. On multiplie par $x^n\geqslant0$ :

      $$x^n\,\mathrm{e}^{1-x}\leqslant\mathrm{e}\,x^n$$

      On intègre cette inégalité entre $0$ et $1$ :

      $$\begin{array}{rcl}u_n&\leqslant&\displaystyle\int_0^1\mathrm{e}\,x^n\,\mathrm{d}x\\
      &\leqslant&\mathrm{e}\left[\dfrac{x^{n+1}}{n+1}\right]_0^1\end{array}$$

      Le crochet vaut $\dfrac{1}{n+1}-0$, donc :

      $$u_n\leqslant\dfrac{\mathrm{e}}{n+1}.$$
   2. Pour tout entier naturel $n$ non nul, $u_n\geqslant0$ car on intègre une fonction positive. Donc :

      $$0\leqslant u_n\leqslant\dfrac{\mathrm{e}}{n+1}$$

      Or $\lim\limits_{n\to+\infty}\dfrac{\mathrm{e}}{n+1}=0$. D'après le théorème des gendarmes :

      $$\lim\limits_{n\to+\infty}u_n=0.$$
