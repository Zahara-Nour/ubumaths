On connaît l'aire d'un quart de disque : elle contient $\pi$. Toute méthode qui encadre cette aire donne donc un encadrement de $\pi$.

1.
   a. Un point de coordonnées $(x\,;y)$, avec $x\geqslant0$ et $y\geqslant0$, est sur le cercle de centre $O$ et de rayon $1$ quand $x^2+y^2=1$, c'est-à-dire $y=\sqrt{1-x^2}=f(x)$. La courbe de $f$ est donc un quart de cercle. La fonction $f$ est continue et positive : l'intégrale est l'aire du quart de disque de rayon $1$. **Donc $\displaystyle\int_0^1 f(x)\,\mathrm{d}x=\dfrac{\pi}{4}$.**

      Quand $x$ augmente de $0$ à $1$, $x^2$ augmente, donc $1-x^2$ diminue, en restant positif. La fonction racine carrée est croissante : elle conserve l'ordre. **La fonction $f$ est donc décroissante sur $[0\,;1]$.**

   b. Comme $f$ est décroissante, on a :

      $$\begin{align*} s_n &= \dfrac{1}{n}\left(f\left(\dfrac{1}{n}\right)+f\left(\dfrac{2}{n}\right)+\ldots+f(1)\right) \\ S_n &= \dfrac{1}{n}\left(f(0)+f\left(\dfrac{1}{n}\right)+\ldots+f\left(\dfrac{n-1}{n}\right)\right) \end{align*}$$

      et $s_n\leqslant\dfrac{\pi}{4}\leqslant S_n$. **Donc $4s_n\leqslant\pi\leqslant4S_n$.** Les deux sommes ont les mêmes termes, sauf $f(0)$ et $f(1)$. L'écart est :

      $$4\times\dfrac{1}{n}\left(f(0)-f(1)\right)=\dfrac{4}{n}$$

      **Pour un écart de $10^{-6}$, il faut $n=4\,000\,000$** : la méthode est très lente.

   c. Voici un programme possible :

      ```python
      from math import sqrt

      def f(x):
          return sqrt(1 - x**2)

      def bornes(n):
          bas = 0
          haut = 0
          for i in range(n):
              haut = haut + f(i / n) / n
              bas = bas + f((i + 1) / n) / n
          return 4 * bas, 4 * haut
      ```

      On obtient, en arrondissant à $10^{-4}$ :

      | $n$ | $4s_n$ | $4S_n$ |
      | --- | --- | --- |
      | $10$ | $2.9045$ | $3.3045$ |
      | $100$ | $3.1204$ | $3.1604$ |
      | $1\,000$ | $3.1396$ | $3.1436$ |

2. Sur un intervalle $[a\,;b]$, le trapèze a pour aire la largeur multipliée par la moyenne des deux hauteurs :

   $$(b-a)\times\dfrac{f(a)+f(b)}{2}$$

   C'est la moyenne des aires des deux rectangles. En additionnant, on obtient **$T_n=\dfrac{s_n+S_n}{2}$**.

   Une corde relie deux points du cercle : elle reste à l'intérieur du disque, donc sous l'arc. Ainsi $T_n\leqslant\dfrac{\pi}{4}$. **Le nombre $4T_n$ est donc plus petit que $\pi$.** Pour $n=1\,000$, la moyenne des deux bornes donne **$4T_{1000}\approx3.14156$** : l'erreur est inférieure à $0.0001$.

   **Les cordes s'éloignent le plus de l'arc près du bord droit**, à l'abscisse $1$, là où le cercle tombe à la verticale. C'est là que se fait l'essentiel de l'erreur.

3. Le point $P$ a pour ordonnée $\sqrt{1-\dfrac{1}{4}}=\dfrac{\sqrt{3}}{2}$. La surface sous la courbe entre $0$ et $\dfrac{1}{2}$ est formée de deux morceaux.

   Le triangle $OHP$ est rectangle en $H$. Son aire est $\dfrac{1}{2}\times\dfrac{1}{2}\times\dfrac{\sqrt{3}}{2}=\dfrac{\sqrt{3}}{8}$.

   Le secteur orange est compris entre $[OP]$ et l'axe des ordonnées. Dans le triangle $OHP$, l'angle de sommet $O$ a pour cosinus $\dfrac{OH}{OP}=\dfrac{1}{2}$ : il mesure $60°$. Le secteur a pour angle $90°-60°=30°$ : c'est $\dfrac{1}{12}$ du disque, d'aire $\dfrac{\pi}{12}$.

   Donc $J=\dfrac{\pi}{12}+\dfrac{\sqrt{3}}{8}$. On multiplie par $12$, puis on isole $\pi$ : **$\pi=12J-\dfrac{3\sqrt{3}}{2}$**.

   Avec $n$ rectangles de largeur $\dfrac{1}{2n}$, l'écart entre les deux sommes qui encadrent $J$ est $\dfrac{1}{2n}\left(f(0)-f\left(\dfrac{1}{2}\right)\right)$. Pour $\pi$, on multiplie par $12$ :

   $$\dfrac{6}{n}\left(1-\dfrac{\sqrt{3}}{2}\right)=\dfrac{6-3\sqrt{3}}{n}\approx\dfrac{0.804}{n}$$

   **L'écart est $\dfrac{6-3\sqrt{3}}{n}$ au lieu de $\dfrac{4}{n}$ : l'encadrement est environ cinq fois plus précis.**

4.
   a. Sous la tangente, on a un trapèze de largeur $\dfrac{1}{2n}$. La tangente est une droite : la moyenne de ses hauteurs aux deux bords est sa hauteur au milieu, c'est-à-dire $f(m)$. **L'aire sous la tangente est donc $\dfrac{1}{2n}\times f(m)$.**

      Les cordes sont sous l'arc et les tangentes au-dessus : $U_n\leqslant J\leqslant M_n$. D'après la question 3) :

      $$12\,U_n-\dfrac{3\sqrt{3}}{2}\leqslant\pi\leqslant12M_n-\dfrac{3\sqrt{3}}{2}$$

   b. Voici un programme possible, à la suite du premier :

      ```python
      def newton(n):
          d = 1 / (2 * n)
          U = 0
          M = 0
          for i in range(n):
              a = i * d
              b = a + d
              m = (a + b) / 2
              U = U + d * (f(a) + f(b)) / 2
              M = M + d * f(m)
          c = 3 * sqrt(3) / 2
          return 12 * U - c, 12 * M - c
      ```

      Pour $n=100$, on obtient :

      $$3.141578<\pi<3.141600$$

      Tous les nombres compris entre ces deux bornes ont le même arrondi à $10^{-4}$. **Donc $\pi\approx3.1416$, arrondi à $10^{-4}$.**

      L'écart entre les deux bornes est environ $2.165\times10^{-5}$. À la question 1), il faudrait $\dfrac{4}{n}=2.165\times10^{-5}$, c'est-à-dire **environ $185\,000$ rectangles**. Ici, $100$ intervalles suffisent.
