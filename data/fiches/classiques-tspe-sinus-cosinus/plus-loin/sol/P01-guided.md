On étudie la fonction tangente sur un intervalle de longueur $\pi$, et la périodicité donne le reste. Comme elle est strictement croissante sur cet intervalle, elle permet de retrouver un angle à partir d'une pente.

1.
   a. $\tan(x)$ n'est pas défini quand $\cos(x)=0$, c'est-à-dire pour $x=\dfrac{\pi}{2}+k\pi$, où $k$ est un entier relatif.

      Les valeurs du sinus et du cosinus donnent $\tan(0)=\dfrac{0}{1}=0$, puis :

      $$\begin{align*} \tan\left(\dfrac{\pi}{6}\right) &= \dfrac{1}{2}\times\dfrac{2}{\sqrt{3}}=\dfrac{1}{\sqrt{3}} \\ \tan\left(\dfrac{\pi}{4}\right) &= 1 \\ \tan\left(\dfrac{\pi}{3}\right) &= \dfrac{\sqrt{3}}{2}\times\dfrac{2}{1}=\sqrt{3} \end{align*}$$

   b. Si $\cos(x)\neq0$, alors $\cos(-x)=\cos(x)\neq0$ : l'ensemble de définition est symétrique par rapport à ~0~. De plus :

      $$\tan(-x)=\dfrac{-\sin(x)}{\cos(x)}=-\tan(x)$$

      La fonction tangente est **impaire**.

   c. On a $\cos(x+\pi)=-\cos(x)$ et $\sin(x+\pi)=-\sin(x)$. Donc $\cos(x+\pi)$ est non nul en même temps que $\cos(x)$, et :

      $$\tan(x+\pi)=\dfrac{-\sin(x)}{-\cos(x)}=\tan(x)$$

      La fonction tangente est **périodique de période $\pi$**. Le sinus et le cosinus changent tous les deux de signe, mais pas leur quotient.

   d. On a $M(\cos(x)\,;\sin(x))$, et $T$ a pour abscisse ~1~, car la tangente en $I$ a pour équation ~x=1~. L'égalité $\overrightarrow{OT}=k\overrightarrow{OM}$ donne pour les abscisses $1=k\cos(x)$, donc $k=\dfrac{1}{\cos(x)}$. L'ordonnée de $T$ est alors :

      $$k\sin(x)=\dfrac{\sin(x)}{\cos(x)}=\tan(x)$$

