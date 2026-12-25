L'angle est difficile à étudier directement. On passe par son sinus, que l'on obtient en calculant une aire de deux façons.

1.
   a. Le triangle ~OHA~ est rectangle en ~H~, avec ~HA=1~, et le triangle ~OHB~ est rectangle en ~H~, avec ~HB=4~. D'après le théorème de Pythagore, **$OA=\sqrt{x^2+1}$ et $OB=\sqrt{x^2+16}$**.

      L'angle ~\theta~ est une partie de l'angle $\widehat{HOB}$, qui est un angle aigu du triangle rectangle ~OHB~. Les points ~O~, ~A~ et ~B~ ne sont pas alignés, donc ~\theta~ n'est pas nul. Ainsi **$0<\theta<\dfrac{\pi}{2}$**.
   b. Comme ~\theta~ est aigu, ~K~ est sur la demi-droite $[OA)$. Dans le triangle ~OKB~ rectangle en ~K~, $\sin\theta=\dfrac{BK}{OB}$, donc **$BK=OB\times\sin\theta$**. L'aire du triangle ~OAB~, de base $[OA]$ et de hauteur $[BK]$, est donc :

      $$\dfrac{OA\times BK}{2}=\dfrac{1}{2}\times OA\times OB\times\sin\theta$$

   c. On prend maintenant pour base ~AB=3~. La hauteur issue de ~O~ est ~OH=x~, donc l'aire est $\dfrac{3x}{2}$. On égale les deux expressions :

      $$OA\times OB\times\sin\theta=3x$$

      On divise par $OA\times OB$, qui n'est pas nul :

      $$\sin\theta=\dfrac{3x}{\sqrt{x^2+1}\,\sqrt{x^2+16}}$$

