The idea is to separate the two coordinates: the y-coordinate of $\vec{w}$ gives the time taken, and its x-coordinate gives the drift.

1. We have $\vec{w}(0+0.6\,;1+0)$, that is $\vec{w}(0.6\,;1)$.

   ```figure
   fenetre: -5 ; 11 ; -2 ; 12
   taille: petite
   description: From O, on the bank, the vector v, in blue, perpendicular to the bank. At the tip of v, the vector c of the stream, in grey, parallel to the bank. The sum w, in orange, joins O to the tip of c.
   ---
   segment(point(-5, 0, visible=faux), point(11, 0, visible=faux), couleur="noir", epaisseur=2)
   vecteur(point(0, 0, visible=faux), point(0, 10, visible=faux), couleur="bleu", epaisseur=2)
   vecteur(point(0, 10, visible=faux), point(6, 10, visible=faux), couleur="gris", epaisseur=2)
   vecteur(point(0, 0, visible=faux), point(6, 10, visible=faux), couleur="orange", epaisseur=2)
   O = point(0, 0, couleur="noir", etiquette="bas")
   texte(-1, 5, "v⃗", couleur="bleu")
   texte(3, 10.9, "c⃗", couleur="noir")
   texte(4.9, 5, "w⃗", couleur="orange")
   ```

   The y-coordinate increases by ~1~ m each second: **the crossing takes ~40~ s**. During this time, the x-coordinate increases by ~40*0.6=24~ m. **We arrive at the point $(24\,;40)$**, ~24~ m downstream from the point directly opposite.

2. We must stay on the y-axis, so the x-coordinate of $\vec{w}$ must be zero: ~a+0.6=0~, that is ~a=-0.6~. Then ~b^2=1-0.6^2=0.64~ and ~b>0~, so ~b=0.8~. **The heading is $\vec{v}(-0.6\,;0.8)$.**

   ```figure
   fenetre: -11 ; 5 ; -2 ; 10
   taille: petite
   description: From O, on the bank, the vector v, in blue, leaning to the left, against the stream. At the tip of v, the vector c of the stream, in grey, to the right. The sum w, in orange, is perpendicular to the bank.
   ---
   segment(point(-11, 0, visible=faux), point(5, 0, visible=faux), couleur="noir", epaisseur=2)
   vecteur(point(0, 0, visible=faux), point(-6, 8, visible=faux), couleur="bleu", epaisseur=2)
   vecteur(point(-6, 8, visible=faux), point(0, 8, visible=faux), couleur="gris", epaisseur=2)
   vecteur(point(0, 0, visible=faux), point(0, 8, visible=faux), couleur="orange", epaisseur=2)
   O = point(0, 0, couleur="noir", etiquette="bas")
   texte(-4.2, 3.7, "v⃗", couleur="bleu")
   texte(-3, 8.9, "c⃗", couleur="noir")
   texte(1, 4, "w⃗", couleur="orange")
   ```

   The sine of the angle between the heading and the perpendicular to the bank is ~0.6~. So we swim at about $37^\circ$ to this perpendicular, upstream.

   We have $\vec{w}(0\,;0.8)$, so the time taken is $\dfrac{40}{0.8}=50$. **The crossing takes ~50~ s.**

3. The y-coordinate of $\vec{w}$ is ~b~, so the crossing takes $\dfrac{40}{b}$ seconds. Now ~b^2=1-a^2~, so ~b^2<=1~. Since ~b>0~, we have ~b<=1~ and $\dfrac{40}{b}\geqslant40$, with equality for ~b=1~ and ~a=0~. **The fastest crossing is obtained by swimming straight towards the other bank.** It takes ~40~ s, while the shortest path, directly across, takes ~50~ s.

4.
   a. We would need ~a+1.25=0~, so ~a=-1.25~ and ~a^2=1.5625~. But ~a^2=1-b^2~, so ~a^2<=1~. **No, this is impossible: the stream is faster than the swimming.**

   b. In one second, the x-coordinate increases by ~a+1.25~. The crossing takes $\dfrac{40}{b}$ seconds, so **$d=\dfrac{40(a+1.25)}{b}$**. We replace ~a~ and ~b~:

      - $(0\,;1)$: $d=\dfrac{40\times1.25}{1}=50$ m;
      - $(-0.6\,;0.8)$: $d=\dfrac{40\times0.65}{0.8}=32.5$ m;
      - $(-0.8\,;0.6)$: $d=\dfrac{40\times0.45}{0.6}=30$ m;
      - $(-0.96\,;0.28)$: $d=\dfrac{40\times0.29}{0.28}\approx41.4$ m.

      **The heading $(-0.8\,;0.6)$ gives the smallest of these four drifts.** If we swim too far upstream, the crossing takes longer and the drift increases.

   c. Since ~a^2+b^2=1~, the sum of the two squares is ~1.25^2~. The square ~(0.75a+b)^2~ is positive or zero, so ~(0.75b-a)^2<=1.25^2~. If ~0.75b-a~ were greater than ~1.25~, its square would be greater than ~1.25^2~. **So ~0.75b-a<=1.25~.**

      We deduce that ~0.75b<=a+1.25~. We multiply by ~40~, then divide by ~b~, which is positive:

      $$\begin{align*} \dfrac{40\times0.75b}{b} &\leqslant \dfrac{40(a+1.25)}{b} \\ 30 &\leqslant d \end{align*}$$

      The heading $(-0.8\,;0.6)$ gives exactly ~30~ m. **The smallest possible drift is ~30~ m.**
