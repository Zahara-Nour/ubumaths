The diagonals produce two similar triangles: from these we deduce the length of the diagonal, then the cosines in right-angled triangles.

1. Let $\Omega$ be the centre of the pentagon. The angle at the centre $\widehat{A\Omega B}$ is $\dfrac{360^\circ}{5}=72^\circ$ and the triangle $\Omega AB$ is isosceles with $\Omega A=\Omega B$, so $\widehat{\Omega AB}=54^\circ$. Similarly $\widehat{\Omega AE}=54^\circ$: **the angle $\widehat{BAE}$ is $108^\circ$**, and so are the other four.

   The triangle ~ABC~ is isosceles with ~BA=BC~, so $\widehat{BAC}=\dfrac{180^\circ-108^\circ}{2}=36^\circ$. Similarly $\widehat{DAE}=36^\circ$. Hence **$\widehat{CAD}=108^\circ-2\times36^\circ=36^\circ$**. As ~AC=AD~, **$\widehat{ACD}=\widehat{ADC}=\dfrac{180^\circ-36^\circ}{2}=72^\circ$**.

2. The bisector divides $\widehat{ACD}$ into two angles of $36^\circ$. The triangle ~ACF~ has two angles of $36^\circ$, at ~A~ and ~C~: it is isosceles, with ~FA=CF~. In the triangle ~CDF~, the angle at ~F~ is $180^\circ-36^\circ-72^\circ=72^\circ$, like the angle at ~D~: it is isosceles, with ~CF=CD=1~. So ~FA=1~ and ~FD=x-1~.

   The triangles ~ACD~ and ~CDF~ have the same angles: they are similar. So:

   $$\dfrac{AC}{CD}=\dfrac{CD}{DF}$$

   That is, $\dfrac{x}{1}=\dfrac{1}{x-1}$, which gives **~x^2-x-1=0~**. The discriminant is ~5~ and the solutions are $\dfrac{1-\sqrt{5}}{2}<0$ and $\dfrac{1+\sqrt{5}}{2}$. As ~x>0~, **$x=\dfrac{1+\sqrt{5}}{2}$**: this is the golden ratio.

3. We have $36^\circ=\dfrac{\pi}{5}$ rad and $72^\circ=\dfrac{2\pi}{5}$ rad. In the triangle ~ACF~, isosceles with ~FA=FC~, the height from ~F~ meets $[AC]$ at its midpoint ~G~. In the triangle ~AGF~, right-angled at ~G~:

   $$\cos\dfrac{\pi}{5}=\dfrac{AG}{AF}=\dfrac{x}{2}=\dfrac{1+\sqrt{5}}{4}$$

   In the triangle ~ACD~, isosceles with ~AC=AD~, the height from ~A~ meets $[CD]$ at its midpoint, so:

   $$\begin{align*} \cos\dfrac{2\pi}{5} &= \dfrac{\frac{1}{2}}{x}=\dfrac{1}{1+\sqrt{5}} \\ &= \dfrac{\sqrt{5}-1}{(\sqrt{5}+1)(\sqrt{5}-1)} \\ &= \dfrac{\sqrt{5}-1}{4} \end{align*}$$

   Finally $\dfrac{4\pi}{5}=\pi-\dfrac{\pi}{5}$, so:

   $$\cos\dfrac{4\pi}{5}=-\cos\dfrac{\pi}{5}=-\dfrac{1+\sqrt{5}}{4}$$

4. As ~J~ has coordinates $(0\,;1)$:

   $$KJ=\sqrt{\left(\dfrac{1}{2}\right)^2+1^2}=\dfrac{\sqrt{5}}{2}$$

   The point ~P~ is on $[OI)$ with ~KP=KJ~, so its ~x~-coordinate is $\dfrac{\sqrt{5}-1}{2}$. The perpendicular bisector of $[OP]$ is perpendicular to the ~x~-axis and passes through the midpoint of $[OP]$: it is the set of points with ~x~-coordinate $\dfrac{\sqrt{5}-1}{4}=\cos\dfrac{2\pi}{5}$. So it meets the unit circle at the points ~M~ and ~N~ associated with $\dfrac{2\pi}{5}$ and $-\dfrac{2\pi}{5}$. The angle at the centre between two consecutive vertices of a regular pentagon is $\dfrac{2\pi}{5}$: **~M~ and ~N~ are the two vertices next to ~I~**.

   ```figure
   fenetre: -1.3 ; 1.4 ; -1.3 ; 1.4
   taille: moyenne
   description: The unit circle, the points K, J and P, the arc with centre K from J to P, the dashed perpendicular bisector of [OP], which meets the circle at M and N, and the regular pentagon obtained.
   ---
   O = point(0, 0, etiquette="bas-gauche")
   cercle(O, 1, couleur="noir")
   segment(point(-1.15, 0, visible=faux), point(1.15, 0, visible=faux), couleur="noir")
   segment(point(0, -1.15, visible=faux), point(0, 1.15, visible=faux), couleur="noir")
   K = point(-0.5, 0, etiquette="bas")
   J = point(0, 1, etiquette="haut-droite")
   I = point(1, 0, etiquette="bas-droite")
   P = point(0.618, 0, etiquette="bas-droite")
   arc(K, rayon=1.1180, debut=-8, fin=71.43, couleur="orange", epaisseur=2)
   segment(point(0.309, -1.15, visible=faux), point(0.309, 1.15, visible=faux), couleur="rouge", trait="tirets", epaisseur=2)
   S0 = point(1, 0, visible=faux)
   S1 = point(0.309, 0.951, visible=faux)
   S2 = point(-0.809, 0.588, visible=faux)
   S3 = point(-0.809, -0.588, visible=faux)
   S4 = point(0.309, -0.951, visible=faux)
   polygone(S0, S1, S2, S3, S4, couleur="bleu", epaisseur=2)
   M = point(0.309, 0.951, etiquette="haut-droite")
   N = point(0.309, -0.951, etiquette="bas-droite")
   ```

   Construction: we plot ~K~, the midpoint of the segment joining ~O~ to the point diametrically opposite ~I~, draw the circle with centre ~K~ passing through ~J~, then the perpendicular bisector of $[OP]$. **Then, with the compasses, we mark off the length ~IM~ on the circle**, starting from ~M~, then from ~N~, to obtain the last two vertices.
