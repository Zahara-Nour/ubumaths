The mathematician Regiomontanus set this problem in the 15th century. A painting ~3~ m high hangs on a wall. Its lower edge ~A~ is ~1~ m above eye level, its upper edge ~B~ is ~4~ m above. The eye ~O~ is at a distance ~x~ from the wall, in metres, with ~x>0~. The point ~H~ is the foot of the perpendicular from ~O~ to the wall. Let ~\theta~ be the angle $\widehat{AOB}$, in radians. From very close or from very far away, the painting is hard to see. Where should you stand to make the angle ~\theta~ as large as possible?

```figure
fenetre: -1 ; 5.6 ; -0.8 ; 4.8
taille: moyenne
description: Side view. On the vertical wall, from bottom to top: H at eye level, A 1 m higher, B 3 m above A. The painting is the segment [AB]. The eye O is at the distance x from the wall, level with H. The angle θ is the angle AOB.
---
segment(point(0, -0.6, visible=faux), point(0, 4.7, visible=faux), couleur="noir", epaisseur=2)
H = point(0, 0, etiquette="bas-gauche")
A = point(0, 1, etiquette="gauche")
B = point(0, 4, etiquette="gauche")
O = point(5, 0, etiquette="droite")
segment(A, B, couleur="bleu", epaisseur=5)
segment(H, O, couleur="noir", trait="tirets")
segment(O, A, couleur="orange", epaisseur=2)
segment(O, B, couleur="orange", epaisseur=2)
angle(O, H, A, marque="carre", couleur="noir", arcRadiusPx=10)
angle(B, O, A, couleur="rouge", arcRadiusPx=34)
texte(3.776, 0.57, "θ", couleur="rouge")
texte(-0.5, 2.5, "3 m", couleur="bleu")
texte(-0.5, 0.5, "1 m")
texte(2.5, -0.32, "x")
```

1. The sine of the angle.
   a. Express ~OA~ and ~OB~ in terms of ~x~. Explain why $0<\theta<\dfrac{\pi}{2}$.
   b. Let ~K~ be the foot of the height from ~B~ in the triangle ~OAB~. Express ~BK~ in terms of ~OB~ and ~\theta~. Deduce that the area of the triangle ~OAB~ is $\dfrac{1}{2}\times OA\times OB\times\sin\theta$.
   c. Calculate this area in another way, using the height from ~O~. Deduce that:

      $$\sin\theta=\dfrac{3x}{\sqrt{x^2+1}\,\sqrt{x^2+16}}$$

2. A simpler function.
   a. Explain why ~\theta~ is greatest exactly when $\sin^2\theta$ is greatest.
   b. Show that $\sin^2\theta=\dfrac{9}{f(x)}$, with $f(x)=x^2+17+\dfrac{16}{x^2}$.
3. The best place.
   a. Show that $f'(x)=\dfrac{2(x-2)(x+2)(x^2+4)}{x^3}$. Draw up the table of variations of ~f~ on $]0\,;+\infty[$, without the limits.
   b. How far from the wall should you stand? Give the exact value of $\sin\theta$, then ~\theta~ in degrees, to one decimal place.
   c. Compare the angles obtained at ~1~ m and at ~4~ m from the wall.
4. A hidden circle. Use the coordinate system with origin ~H~, perpendicular axes and a unit of ~1~ m: the line $(HO)$ is the ~x~-axis and the wall is the ~y~-axis. Let $I(2\,;2.5)$.
   a. Show that the circle with centre ~I~ and radius ~2.5~ passes through ~A~ and ~B~.
   b. Show that this circle has only one point in common with the ~x~-axis. What does this point represent?
5. The general case. The edges of the painting are now ~a~ and ~b~ metres above eye level, with ~0<a<b~. We accept that the same calculation gives:

   $$\sin^2\theta=\dfrac{(b-a)^2}{F(x)}$$

   with $F(x)=x^2+a^2+b^2+\dfrac{a^2b^2}{x^2}$.
   a. Show that the best distance is $\sqrt{ab}$, and that $\sin\theta=\dfrac{b-a}{b+a}$ at this distance.
   b. In rugby, a try is scored outside the posts, ~10~ m from the nearer one. The posts are ~5.6~ m apart. The kicker moves back from the point where the try was scored, at right angles to the line of the posts. How far back should the kicker go to see the gap between the posts at the largest angle? Give this angle in degrees, to one decimal place.
