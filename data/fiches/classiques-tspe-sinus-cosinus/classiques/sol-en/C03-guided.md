The angle is hard to study directly. We use its sine, which we get by calculating an area in two ways.

1.
   a. The triangle ~OHA~ is right-angled at ~H~, with ~HA=1~, and the triangle ~OHB~ is right-angled at ~H~, with ~HB=4~. By Pythagoras' theorem, **$OA=\sqrt{x^2+1}$ and $OB=\sqrt{x^2+16}$**.

      The angle ~\theta~ is part of the angle $\widehat{HOB}$, which is an acute angle of the right-angled triangle ~OHB~. The points ~O~, ~A~ and ~B~ do not lie on a straight line, so ~\theta~ is not zero. Hence **$0<\theta<\dfrac{\pi}{2}$**.
   b. Since ~\theta~ is acute, ~K~ is on the half-line $[OA)$. In the triangle ~OKB~, right-angled at ~K~, $\sin\theta=\dfrac{BK}{OB}$, so **$BK=OB\times\sin\theta$**. The area of the triangle ~OAB~, with base $[OA]$ and height $[BK]$, is therefore:

      $$\dfrac{OA\times BK}{2}=\dfrac{1}{2}\times OA\times OB\times\sin\theta$$

   c. Now take ~AB=3~ as the base. The height from ~O~ is ~OH=x~, so the area is $\dfrac{3x}{2}$. We set the two expressions equal:

      $$OA\times OB\times\sin\theta=3x$$

      We divide by $OA\times OB$, which is not zero:

      $$\sin\theta=\dfrac{3x}{\sqrt{x^2+1}\,\sqrt{x^2+16}}$$

2.
   a. On $\left]0\,;\dfrac{\pi}{2}\right[$, the sine function is strictly increasing and positive, and the square function is strictly increasing on $[0\,;+\infty[$. The larger ~\theta~ is, the larger $\sin^2\theta$ is, and conversely. **So the two maximums are reached at the same distance.**
   b. We square, then divide the numerator and the denominator by ~x^2~, which is not zero:

      $$\begin{align*} \sin^2\theta &= \dfrac{9x^2}{(x^2+1)(x^2+16)} \\ &= \dfrac{9x^2}{x^4+17x^2+16} \\ &= \dfrac{9}{x^2+17+\frac{16}{x^2}} \end{align*}$$

      **So $\sin^2\theta=\dfrac{9}{f(x)}$.**

3.
   a. The derivative of $\dfrac{16}{x^2}$ is $-\dfrac{32}{x^3}$, so:

      $$\begin{align*} f'(x) &= 2x-\dfrac{32}{x^3} \\ &= \dfrac{2(x^4-16)}{x^3} \\ &= \dfrac{2(x^2-4)(x^2+4)}{x^3} \\ &= \dfrac{2(x-2)(x+2)(x^2+4)}{x^3} \end{align*}$$

      For ~x>0~, the numbers ~x+2~, ~x^2+4~ and ~x^3~ are strictly positive. So ~f'(x)~ has the sign of ~x-2~. Moreover, $f(2)=4+17+4=25$.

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

   b. The quotient $\dfrac{9}{f(x)}$ is greatest when ~f(x)~, which is positive, is smallest. **You should stand ~2~ m from the wall.** Then $\sin^2\theta=\dfrac{9}{25}$ and $\sin\theta>0$, so **$\sin\theta=\dfrac{3}{5}$**. The $\sin^{-1}$ key of the calculator gives **$\theta\approx36.9^\circ$**, about ~0.644~ radian.
   c. We calculate $f(1)=1+17+16=34$ and $f(4)=16+17+1=34$. The two sines are equal to $\dfrac{3}{\sqrt{34}}$, and both angles are acute: **they are the same, about $31.0^\circ$**.

4.
   a. We have $A(0\,;1)$ and $B(0\,;4)$. So:

      $$\begin{align*} IA &= \sqrt{(0-2)^2+(1-2.5)^2}=\sqrt{6.25}=2.5 \\ IB &= \sqrt{(0-2)^2+(4-2.5)^2}=\sqrt{6.25}=2.5 \end{align*}$$

      **The circle with centre ~I~ and radius ~2.5~ does pass through ~A~ and ~B~.**
   b. A point $M(x\,;0)$ on the ~x~-axis is on the circle if and only if $IM^2=6.25$, that is:

      $$\begin{align*} (x-2)^2+(0-2.5)^2 &= 6.25 \\ (x-2)^2 &= 0 \\ x &= 2 \end{align*}$$

      The only common point is $M(2\,;0)$. **It is the best place to stand**: the circle that passes through the two edges of the painting touches the eye-level line exactly where you should be.

      ```figure
      fenetre: -0.9 ; 5.3 ; -0.7 ; 5.3
      taille: moyenne
      description: The circle with centre I and radius 2.5 passes through A and B, on the wall. It touches the line at eye level at the single point M, 2 m from the wall.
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
   a. For ~x>0~:

      $$\begin{align*} F'(x) &= 2x-\dfrac{2a^2b^2}{x^3} \\ &= \dfrac{2(x^4-a^2b^2)}{x^3} \\ &= \dfrac{2(x^2-ab)(x^2+ab)}{x^3} \end{align*}$$

      Since ~x>0~ and ~ab>0~, $F'(x)$ has the sign of ~x^2-ab~: negative before $\sqrt{ab}$, positive after it. So ~F~ has its minimum at $\sqrt{ab}$, and **the best distance is $\sqrt{ab}$**. This minimum is:

      $$F(\sqrt{ab})=ab+a^2+b^2+ab=(a+b)^2$$

      So $\sin^2\theta=\dfrac{(b-a)^2}{(b+a)^2}$. Since $\sin\theta>0$ and ~b>a~, we get **$\sin\theta=\dfrac{b-a}{b+a}$**. With ~a=1~ and ~b=4~, we find ~2~ m and $\dfrac{3}{5}$ again.
   b. Seen from above, the situation is the same: the line of the posts plays the part of the wall, and the try that of the point ~H~. We take ~a=10~ and ~b=10+5.6=15.6~. The best distance is:

      $$\sqrt{10\times15.6}=\sqrt{156}\approx12.5$$

      **The kicker should move back about ~12.5~ m.** Then:

      $$\sin\theta=\dfrac{15.6-10}{15.6+10}=\dfrac{5.6}{25.6}=0.21875$$

      **The angle is about $12.6^\circ$.** We are only looking for the largest angle here: the length of the kick and the height of the crossbar are not taken into account.
