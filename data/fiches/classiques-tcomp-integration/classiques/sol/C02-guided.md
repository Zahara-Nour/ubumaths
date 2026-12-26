On connaît l'aire d'un quart de disque : elle contient $\pi$. Toute méthode qui encadre cette aire donne donc un encadrement de $\pi$.

1.
   a. Le point est à la distance $1$ de $O$, donc $x^2+y^2=1$ et $y^2=1-x^2$. Comme $y\geqslant0$, on obtient **$y=\sqrt{1-x^2}=f(x)$**.

      La courbe de $f$ est donc un quart de cercle de rayon $1$. La fonction $f$ est continue et positive : $I$ est l'aire sous cette courbe, c'est-à-dire le quart de l'aire du disque, qui est $\pi\times1^2$. **Donc $I=\dfrac{\pi}{4}$.**

   b. Quand $x$ augmente de $0$ à $1$, $x^2$ augmente, donc $1-x^2$ diminue, en restant positif. La fonction racine carrée est croissante : elle conserve l'ordre, donc $\sqrt{1-x^2}$ diminue aussi. **La fonction $f$ est décroissante sur $[0\,;1]$.**

2.
   a. La largeur est $\dfrac{1}{5}=0.2$. Comme $f$ est décroissante, les rectangles sous la courbe ont pour hauteur la valeur de $f$ au bord droit, et les autres, la valeur au bord gauche :

      $$\begin{align*} s_5 &= 0.2\left(f(0.2)+f(0.4)+\ldots+f(1)\right) \\ S_5 &= 0.2\left(f(0)+f(0.2)+\ldots+f(0.8)\right) \end{align*}$$

   b. On a $s_5\leqslant I\leqslant S_5$, donc $4s_5\leqslant\pi\leqslant4S_5$. La calculatrice donne $4s_5\approx2.637$ et $4S_5\approx3.437$. **Donc $2.63<\pi<3.44$.** C'est décevant : on n'est même pas sûr du premier chiffre.

3.
   a. Les deux sommes ont les mêmes termes, sauf $f(0)=1$, qui n'est que dans $S_n$, et $f(1)=0$, qui n'est que dans $s_n$. La largeur est $\dfrac{1}{n}$. Donc :

      $$S_n-s_n=\dfrac{1}{n}\left(f(0)-f(1)\right)=\dfrac{1}{n}$$

      **L'écart entre $4s_n$ et $4S_n$ est donc $\dfrac{4}{n}$.**

   b. On résout $\dfrac{4}{n}=0.01$ : **$n=400$**. On résout $\dfrac{4}{n}=10^{-6}$ : **$n=4\,000\,000$**. Il faut quatre millions de rectangles : la méthode est très lente.

   c. Le rectangle sous la courbe a pour hauteur la valeur de $f$ au bord droit, d'abscisse $\dfrac{i+1}{n}$. La ligne à compléter est :

      ```python
      bas = bas + f((i + 1) / n) / n
      ```

      On obtient, en arrondissant à $10^{-4}$ :

      | $n$ | $4s_n$ | $4S_n$ |
      | --- | --- | --- |
      | $10$ | $2.9045$ | $3.3045$ |
      | $100$ | $3.1204$ | $3.1604$ |
      | $1\,000$ | $3.1396$ | $3.1436$ |

4.
   a. Soit $[a\,;b]$ un des intervalles, de largeur $b-a$. Le trapèze a pour aire la largeur multipliée par la moyenne des deux hauteurs :

      $$(b-a)\times\dfrac{f(a)+f(b)}{2}=\dfrac{(b-a)f(a)+(b-a)f(b)}{2}$$

      **C'est la moyenne des aires des deux rectangles.** Le triangle suit la même formule, avec $f(b)=0$. En additionnant sur les $n$ intervalles, on obtient **$T_n=\dfrac{s_n+S_n}{2}$**.

   b. Une corde relie deux points du cercle : elle reste à l'intérieur du disque, donc sous l'arc. L'aire des trapèzes est inférieure à celle du quart de disque : $T_n\leqslant\dfrac{\pi}{4}$. **Donc $4T_n\leqslant\pi$.**

      Le nombre $4T_n$ est la moyenne de $4s_n$ et $4S_n$ :

      | $n$ | $4T_n$ |
      | --- | --- |
      | $10$ | $3.1045$ |
      | $100$ | $3.1404$ |
      | $1\,000$ | $3.14156$ |

      **Pour le même nombre d'intervalles, les trapèzes sont bien plus précis** : avec $n=1\,000$, l'erreur est inférieure à $0.0001$.

   c. **C'est dans le dernier intervalle, entre $0.8$ et $1$.** Près de l'abscisse $1$, le cercle tombe à la verticale : l'arc s'écarte beaucoup de sa corde. C'est là que se fait l'essentiel de l'erreur.