2.
   a. Sur cet intervalle, $\cos(x)>0$ : la fonction est le quotient de deux fonctions dérivables, et le dénominateur ne s'annule pas. Elle est donc dérivable, et :

      $$\begin{align*} \tan'(x) &= \dfrac{\cos(x)\cos(x)-\sin(x)(-\sin(x))}{\cos^2(x)} \\ &= \dfrac{\cos^2(x)+\sin^2(x)}{\cos^2(x)} \end{align*}$$

      Comme $\cos^2(x)+\sin^2(x)=1$, on obtient $\tan'(x)=\dfrac{1}{\cos^2(x)}$. En séparant la fraction en deux, on obtient aussi $\tan'(x)=1+\dfrac{\sin^2(x)}{\cos^2(x)}=1+\tan^2(x)$.

   b. Pour tout ~x~ de l'intervalle, $1+\tan^2(x)\geqslant1>0$. La fonction tangente est **strictement croissante** sur $\left]-\dfrac{\pi}{2}\,;\dfrac{\pi}{2}\right[$.

   c. Quand ~x~ tend vers $\dfrac{\pi}{2}$ par valeurs inférieures, $\sin(x)$ tend vers ~1~ et $\cos(x)$ tend vers ~0~ en restant strictement positif. Par quotient, $\tan(x)$ tend vers $+\infty$. La fonction est impaire, donc elle tend vers $-\infty$ en $-\dfrac{\pi}{2}$.

      Les droites d'équations $x=\dfrac{\pi}{2}$ et $x=-\dfrac{\pi}{2}$ sont **asymptotes verticales** à la courbe.

      ```variation
      variable: x
      domain: -\frac{\pi}{2}, \frac{\pi}{2}

      sign: \tan'(x)
        -\frac{\pi}{2}: ||
        -\frac{\pi}{2},\frac{\pi}{2}: +
        \frac{\pi}{2}: ||

      variation: \tan(x)
        -\frac{\pi}{2}: ||, right, -inf, bottom
        \frac{\pi}{2}: ||, left, +inf, top
      ```

   d. Comme $\dfrac{3\pi}{4}=-\dfrac{\pi}{4}+\pi$, on a $\tan\left(\dfrac{3\pi}{4}\right)=\tan\left(-\dfrac{\pi}{4}\right)=-1$. Or $\dfrac{\pi}{4}<\dfrac{3\pi}{4}$ et pourtant $\tan\left(\dfrac{\pi}{4}\right)=1>-1$ : la fonction n'est **pas croissante** sur son ensemble de définition.

      Le signe de la dérivée donne le sens de variation **sur un intervalle**. L'ensemble de définition n'en est pas un : il est coupé en $\dfrac{\pi}{2}$, où la fonction repart de $-\infty$.

      ```courbe
      x: -pi/2 ; 3*pi/2
      y: -6 ; 6
      grille: pi/2 ; 1
      f(x) = tan(x)   bleu
      d(x) = x   orange pointillé
      asymptotes: x=pi/2
      taille: moyenne
      description: La courbe de la fonction tangente sur deux périodes, de part et d'autre de l'asymptote verticale d'équation x = π/2, et la droite d'équation y = x en pointillés. La droite touche la courbe en 0 et la coupe une seule fois entre π/2 et 3π/2.
      ```

      En pointillés, la droite d'équation ~y=x~ servira aux questions 3) et 6).

