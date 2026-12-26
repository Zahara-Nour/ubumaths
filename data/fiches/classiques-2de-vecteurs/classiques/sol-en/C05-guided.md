The idea is to separate the two coordinates: the y-coordinate of $\vec{w}$ gives the time taken, and its x-coordinate gives the drift.

1.
   a. We place $\vec{c}$ at the tip of $\vec{v}$. We work out $\vec{w}(0+0.6\,;1+0)$, that is **$\vec{w}(0.6\,;1)$**.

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

      Its magnitude is $\sqrt{0.6^2+1^2}=\sqrt{1.36}\approx1.17$. **Seen from the bank, we move at about ~1.17~ m/s.**

   b. The y-coordinate of $\vec{w}$ is ~1~: **the y-coordinate increases by ~1~ m each second**. The stream makes no difference to this. To reach the y-coordinate ~40~, it takes **~40~ s**.

      During this time, the x-coordinate increases by ~40*0.6=24~ m. **We arrive at the point $(24\,;40)$: we have drifted ~24~ m.**

   c. The distance between $O$ and the arrival point is $\sqrt{24^2+40^2}=\sqrt{2176}\approx46.6$. **We have travelled about ~46.6~ m.**

2.
   a. We must stay on the y-axis, so **the x-coordinate of $\vec{w}$ must be ~0~**. So ~a+0.6=0~, that is ~a=-0.6~. Then ~b^2=1-0.6^2=0.64~ and ~b>0~, so ~b=0.8~. **The heading is $\vec{v}(-0.6\,;0.8)$, and $\vec{w}(0\,;0.8)$.**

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

   b. The y-coordinate increases by ~0.8~ m each second. The time taken is $\dfrac{40}{0.8}=50$. **The crossing takes ~50~ s.**

   c. The vectors $\vec{v}$, $\vec{c}$ and $\vec{w}$ form a right-angled triangle. Its hypotenuse is ~1~, and the side opposite the angle we want is ~0.6~. So the sine of the angle is ~0.6~. **The heading is about $37^\circ$ away from the perpendicular, upstream**, that is against the stream.

3.
   a. The y-coordinate of $\vec{w}$ is ~b+0=b~. So the y-coordinate increases by ~b~ metres each second, and ~40~ m must be covered. **The crossing takes $\dfrac{40}{b}$ seconds**, whatever the stream.

   b. We have ~b^2=1-a^2~, so ~b^2<=1~. Since ~b>0~, we get **~b<=1~**. So $\dfrac{40}{b}\geqslant40$, with equality for ~b=1~ and ~a=0~. **The fastest crossing takes ~40~ s: it is when we swim straight towards the other bank.**

      The shortest path, ~40~ m long, arrives directly opposite and takes ~50~ s. When we swim straight, the path is about ~46.6~ m long and takes ~40~ s. **The shortest path is not the fastest one.**

4.
   a. We would need ~a+1.25=0~, so ~a=-1.25~ and ~a^2=1.5625~. But ~a^2=1-b^2~, so ~a^2<=1~. **This is impossible: the stream is faster than the swimming.**

   b. The x-coordinate of $\vec{w}$ is ~a+1.25~: this is the drift in one second. From question 3) a), the crossing takes $\dfrac{40}{b}$ seconds. We multiply: **$d=\dfrac{40(a+1.25)}{b}$**.

   c. We first check that ~0.96^2+0.28^2=0.9216+0.0784=1~. Then we replace ~a~ and ~b~:

      - $(0\,;1)$: $d=\dfrac{40\times1.25}{1}=50$ m;
      - $(-0.6\,;0.8)$: $d=\dfrac{40\times0.65}{0.8}=32.5$ m;
      - $(-0.8\,;0.6)$: $d=\dfrac{40\times0.45}{0.6}=30$ m;
      - $(-0.96\,;0.28)$: $d=\dfrac{40\times0.29}{0.28}\approx41.4$ m.

      **Among these four headings, $(-0.8\,;0.6)$ gives the smallest drift: ~30~ m.** If we swim too far upstream, the crossing takes longer and the drift increases.

5.
   a. We expand each square:

      $$\begin{align*} (0.75b-a)^2 &= 0.5625b^2-1.5ab+a^2 \\ (0.75a+b)^2 &= 0.5625a^2+1.5ab+b^2 \end{align*}$$

      We add: the terms in ~ab~ cancel out. The sum is $1.5625a^2+1.5625b^2$, that is $1.5625(a^2+b^2)$. **Since ~a^2+b^2=1~, it is always equal to ~1.5625=1.25^2~.**

   b. The square ~(0.75a+b)^2~ is positive or zero. **So ~(0.75b-a)^2<=1.25^2~.** If ~0.75b-a~ were greater than ~1.25~, its square would be greater than ~1.25^2~, which is false. **So ~0.75b-a<=1.25~.**

   c. We add ~a~ to both sides: **~0.75b<=a+1.25~**. We multiply by ~40~, then divide by ~b~, which is positive:

      $$\begin{align*} \dfrac{40\times0.75b}{b} &\leqslant \dfrac{40(a+1.25)}{b} \\ 30 &\leqslant d \end{align*}$$

      So the drift is always at least ~30~ m, and it is equal to ~30~ m for the heading $(-0.8\,;0.6)$. **The smallest possible drift is ~30~ m.**