2.
   a. Sur $\left]0\,;\dfrac{\pi}{2}\right[$, la fonction sinus est strictement croissante et positive, et la fonction carré est strictement croissante sur $[0\,;+\infty[$. Plus ~\theta~ est grand, plus $\sin^2\theta$ est grand, et inversement. **Les deux maximums sont donc atteints à la même distance.**
   b. On élève au carré, puis on divise le numérateur et le dénominateur par ~x^2~, qui n'est pas nul :

      $$\begin{align*} \sin^2\theta &= \dfrac{9x^2}{(x^2+1)(x^2+16)} \\ &= \dfrac{9x^2}{x^4+17x^2+16} \\ &= \dfrac{9}{x^2+17+\frac{16}{x^2}} \end{align*}$$

      **On a bien $\sin^2\theta=\dfrac{9}{f(x)}$.**

3.
   a. La dérivée de $\dfrac{16}{x^2}$ est $-\dfrac{32}{x^3}$, donc :

      $$\begin{align*} f'(x) &= 2x-\dfrac{32}{x^3} \\ &= \dfrac{2(x^4-16)}{x^3} \\ &= \dfrac{2(x^2-4)(x^2+4)}{x^3} \\ &= \dfrac{2(x-2)(x+2)(x^2+4)}{x^3} \end{align*}$$

      Pour ~x>0~, les nombres ~x+2~, ~x^2+4~ et ~x^3~ sont strictement positifs. Donc ~f'(x)~ est du signe de ~x-2~. De plus, $f(2)=4+17+4=25$.

      ```variation
      variable: x
      domain: 0, 2, +inf

      sign: f'(x)
        0: ||
        0,2: -
        2: z
        2,+inf: +

      variation: f(x)
        0: ||, right, , top
        2: 25, bottom
        +inf: \;, top
      ```

   b. Le quotient $\dfrac{9}{f(x)}$ est maximal quand ~f(x)~, qui est positif, est minimal. **Il faut se placer à ~2~ m du mur.** On a alors $\sin^2\theta=\dfrac{9}{25}$ et $\sin\theta>0$, donc **$\sin\theta=\dfrac{3}{5}$**. La touche $\sin^{-1}$ de la calculatrice donne **$\theta\approx36.9^\circ$**, soit environ ~0.644~ radian.
   c. On calcule $f(1)=1+17+16=34$ et $f(4)=16+17+1=34$. Les deux sinus sont égaux à $\dfrac{3}{\sqrt{34}}$, et les deux angles sont aigus : **ce sont les mêmes, environ $31.0^\circ$**.

4.
   a. On a $A(0\,;1)$ et $B(0\,;4)$. Donc :

      $$\begin{align*} IA &= \sqrt{(0-2)^2+(1-2.5)^2}=\sqrt{6.25}=2.5 \\ IB &= \sqrt{(0-2)^2+(4-2.5)^2}=\sqrt{6.25}=2.5 \end{align*}$$

      **Le cercle de centre ~I~ et de rayon ~2.5~ passe bien par ~A~ et par ~B~.**
   b. Un point $M(x\,;0)$ de l'axe des abscisses est sur le cercle si et seulement si $IM^2=6.25$, c'est-à-dire :

      $$\begin{align*} (x-2)^2+(0-2.5)^2 &= 6.25 \\ (x-2)^2 &= 0 \\ x &= 2 \end{align*}$$

      Le seul point commun est $M(2\,;0)$. **C'est la meilleure place** : le cercle qui passe par les deux bords du tableau touche la droite des yeux exactement là où il faut se mettre.

      ```figure
      fenetre: -0.9 ; 5.3 ; -0.7 ; 5.3
      taille: moyenne
      description: Le cercle de centre I et de rayon 2.5 passe par A et B, sur le mur. Il touche la droite des yeux au seul point M, à 2 m du mur.
      ---
      segment(point(0, -0.4, visible=faux), point(0, 5.2, visible=faux), couleur="noir", epaisseur=2)
      segment(point(-0.6, 0, visible=faux), point(5.2, 0, visible=faux), couleur="noir", trait="tirets")
      I = point(2, 2.5, etiquette="droite")
      cercle(I, 2.5, couleur="vert", epaisseur=2)
      H = point(0, 0, etiquette="bas-gauche")
      A = point(0, 1, etiquette="gauche")
      B = point(0, 4, etiquette="gauche")
      M = point(2, 0, etiquette="bas")
      segment(A, B, couleur="bleu", epaisseur=5)
      segment(M, A, couleur="orange", epaisseur=2)
      segment(M, B, couleur="orange", epaisseur=2)
      ```

5.
   a. Pour ~x>0~ :

      $$\begin{align*} F'(x) &= 2x-\dfrac{2a^2b^2}{x^3} \\ &= \dfrac{2(x^4-a^2b^2)}{x^3} \\ &= \dfrac{2(x^2-ab)(x^2+ab)}{x^3} \end{align*}$$

      Comme ~x>0~ et ~ab>0~, $F'(x)$ est du signe de ~x^2-ab~ : négatif avant $\sqrt{ab}$, positif après. Donc ~F~ a son minimum en $\sqrt{ab}$, et **la meilleure distance est $\sqrt{ab}$**. Ce minimum est :

      $$F(\sqrt{ab})=ab+a^2+b^2+ab=(a+b)^2$$

      Donc $\sin^2\theta=\dfrac{(b-a)^2}{(b+a)^2}$. Comme $\sin\theta>0$ et ~b>a~, on obtient **$\sin\theta=\dfrac{b-a}{b+a}$**. Avec ~a=1~ et ~b=4~, on retrouve ~2~ m et $\dfrac{3}{5}$.
   b. Vue de dessus, la situation est la même : la ligne des poteaux joue le rôle du mur, et l'essai celui du point ~H~. On prend ~a=10~ et ~b=10+5.6=15.6~. La meilleure distance est :

      $$\sqrt{10\times15.6}=\sqrt{156}\approx12.5$$

      **Le tireur doit reculer d'environ ~12.5~ m.** On a alors :

      $$\sin\theta=\dfrac{15.6-10}{15.6+10}=\dfrac{5.6}{25.6}=0.21875$$

      **L'angle est d'environ $12.6^\circ$.** On ne cherche ici que le plus grand angle : la longueur du tir et la hauteur de la barre ne sont pas prises en compte.
