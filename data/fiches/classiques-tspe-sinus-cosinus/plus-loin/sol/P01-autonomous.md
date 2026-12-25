On étudie la fonction tangente sur un intervalle de longueur $\pi$, et la périodicité donne le reste. Comme elle est strictement croissante sur cet intervalle, elle permet de retrouver un angle à partir d'une pente.

1.
   a. $\tan(x)$ est défini quand $\cos(x)\neq0$, c'est-à-dire pour tout réel ~x~ **différent des nombres $\dfrac{\pi}{2}+k\pi$**, où $k$ est un entier relatif.

      Comme $\cos(-x)=\cos(x)$ et $\cos(x+\pi)=-\cos(x)$, si $\tan(x)$ est défini, $\tan(-x)$ et $\tan(x+\pi)$ le sont aussi. De plus :

      $$\begin{align*} \tan(-x) &= \dfrac{-\sin(x)}{\cos(x)}=-\tan(x) \\ \tan(x+\pi) &= \dfrac{-\sin(x)}{-\cos(x)}=\tan(x) \end{align*}$$

      La fonction tangente est **impaire** et **périodique de période $\pi$**.

   b. **La dérivée.** Sur cet intervalle, $\cos(x)>0$ : la fonction est le quotient de deux fonctions dérivables, et le dénominateur ne s'annule pas. Elle est dérivable, et :

      $$\begin{align*} \tan'(x) &= \dfrac{\cos(x)\cos(x)-\sin(x)(-\sin(x))}{\cos^2(x)} \\ &= \dfrac{\cos^2(x)+\sin^2(x)}{\cos^2(x)} \\ &= 1+\tan^2(x) \end{align*}$$

      Cette dérivée est strictement positive : la fonction est **strictement croissante** sur $\left]-\dfrac{\pi}{2}\,;\dfrac{\pi}{2}\right[$.

      **Les limites.** Quand ~x~ tend vers $\dfrac{\pi}{2}$ par valeurs inférieures, $\sin(x)$ tend vers ~1~ et $\cos(x)$ tend vers ~0~ en restant strictement positif. Par quotient, $\tan(x)$ tend vers **$+\infty$**. Comme la fonction est impaire, sa limite en $-\dfrac{\pi}{2}$ est **$-\infty$**. Les droites d'équations $x=\dfrac{\pi}{2}$ et $x=-\dfrac{\pi}{2}$ sont asymptotes à la courbe.

      **Sur l'ensemble de définition**, la fonction n'est **pas croissante** : $\dfrac{\pi}{4}<\dfrac{3\pi}{4}$, mais $\tan\left(\dfrac{\pi}{4}\right)=1$ et $\tan\left(\dfrac{3\pi}{4}\right)=\tan\left(-\dfrac{\pi}{4}\right)=-1$. Le signe de la dérivée ne donne le sens de variation que sur un intervalle.

      ```courbe
      x: -pi/2 ; 3*pi/2
      y: -6 ; 6
      grille: pi/2 ; 1
      f(x) = tan(x)   bleu
      d(x) = x   orange pointillé
      asymptotes: x=pi/2
      taille: moyenne
      description: La courbe de la fonction tangente sur deux périodes, de part et d'autre de l'asymptote verticale d'équation x = π/2, et la droite d'équation y = x en pointillés, tangente à la courbe en 0.
      ```

      En pointillés, la droite d'équation ~y=x~ servira à la question c).

   c. La dérivée de $1+\tan^2(x)$ est de la forme $2uu'$ :

      $$\tan''(x)=2\tan(x)\left(1+\tan^2(x)\right)$$

      Elle est du signe de $\tan(x)$, donc négative avant ~0~ et positive après. La fonction est **concave** sur $\left]-\dfrac{\pi}{2}\,;0\right]$ et **convexe** sur $\left[0\,;\dfrac{\pi}{2}\right[$ ; l'origine est un point d'inflexion.

      La tangente à la courbe en ce point a pour équation ~y=x~, car $\tan(0)=0$ et $\tan'(0)=1$. Sur $\left[0\,;\dfrac{\pi}{2}\right[$, la fonction est convexe, donc sa courbe est au-dessus de cette tangente : **$\tan(x)\geqslant x$**.

2.
   a. Sur $\left]-\dfrac{\pi}{2}\,;\dfrac{\pi}{2}\right[$, la fonction est continue, car dérivable, et strictement croissante, de limites $-\infty$ et $+\infty$. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $\tan(x)=m$ y a **une unique solution** $\alpha$.

      La fonction a pour période $\pi$ : dans chaque intervalle obtenu en décalant le premier de $k\pi$, l'unique solution est $\alpha+k\pi$. Les solutions dans $\mathbb{R}$ sont **les réels $\alpha+k\pi$**, où $k$ est un entier relatif.

   b. Dans le triangle rectangle formé par la route et l'horizontale, le côté opposé à l'angle cherché mesure ~10~ m et le côté adjacent ~100~ m. L'angle $\alpha$ vérifie $\tan(\alpha)=\dfrac{10}{100}=0.1$. La calculatrice donne $\alpha\approx0.0997$ rad, soit environ **$5.7^\circ$**.

3. **La position.** Le faisceau tourne de $2\pi$ radians en ~12~ s, donc de $\dfrac{\pi}{6}$ radian par seconde. À l'instant ~t~, il a tourné de $\dfrac{\pi t}{6}$. Le phare, le point du mur le plus proche et la tache forment un triangle rectangle en ce point. Le côté adjacent mesure ~100~ m. La distance ~d(t)~, en mètres, entre la tache et le point le plus proche est donc :

   $$d(t)=100\tan\left(\dfrac{\pi t}{6}\right)$$

   **La vitesse.** On dérive une fonction composée :

   $$d'(t)=\dfrac{100\pi}{6}\left(1+\tan^2\left(\dfrac{\pi t}{6}\right)\right)$$

   À l'instant ~0~, $d'(0)=\dfrac{100\pi}{6}\approx52.4$ m/s. À l'instant ~2~, $\tan^2\left(\dfrac{\pi}{3}\right)=3$, donc $d'(2)=4\times\dfrac{100\pi}{6}\approx209.4$ m/s. La vitesse est **exactement quatre fois plus grande**.

   **Quand ~t~ tend vers ~3~**, $\dfrac{\pi t}{6}$ tend vers $\dfrac{\pi}{2}$ par valeurs inférieures. Par composition, ~d(t)~ tend vers **$+\infty$** : la tache s'éloigne sans limite. À l'instant ~3~, le faisceau est parallèle au mur et ne l'éclaire plus.
