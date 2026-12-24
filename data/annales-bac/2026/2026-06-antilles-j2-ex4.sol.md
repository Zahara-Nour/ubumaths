**Partie A**

1. La fonction $F_2$ est une primitive de $f_2$, donc $F_2'=f_2$ : les variations de $F_2$ se lisent sur le signe de $f_2$.

   Sur le graphique, $\mathcal{C}_2$ coupe l'axe des abscisses vers $0{,}3$ et vers $2{,}5$. Elle est au-dessus de l'axe entre ces deux abscisses, et en dessous ailleurs.

   Avec la précision permise par le graphique, $F_2$ est donc décroissante sur $]0\,;\,0{,}3]$, croissante sur $[0{,}3\,;\,2{,}5]$, puis décroissante sur $[2{,}5\,;\,3]$.
2. **Courbe de la dérivée première.** Sur le graphique, $f_2$ est croissante jusqu'à une abscisse proche de $0{,}75$, puis décroissante. Donc $f_2'$ est positive, puis négative à partir de cette abscisse. Seule la **courbe 1** convient : les deux autres sont d'abord sous l'axe des abscisses, puis au-dessus.

   **Courbe de la dérivée seconde.** Le point $A$, d'abscisse proche de $1{,}6$, est un point d'inflexion de $\mathcal{C}_2$ : la dérivée seconde s'annule et change de signe en cette abscisse. La courbe 2 coupe l'axe des abscisses vers $1{,}6$, alors que la courbe 3 le coupe vers $2{,}5$. C'est donc la **courbe 2** qui représente $f_2''$.

   *Vérification :* la courbe 1 descend jusqu'à l'abscisse $1{,}6$ environ, puis remonte. Sa dérivée $f_2''$ est donc négative, puis positive, comme sur la courbe 2.

**Partie B**

1.
   1. On dérive le quotient $\dfrac{1+\ln x}{x}$. Pour tout réel $x>0$, sa dérivée est :

      $$\dfrac{\frac{1}{x}\times x-(1+\ln x)\times1}{x^2}=\dfrac{-\ln x}{x^2}$$

      La dérivée de $x\mapsto1-x$ est $-1$. Donc :

      $$f_1'(x)=-1-\dfrac{\ln x}{x^2}.$$
   2. Par croissances comparées, $\lim\limits_{x\to+\infty}\dfrac{\ln x}{x^2}=0$. Donc :

      $$\lim\limits_{x\to+\infty}f_1'(x)=-1.$$