3.
   a. La dérivée de $1+\tan^2(x)$ est celle d'une fonction de la forme ~1+u^2~, soit $2uu'$ :

      $$\begin{align*} \tan''(x) &= 2\tan(x)\times\tan'(x) \\ &= 2\tan(x)\left(1+\tan^2(x)\right) \end{align*}$$

   b. Comme $1+\tan^2(x)>0$, la dérivée seconde est du signe de $\tan(x)$. La fonction tangente est strictement croissante et s'annule en ~0~ : $\tan(x)$ est négatif avant ~0~ et positif après.

      La fonction est **concave** sur $\left]-\dfrac{\pi}{2}\,;0\right]$ et **convexe** sur $\left[0\,;\dfrac{\pi}{2}\right[$. Sa dérivée seconde s'annule en changeant de signe en ~0~ : l'origine est un **point d'inflexion**. Comme $\tan(0)=0$ et $\tan'(0)=1$, la tangente en ce point a pour équation **~y=x~**.

   c. Sur $\left[0\,;\dfrac{\pi}{2}\right[$, la fonction est convexe : sa courbe est au-dessus de ses tangentes, donc de la droite d'équation ~y=x~. Ainsi **$\tan(x)\geqslant x$**.

4.
   a. Sur $\left]-\dfrac{\pi}{2}\,;\dfrac{\pi}{2}\right[$, la fonction tangente est continue, car dérivable, et strictement croissante. Ses limites aux bornes sont $-\infty$ et $+\infty$, et ~m~ est compris entre les deux. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $\tan(x)=m$ a **une unique solution** dans cet intervalle.

   b. La fonction a pour période $\pi$. Dans chaque intervalle obtenu en décalant le premier de $k\pi$, il y a donc une unique solution, qui est $\alpha+k\pi$. Ces intervalles contiennent tous les réels où la tangente est définie. Les solutions sont **les réels $\alpha+k\pi$**, où $k$ est un entier relatif.

   c. On cherche $\alpha$ dans $\left]-\dfrac{\pi}{2}\,;\dfrac{\pi}{2}\right[$ tel que $\tan(\alpha)=\dfrac{1}{\sqrt{3}}$. D'après la question 1) a), **$\alpha=\dfrac{\pi}{6}$**, soit $30^\circ$.

   d. La pente est $\dfrac{10}{100}=0.1$. La touche $\tan^{-1}$ donne $\alpha\approx0.0997$ rad. On multiplie par $\dfrac{180}{\pi}$ : la route fait un angle d'environ **$5.7^\circ$** avec l'horizontale.

5.
   a. Un tour, soit $2\pi$ radians, dure ~12~ s : le faisceau tourne de $\dfrac{2\pi}{12}=\dfrac{\pi}{6}$ radian par seconde. À l'instant ~t~, il a tourné de $\dfrac{\pi t}{6}$.

      Le phare, le point $P$ et la tache forment un triangle rectangle en $P$. Le côté adjacent à cet angle mesure ~100~ m et le côté opposé mesure ~d(t)~, donc $\dfrac{d(t)}{100}=\tan\left(\dfrac{\pi t}{6}\right)$ et :

      $$d(t)=100\tan\left(\dfrac{\pi t}{6}\right)$$

      Pour ~t=0~, le triangle est aplati, et la formule donne bien ~d(0)=0~.

   b. On dérive une fonction composée ; la dérivée de $\dfrac{\pi t}{6}$ est $\dfrac{\pi}{6}$ :

      $$d'(t)=\dfrac{100\pi}{6}\left(1+\tan^2\left(\dfrac{\pi t}{6}\right)\right)$$

      - À l'instant ~0~ : $d'(0)=\dfrac{100\pi}{6}\approx52.4$ m/s.
      - À l'instant ~2~ : $\tan^2\left(\dfrac{\pi}{3}\right)=3$, donc $d'(2)=\dfrac{100\pi}{6}\times4\approx209.4$ m/s.

      La vitesse a été **multipliée par ~4~**, alors que le faisceau tourne toujours à la même vitesse.

   c. Quand ~t~ tend vers ~3~, $\dfrac{\pi t}{6}$ tend vers $\dfrac{\pi}{2}$ par valeurs inférieures. Par composition, ~d(t)~ tend vers **$+\infty$**. Au bout de ~3~ s, le faisceau a fait un quart de tour : il est parallèle au mur et ne l'éclaire plus.

6.
   a. Sur cet intervalle, le cosinus ne s'annule pas. La fonction ~v~ est dérivable et $v'(x)=1+\tan^2(x)-1=\tan^2(x)$. Cette dérivée est positive ou nulle, et ne s'annule que lorsque $\tan(x)=0$, c'est-à-dire en $\pi$. Donc ~v~ est **strictement croissante**.

   b. Comme $\tan(x)=\tan(x-\pi)$, et comme $x-\pi$ est dans $\left]-\dfrac{\pi}{2}\,;\dfrac{\pi}{2}\right[$, la question 2) c) donne la limite de $\tan(x)$ : $-\infty$ en $\dfrac{\pi}{2}$ et $+\infty$ en $\dfrac{3\pi}{2}$. De son côté, ~-x~ a une limite finie. Par somme, ~v(x)~ tend vers **$-\infty$** en $\dfrac{\pi}{2}$ et vers **$+\infty$** en $\dfrac{3\pi}{2}$.

   c. La fonction ~v~ est continue et strictement croissante, et ~0~ est compris entre ses limites. D'après le corollaire du théorème des valeurs intermédiaires, l'équation ~v(x)=0~, c'est-à-dire $\tan(x)=x$, a une unique solution. La calculatrice, en radians, donne $v(4.493)<0$ et $v(4.494)>0$ : la solution est environ **$4.493$**. C'est l'abscisse du point où la droite d'équation ~y=x~ coupe la seconde branche de la courbe.
