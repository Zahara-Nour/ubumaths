The semicircle gives right-angled triangles, and Pythagoras' theorem turns the length ~a~ into a square.

1. For ~a=3~, the segment $[BC]$ measures ~4~ units, that is, ~8~ cm, and the point ~H~ is ~2~ cm from ~B~. We measure $AH\approx3.5$ cm, that is, about ~1.75~ units, which is close to $\sqrt{3}\approx1.73$.

   **Proof.** Let ~h=AH~. The point ~A~ is on the semicircle with diameter $[BC]$, and it is different from ~B~ and ~C~: the triangle ~ABC~, inscribed in this semicircle, is right-angled at ~A~. The triangles ~ABH~ and ~ACH~ are right-angled at ~H~, because $(AH)$ is perpendicular to $(BC)$.

   According to Pythagoras' theorem, ~AB^2=1+h^2~ and ~AC^2=a^2+h^2~. Moreover ~AB^2+AC^2=BC^2~, so:

   $$\begin{align*} (1+h^2)+(a^2+h^2) &= (1+a)^2 \\ 1+a^2+2h^2 &= 1+2a+a^2 \\ h^2 &= a \end{align*}$$

   A length is positive, so **$AH=\sqrt{a}$**.

   Another possible proof if $a\neq1$: we apply Pythagoras' theorem in the triangle ~IAH~, with $IA=\dfrac{a+1}{2}$ and $IH=\dfrac{|a-1|}{2}$.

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

2. We carry out the same construction with ~BH=2~ cm and ~HC=6~ cm, so ~BC=8~ cm. The same triangles are right-angled, so:

   $$\begin{align*} (2^2+AH^2)+(6^2+AH^2) &= 8^2 \\ 2AH^2 &= 64-4-36=24 \\ AH^2 &= 12 \end{align*}$$

   The area of the rectangle is also $2\times6=12$ cm². **So the square with side $[AH]$ has the same area as the rectangle.** Its side has length $\sqrt{12}=\sqrt{4\times3}$, that is, **$2\sqrt{3}$ cm**, or about ~3.46~ cm. To finish the square, we draw the perpendiculars to $(AH)$ at ~A~ and at ~H~, then we mark off the length ~AH~ on them with the compasses.

3. **For $\dfrac{1+\sqrt{5}}{2}$.** We carry out the construction with ~a=5~: we obtain a segment of length $\sqrt{5}$. We extend it by a length ~1~ with the compasses: the new segment has length $1+\sqrt{5}$. We place its midpoint: each half has length $\dfrac{1+\sqrt{5}}{2}$.

   **For $\sqrt{\sqrt{2}}$.** We carry out the construction with ~a=2~: we obtain a segment of length $\sqrt{2}$. We carry out the construction again with $a=\sqrt{2}$: we obtain a segment of length $\sqrt{\sqrt{2}}$.

4. **We can construct all three lengths.**

   **For $\sqrt{2}$**, we carry out the construction with ~a=2~. We can also draw the diagonal of a square with side ~1~.

   **For $\dfrac{1}{3}$**, we use the intercept theorem (Thales' theorem). We draw a segment $[MN]$ of length ~1~ and a ray from ~M~ which does not lie on $(MN)$. With the compasses, we place on this ray three points ~P~, ~Q~ and ~R~ such that ~MP=PQ=QR~. We draw the line $(RN)$, then the parallel to $(RN)$ through ~P~: to do this, we draw the perpendicular to $(RN)$ through ~P~, then the perpendicular at ~P~ to this new line. This parallel meets $[MN]$ at a point ~S~. According to the intercept theorem in the triangle ~MNR~:

   $$\dfrac{MS}{MN}=\dfrac{MP}{MR}=\dfrac{1}{3}$$

   Since ~MN=1~, we have $MS=\dfrac{1}{3}$.

   **For $\sqrt{1+\sqrt{3}}$**, we carry out the construction with ~a=3~: we obtain a segment of length $\sqrt{3}$. We extend it by a length ~1~. Then we carry out the construction again with $a=1+\sqrt{3}$: we obtain a segment of length $\sqrt{1+\sqrt{3}}$.
