Les deux suites enferment $\pi$, l'une par en dessous, l'autre par au-dessus, et leur écart est plus que divisé par ~2~ à chaque doublement du nombre de côtés.

1.
   a. Les côtés d'un triangle équilatéral ont la même longueur. Dans l'hexagone inscrit, deux d'entre eux sont des rayons du cercle : le côté de l'hexagone mesure donc ~1~. Le périmètre vaut ~6~ et le demi-périmètre **~b_0=3~**.

   b. On note ~c~ le côté de l'hexagone circonscrit. La hauteur d'un triangle équilatéral de côté ~c~ mesure $\dfrac{\sqrt{3}}{2}c$. Ici, cette hauteur est un rayon :

      $$\begin{align*} \dfrac{\sqrt{3}}{2}c &= 1 \\ c &= \dfrac{2}{\sqrt{3}} \end{align*}$$

      Le demi-périmètre est la longueur de trois côtés :

      $$a_0=3\times\dfrac{2}{\sqrt{3}}=\dfrac{6}{\sqrt{3}}=2\sqrt{3}$$

2. Les demi-périmètres ~a_n~ et ~b_n~ sont strictement positifs, et $b_n<\pi<a_n$ donne ~a_n-b_n>0~.
   a. $$\begin{align*} a_{n+1}-a_n &= \dfrac{2a_nb_n-a_n(a_n+b_n)}{a_n+b_n} \\ &= \dfrac{a_nb_n-a_n^2}{a_n+b_n} \\ &= \dfrac{a_n(b_n-a_n)}{a_n+b_n} \end{align*}$$

      Or ~b_n-a_n<0~, ~a_n>0~ et ~a_n+b_n>0~, donc ~a_{n+1}-a_n<0~ : la suite ~(a_n)~ est **décroissante**.

   b. $$\begin{align*} a_{n+1}-b_n &= \dfrac{2a_nb_n-b_n(a_n+b_n)}{a_n+b_n} \\ &= \dfrac{a_nb_n-b_n^2}{a_n+b_n} \\ &= \dfrac{b_n(a_n-b_n)}{a_n+b_n} \end{align*}$$

      Ce nombre est strictement positif, donc ~a_{n+1}>b_n~. En multipliant par ~b_n>0~, on obtient ~a_{n+1}b_n>b_n^2~. La fonction racine carrée est strictement croissante, donc :

      $$b_{n+1}=\sqrt{a_{n+1}b_n}>\sqrt{b_n^2}=b_n$$

      La suite ~(b_n)~ est **croissante**.

3.
   a. Comme ~b_{n+1}>b_n~, on a ~a_{n+1}-b_{n+1}<a_{n+1}-b_n~. D'après la question 2) b) :

      $$a_{n+1}-b_{n+1}<\dfrac{b_n}{a_n+b_n}(a_n-b_n)$$

      Or ~b_n<a_n~, donc ~2b_n<a_n+b_n~, c'est-à-dire $\dfrac{b_n}{a_n+b_n}<\dfrac{1}{2}$. Comme ~a_n-b_n>0~ :

      $$a_{n+1}-b_{n+1}<\dfrac{a_n-b_n}{2}$$

   b. Au rang ~0~, l'écart vaut $a_0-b_0=2\sqrt{3}-3$. Au rang ~1~, la question 3) a) donne $a_1-b_1<\dfrac{2\sqrt{3}-3}{2}$ : l'inégalité est vraie pour ~n=1~.

      Si $a_n-b_n<\dfrac{2\sqrt{3}-3}{2^n}$ à un certain rang, alors :

      $$a_{n+1}-b_{n+1}<\dfrac{a_n-b_n}{2}<\dfrac{2\sqrt{3}-3}{2^{n+1}}$$

      L'inégalité passe au rang suivant. De proche en proche (c'est un raisonnement par récurrence), elle est vraie pour tout entier ~n>=1~.

      On cherche ~n~ par essais, avec $2\sqrt{3}-3\approx0.4641$ :

      $$\dfrac{2\sqrt{3}-3}{2^5}\approx0.0145$$

      $$\dfrac{2\sqrt{3}-3}{2^6}\approx0.0073$$

      L'entier **~n=6~** garantit un écart inférieur à ~0.01~. Il correspond à des polygones à $6\times2^6=384$ côtés.

4.
   a. La suite ~(b_n)~ est croissante et la suite ~(a_n)~ est décroissante. De plus :

      $$0<a_n-b_n<\dfrac{2\sqrt{3}-3}{2^n}$$

      Or ~2^n~ devient aussi grand qu'on veut, donc l'écart se rapproche de ~0~ : les suites sont **adjacentes**. Elles se rapprochent d'un même nombre. Comme $b_n<\pi<a_n$ pour tout ~n~, ce nombre est **$\pi$**.

   b. Au moment où l'on calcule le nouveau `b`, la variable `a` contient déjà ~a_{n+1}~, comme dans la formule :

      ```python
      from math import sqrt

      def archimede(n):
          a = 2 * sqrt(3)
          b = 3
          for k in range(n):
              a = 2 * a * b / (a + b)
              b = sqrt(a * b)
          return b, a
      ```

      On a $96=6\times2^4$, donc ~n=4~. L'appel `archimede(4)` donne $b_4\approx3.14103$ et $a_4\approx3.14271$. On en déduit :

      $$3.141<\pi<3.143$$

      L'écart réel, environ ~0.0017~, est bien plus petit que ce que garantit la question 3) b) : $\dfrac{2\sqrt{3}-3}{2^4}\approx0.029$.
