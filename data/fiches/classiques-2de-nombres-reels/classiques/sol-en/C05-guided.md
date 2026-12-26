The semicircle gives right-angled triangles, and Pythagoras' theorem turns the length ~a~ into a square.

1. The segment $[BC]$ measures ~4~ units, that is, ~8~ cm. We place ~H~ at ~2~ cm from ~B~. We measure $AH\approx3.5$ cm. In the chosen unit, this is **about ~1.75~**, because $\dfrac{3.5}{2}=1.75$. A measurement is never exact, and $\sqrt{3}\approx1.73$: we conjecture that **$AH=\sqrt{3}$**.
2.
   a. The point ~A~ is on the semicircle with diameter $[BC]$, and it is different from ~B~ and ~C~. Now a triangle inscribed in a semicircle, with the diameter as one of its sides, is right-angled. **So ~ABC~ is right-angled at ~A~.**
   b. The lines $(AH)$ and $(BC)$ are perpendicular. So the triangles ~ABH~ and ~ACH~ are right-angled at ~H~. According to Pythagoras' theorem, **~AB^2=1+h^2~ and ~AC^2=a^2+h^2~**.
   c. In the triangle ~ABC~ right-angled at ~A~, we have ~AB^2+AC^2=BC^2~. So:

      $$\begin{align*} (1+h^2)+(a^2+h^2) &= (1+a)^2 \\ 1+a^2+2h^2 &= 1+2a+a^2 \\ 2h^2 &= 2a \\ h^2 &= a \end{align*}$$

      Since ~h~ is a length, ~h~ is positive. So **$AH=h=\sqrt{a}$**.

3.
   a. The segment $[IA]$ is a radius of the semicircle, whose diameter is ~1+a~. So **$IA=\dfrac{a+1}{2}$**.

      We use the line $(BC)$ as a number line with origin ~B~: ~H~ is at ~1~ and ~I~ is at $\dfrac{1+a}{2}$. The distance between these two points is:

      $$IH=\left|\dfrac{1+a}{2}-1\right|=\left|\dfrac{a-1}{2}\right|=\dfrac{|a-1|}{2}$$

   b. If $a\neq1$, the points ~I~ and ~H~ are different and the triangle ~IAH~ is right-angled at ~H~. According to Pythagoras' theorem, ~IA^2=IH^2+h^2~, so:

      $$\begin{align*} h^2 &= \left(\dfrac{a+1}{2}\right)^2-\left(\dfrac{a-1}{2}\right)^2 \\ &= \dfrac{a^2+2a+1-(a^2-2a+1)}{4} \\ &= \dfrac{4a}{4}=a \end{align*}$$

      **We obtain ~h^2=a~ again.**

      If ~a=1~, then ~H~ is the midpoint ~I~: the triangle ~IAH~ is flat. In this case, ~AH=IA=1~, and this is indeed $\sqrt{1}$.

      In the figure, the triangle ~ABC~ is used in the first proof and the radius $[IA]$ in the second.

      ```figure
      fenetre: -0.5 ; 3.9 ; -0.5 ; 2.1
      taille: moyenne
      description: The same construction with the triangle ABC, right-angled at A, and the radius IA as a dashed line.
      ---
      B = point(0, 0, etiquette="bas-gauche")
      C = point(3.4, 0, etiquette="bas-droite")
      H = point(1, 0, etiquette="bas")
      I = point(1.7, 0, etiquette="bas")
      A = point(1, 1.549, etiquette="haut")
      segment(B, C, couleur="noir", epaisseur=2)
      arc(I, rayon=1.7, debut=0, fin=180, couleur="bleu", epaisseur=2)
      segment(A, H, couleur="orange", epaisseur=2)
      angle(C, H, A, marque="carre", couleur="orange")

      segment(A, B, couleur="noir")
      segment(A, C, couleur="noir")
      angle(B, A, C, marque="carre", couleur="noir")
      segment(I, A, couleur="bleu", trait="tirets")
      ```

4.
   a. We obtain $AH=\sqrt{\dfrac{1}{4}}=\dfrac{1}{2}$. **This length is greater than $a=\dfrac{1}{4}$.**
   b. Suppose that ~0<a<1~. If we had $\sqrt{a}\geqslant1$, then we would have $a=\sqrt{a}\times\sqrt{a}\geqslant1$, which is false. So $\sqrt{a}<1$. We multiply both sides by $\sqrt{a}$, which is strictly positive:

      $$\sqrt{a}\times\sqrt{a}<1\times\sqrt{a}$$

      That is, **$a<\sqrt{a}$**.

5.
   a. The triangle ~ABC~ is still right-angled at ~A~, and ~BC=p+q~. With Pythagoras' theorem in ~ABH~, ~ACH~ and ~ABC~:

      $$\begin{align*} (p^2+AH^2)+(q^2+AH^2) &= (p+q)^2 \\ p^2+q^2+2AH^2 &= p^2+2pq+q^2 \\ AH^2 &= pq \end{align*}$$

      The area of the square with side $[AH]$ is ~AH^2~ and that of the rectangle is ~pq~: **these two areas are equal**.

   b. For the rectangle measuring ~2~ by ~8~, the side of the square is $\sqrt{2\times8}=\sqrt{16}$, that is, **~4~**. For the one measuring ~3~ by ~5~, the side of the square is **$\sqrt{15}$**.

6.
   a. We carry out the construction with ~a=2~: we obtain a segment of length $\sqrt{2}$. We carry out the construction again with $a=\sqrt{2}$: we obtain a segment of length $x=\sqrt{\sqrt{2}}$. We check:

      $$x^4=(x^2)^2=(\sqrt{2})^2=2$$

      **The length constructed is suitable, and $x\approx1.19$.**

   b. We carry out the construction with ~a=5~: we obtain a segment of length $\sqrt{5}$. We extend it by a length ~1~ with the compasses: we obtain a segment of length $1+\sqrt{5}$. We place its midpoint: **each half has length $\dfrac{1+\sqrt{5}}{2}$**.