2.
   1. La dérivée de $f_1'$ est $f_1''$. Pour $x>0$, $x^3$ est strictement positif, donc $f_1''(x)$ a le signe de $2\ln x-1$. Comme la fonction exponentielle est croissante :

      $$\begin{array}{rcl}2\ln x-1>0&\iff&\ln x>\tfrac{1}{2}\\
      &\iff&x>\mathrm{e}^{1/2}\end{array}$$

      Donc $f_1''$ est négative sur $]0\,;\,\mathrm{e}^{1/2}[$, nulle en $\mathrm{e}^{1/2}$ et positive sur $]\mathrm{e}^{1/2}\,;\,+\infty[$. La fonction $f_1'$ est bien décroissante, puis croissante. Elle a un minimum en $\mathrm{e}^{1/2}$.

      On calcule ce minimum, avec $\ln\left(\mathrm{e}^{1/2}\right)=\dfrac{1}{2}$ et $\left(\mathrm{e}^{1/2}\right)^2=\mathrm{e}$ :

      $$f_1'\left(\mathrm{e}^{1/2}\right)=-1-\dfrac{\tfrac{1}{2}}{\mathrm{e}}=-1-\dfrac{1}{2\mathrm{e}}.$$
   2. Quand $x$ tend vers $0$ par valeurs positives, $\ln x$ tend vers $-\infty$ et $\dfrac{1}{x^2}$ tend vers $+\infty$. Par produit, $\dfrac{\ln x}{x^2}$ tend vers $-\infty$. Donc :

      $$\lim\limits_{x\to0}f_1'(x)=+\infty.$$
   3. On étudie l'équation $f_1'(x)=0$ sur deux intervalles.

      **Sur** $]0\,;\,\mathrm{e}^{1/2}]$. La fonction $f_1'$ est continue et strictement décroissante. Sa limite en $0$ est $+\infty$ et $f_1'\left(\mathrm{e}^{1/2}\right)=-1-\dfrac{1}{2\mathrm{e}}$ est négatif. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $f_1'(x)=0$ a une unique solution $\alpha$ dans cet intervalle.

      **Sur** $]\mathrm{e}^{1/2}\,;\,+\infty[$. La fonction $f_1'$ est croissante et tend vers $-1$ en $+\infty$, donc $f_1'(x)\leqslant-1$. L'équation n'a pas de solution dans cet intervalle.

      L'équation $f_1'(x)=0$ a donc une unique solution $\alpha$ sur $]0\,;\,+\infty[$.

      **Maximum de** $f_1$. D'après ce qui précède, $f_1'$ est positive sur $]0\,;\,\alpha[$ et négative sur $]\alpha\,;\,+\infty[$. La fonction $f_1$ est donc croissante sur $]0\,;\,\alpha]$, puis décroissante sur $[\alpha\,;\,+\infty[$ : elle admet un maximum, atteint en $\alpha$.
   4. On part de $u=0{,}5$. Comme $f_1'(0{,}5)\approx1{,}77$ est positif, $0{,}5$ est plus petit que $\alpha$. On avance de $0{,}01$ en $0{,}01$ tant que $f_1'(u)$ est positif :

      ```python
      def d(x):
          return -1-ln(x)/x**2

      def alpha():
          u = 0.5
          while d(u) > 0:
              u = u + 0.01
          return u
      ```

      À la sortie de la boucle, $f_1'(u)\leqslant0$ alors que la valeur précédente donnait un résultat positif. Donc $\alpha$ est compris entre $u-0{,}01$ et $u$ : la valeur renvoyée est une valeur approchée de $\alpha$ à $10^{-2}$ près. Le programme renvoie environ $0{,}66.$

      *Remarque :* dans le module `math` de Python, le logarithme népérien s'écrit `log`. Pour exécuter ce programme, on peut écrire au début `from math import log as ln`.

**Partie C**

1. La fonction $H$ est de la forme $\dfrac{1}{2}u^2$, avec $u(x)=1+\ln x$ et $u'(x)=\dfrac{1}{x}$. Sa dérivée est $\dfrac{1}{2}\times2u'u=u'u$. Pour tout réel $x>0$ :

   $$H'(x)=\dfrac{1}{x}\times(1+\ln x)=h(x)$$

   La fonction $H$ est donc une primitive de $h$ sur $]0\,;\,+\infty[$.
2. La valeur moyenne de $f_k$ sur $[1\,;\,\mathrm{e}]$ est :

   $$\dfrac{1}{\mathrm{e}-1}\int_1^{\mathrm{e}}f_k(x)\,\mathrm{d}x$$

   Elle est nulle si et seulement si l'intégrale est nulle. Comme $f_k(x)=1-x+k\,h(x)$, une primitive de $f_k$ est la fonction $G$ définie par :

   $$G(x)=x-\dfrac{x^2}{2}+k\,H(x)$$

   Or $H(\mathrm{e})=\dfrac{1}{2}(1+1)^2=2$ et $H(1)=\dfrac{1}{2}(1+0)^2=\dfrac{1}{2}$. Donc :

   $$G(\mathrm{e})=\mathrm{e}-\dfrac{\mathrm{e}^2}{2}+2k$$

   et $G(1)=1-\dfrac{1}{2}+\dfrac{k}{2}=\dfrac{1}{2}+\dfrac{k}{2}$. L'intégrale vaut :

   $$G(\mathrm{e})-G(1)=\mathrm{e}-\dfrac{\mathrm{e}^2}{2}-\dfrac{1}{2}+\dfrac{3k}{2}$$

   On réduit au même dénominateur. Comme $\mathrm{e}^2-2\mathrm{e}+1=(\mathrm{e}-1)^2$, on obtient :

   $$G(\mathrm{e})-G(1)=\dfrac{3k-(\mathrm{e}-1)^2}{2}$$

   L'intégrale est nulle si et seulement si $3k=(\mathrm{e}-1)^2$, c'est-à-dire :

   $$k=\dfrac{(\mathrm{e}-1)^2}{3}$$

   Ce nombre, environ $0{,}98$, est strictement positif. **Il existe donc une valeur de** $k$ **qui convient, et une seule :** $k=\dfrac{(\mathrm{e}-1)^2}{3}$.
