1. Pour $n=0$, $\mathrm{e}^{-nx}=1$. Une primitive de $\sin$ est $-\cos$, donc :

   $$\begin{array}{rcl}I_0&=&\displaystyle\int_0^{\pi}\sin(x)\,\mathrm{d}x\\
   &=&-\cos(\pi)+\cos(0)\\
   &=&1+1=2.\end{array}$$
2.
   1. Soit $n$ un entier naturel. Pour tout $x$ de $[0\,;\,\pi]$, $\mathrm{e}^{-nx}>0$ et $\sin(x)\geqslant0$, donc $\mathrm{e}^{-nx}\sin(x)\geqslant0$. Comme $0\leqslant\pi$, la positivité de l'intégrale donne $I_n\geqslant0$.
   2. Soit $n$ un entier naturel. Par linéarité de l'intégrale, $I_{n+1}-I_n$ est l'intégrale de $0$ à $\pi$ de la fonction :

      $$x\mapsto\left(\mathrm{e}^{-(n+1)x}-\mathrm{e}^{-nx}\right)\sin(x)$$

      Or $\mathrm{e}^{-(n+1)x}=\mathrm{e}^{-nx}\times\mathrm{e}^{-x}$, donc cette fonction s'écrit aussi :

      $$x\mapsto\mathrm{e}^{-nx}\left(\mathrm{e}^{-x}-1\right)\sin(x)$$

      Pour tout $x$ de $[0\,;\,\pi]$, on a $-x\leqslant0$. La fonction exponentielle est croissante, donc $\mathrm{e}^{-x}\leqslant1$ et $\mathrm{e}^{-x}-1\leqslant0$. De plus, $\mathrm{e}^{-nx}>0$ et $\sin(x)\geqslant0$. La fonction est donc négative sur $[0\,;\,\pi]$, et son intégrale aussi :

      $$I_{n+1}-I_n\leqslant0.$$
   3. D'après la question **b)**, la suite $(I_n)$ est décroissante. D'après la question **a)**, elle est minorée par $0$. Toute suite décroissante et minorée converge, donc $(I_n)$ converge.
3.
   1. Soit $n$ un entier naturel. Pour tout $x$ de $[0\,;\,\pi]$, $\sin(x)\leqslant1$. On multiplie par $\mathrm{e}^{-nx}$, qui est strictement positif :

      $$\mathrm{e}^{-nx}\sin(x)\leqslant\mathrm{e}^{-nx}$$

      On intègre cette inégalité entre $0$ et $\pi$, avec $0\leqslant\pi$ :

      $$I_n\leqslant\displaystyle\int_0^{\pi}\mathrm{e}^{-nx}\,\mathrm{d}x.$$
   2. Soit $n\geqslant1$. Une primitive de $x\mapsto\mathrm{e}^{-nx}$ est $x\mapsto-\dfrac{1}{n}\mathrm{e}^{-nx}$. Donc :

      $$\displaystyle\int_0^{\pi}\mathrm{e}^{-nx}\,\mathrm{d}x=-\dfrac{1}{n}\mathrm{e}^{-n\pi}+\dfrac{1}{n}\mathrm{e}^{0}$$

      Comme $\mathrm{e}^{0}=1$ :

      $$\displaystyle\int_0^{\pi}\mathrm{e}^{-nx}\,\mathrm{d}x=\dfrac{1-\mathrm{e}^{-n\pi}}{n}.$$
   3. D'après les questions **2. a)**, **3. a)** et **3. b)**, pour tout entier $n\geqslant1$ :

      $$0\leqslant I_n\leqslant\dfrac{1-\mathrm{e}^{-n\pi}}{n}$$

      Or $\mathrm{e}^{-n\pi}>0$, donc $1-\mathrm{e}^{-n\pi}\leqslant1$ et :

      $$0\leqslant I_n\leqslant\dfrac{1}{n}$$

      Comme $\lim\limits_{n\to+\infty}\dfrac{1}{n}=0$, le théorème des gendarmes donne :

      $$\lim\limits_{n\to+\infty}I_n=0.$$
4.
   1. Soit $n\geqslant1$. Dans les deux cas, les fonctions $u$ et $v$ choisies sont dérivables, de dérivées continues, sur $[0\,;\,\pi]$.

      **Première façon.** On pose $u(x)=\mathrm{e}^{-nx}$ et $v'(x)=\sin(x)$. Alors $u'(x)=-n\,\mathrm{e}^{-nx}$, et on peut prendre $v(x)=-\cos(x)$. Le produit $u'(x)v(x)$ est égal à $n\,\mathrm{e}^{-nx}\cos(x)$, donc :

      $$I_n=\,\Big[{-}\mathrm{e}^{-nx}\cos(x)\Big]_0^{\pi}\;-\;n\,J_n$$

      Comme $\cos(\pi)=-1$ et $\cos(0)=1$, le crochet vaut $\mathrm{e}^{-n\pi}-(-1)=1+\mathrm{e}^{-n\pi}$. Donc :

      $$I_n=1+\mathrm{e}^{-n\pi}-n\,J_n.$$

      **Seconde façon.** On pose $u(x)=\sin(x)$ et $v'(x)=\mathrm{e}^{-nx}$. Alors $u'(x)=\cos(x)$, et on peut prendre $v(x)=-\dfrac{1}{n}\mathrm{e}^{-nx}$. Le produit $u'(x)v(x)$ est égal à $-\dfrac{1}{n}\mathrm{e}^{-nx}\cos(x)$, donc :

      $$I_n=\,\left[-\dfrac{1}{n}\mathrm{e}^{-nx}\sin(x)\right]_0^{\pi}\;+\;\dfrac{1}{n}\,J_n$$

      Comme $\sin(\pi)=0$ et $\sin(0)=0$, le crochet est nul. Donc :

      $$I_n=\dfrac{1}{n}\,J_n.$$
   2. La seconde relation donne $J_n=n\,I_n$. On remplace $J_n$ dans la première :

      $$\begin{array}{rcl}I_n&=&1+\mathrm{e}^{-n\pi}-n\times n\,I_n\\
      I_n+n^2I_n&=&1+\mathrm{e}^{-n\pi}\\
      \left(n^2+1\right)I_n&=&1+\mathrm{e}^{-n\pi}\end{array}$$

      Comme $n^2+1$ n'est pas nul, on peut diviser :

      $$I_n=\dfrac{1+\mathrm{e}^{-n\pi}}{n^2+1}.$$
5. La boucle doit continuer tant que le terme $I_n$ est encore supérieur à $0{,}1$. La cinquième ligne est donc `while I>0.1:`

   ```python
   from math import *
   def seuil():
       n=0
       I=2
       while I>0.1:
           n=n+1
           I=(1+exp(-n*pi))/(n*n+1)
       return n
   ```

   *Remarque :* la suite est décroissante, donc tous les termes suivants restent inférieurs à $0{,}1$. À la calculatrice, $I_3\approx0{,}100\,01$ et $I_4\approx0{,}059$ : la fonction renvoie $4$.