5.
   a. Le point $P$ a pour ordonnée $f\left(\dfrac{1}{2}\right)=\sqrt{1-\dfrac{1}{4}}=\dfrac{\sqrt{3}}{2}$. Le triangle $OHP$ est rectangle en $H$. **Son aire est** :

      $$\dfrac{1}{2}\times\dfrac{1}{2}\times\dfrac{\sqrt{3}}{2}=\dfrac{\sqrt{3}}{8}$$

      Dans ce triangle, l'angle de sommet $O$ a pour cosinus $\dfrac{OH}{OP}=\dfrac{1}{2}$, car $OP=1$. **L'angle demandé mesure donc $60°$.** Les deux axes font un angle de $90°$. **Le secteur orange a donc pour angle $90°-60°=30°$.**

   b. La surface sous la courbe entre $0$ et $\dfrac{1}{2}$ est formée du triangle et du secteur. Le secteur représente $\dfrac{30}{360}=\dfrac{1}{12}$ du disque : son aire est $\dfrac{\pi}{12}$. **Donc $J=\dfrac{\pi}{12}+\dfrac{\sqrt{3}}{8}$.** On isole $\pi$ :

      $$\dfrac{\pi}{12}=J-\dfrac{\sqrt{3}}{8}$$

      On multiplie par $12$ : **$\pi=12J-\dfrac{3\sqrt{3}}{2}$**.

   c. La largeur des rectangles est $\dfrac{1}{2n}$. Comme à la question 3), l'écart entre les deux sommes qui encadrent $J$ est :

      $$\dfrac{1}{2n}\left(f(0)-f\left(\dfrac{1}{2}\right)\right)=\dfrac{1}{2n}\left(1-\dfrac{\sqrt{3}}{2}\right)$$

      Pour $\pi$, on multiplie par $12$ (soustraire $\dfrac{3\sqrt{3}}{2}$ aux deux bornes ne change pas l'écart) :

      $$\dfrac{6}{n}\left(1-\dfrac{\sqrt{3}}{2}\right)=\dfrac{6-3\sqrt{3}}{n}\approx\dfrac{0.804}{n}$$

      **L'écart est bien $\dfrac{6-3\sqrt{3}}{n}$.** À la question 3), il était de $\dfrac{4}{n}$. **Avec le même nombre de rectangles, l'encadrement est environ cinq fois plus précis.**

6.
   a. Sous la tangente, on a un trapèze de largeur $\dfrac{1}{2n}$. Son aire est la largeur multipliée par la moyenne des deux hauteurs. Or la tangente est une droite : la moyenne de ses hauteurs aux deux bords est sa hauteur au milieu. Au milieu, la tangente touche la courbe : cette hauteur est $f(m)$. **L'aire est donc $\dfrac{1}{2n}\times f(m)$**, l'aire d'un simple rectangle.

   b. Les cordes sont sous l'arc et les tangentes au-dessus, donc $U_n\leqslant J\leqslant M_n$. On multiplie par $12$, puis on soustrait $\dfrac{3\sqrt{3}}{2}$. D'après la question 5), **$12\,U_n-\dfrac{3\sqrt{3}}{2}\leqslant\pi\leqslant12M_n-\dfrac{3\sqrt{3}}{2}$**.

   c. Les deux lignes à compléter sont :

      ```python
      U = U + d * (f(a) + f(b)) / 2
      M = M + d * f(m)
      ```

      Pour $n=100$, on obtient :

      $$3.141578<\pi<3.141600$$

      Tous les nombres compris entre ces deux bornes ont le même arrondi à $10^{-4}$. **Donc $\pi\approx3.1416$, arrondi à $10^{-4}$.**

      L'écart entre les deux bornes est environ $2.165\times10^{-5}$. À la question 3), il faudrait $\dfrac{4}{n}=2.165\times10^{-5}$, c'est-à-dire **environ $185\,000$ rectangles**. Ici, $100$ intervalles suffisent : une bonne idée remplace beaucoup de calculs.
