When a bicycle moves forward, what path does a point on the tyre follow? It is neither a straight line nor a circle: it is a curve called a **cycloid**.

A wheel of radius ~1~ rolls to the right along the ~x~-axis of a coordinate grid with origin ~O~ and the same unit on both axes. Let ~C~ be its centre and ~M~ a fixed point on its rim. At the start, ~M~ touches the ground at ~O~. Let ~a~ be the angle, in degrees, through which the wheel has turned since the start. It turns clockwise.

**Rolling without slipping.** As it turns, the wheel unrolls its rim along the ground, like a ribbon. So the distance covered on the ground is equal to the length of the unrolled arc. *Examples.* One full turn unrolls the whole circle: the wheel moves forward by $2\pi$. A quarter turn moves it forward by $\dfrac{2\pi}{4}=\dfrac{\pi}{2}\approx1.57$. In general, the length of the arc is proportional to the angle. For an angle ~a~, the wheel moves forward by $2\pi\times\dfrac{a}{360}=\dfrac{\pi a}{180}$. The centre always stays directly above the point of contact with the ground.

**Describing a curve with two functions.** For each angle ~a~, the point ~M~ has an ~x~-coordinate $x(a)$ and a ~y~-coordinate $y(a)$. These are two functions of the same variable ~a~. The curve consists of all the points $M(x(a)\,;y(a))$. The number ~a~ is used to work out the position, but we cannot read it on the axes. *Example, with another curve.* We choose ~x=2a~ and ~y=a+1~. For ~a=0~, ~a=1~ and ~a=2~, we get the points $(0\,;1)$, $(2\,;2)$ and $(4\,;3)$. They lie on a straight line.

1. The formulas. In the figure, ~0<a<90~. The point ~I~ is the point of contact with the ground. The point ~H~ is on the segment $[CI]$, and the triangle ~CHM~ is right-angled at ~H~. The unrolled arc and the distance covered are drawn as thick orange lines.

   ```figure
   fenetre: -0.5 ; 2.4 ; -0.35 ; 2.25
   taille: grande
   axes: oui
   graduations: non
   description: A wheel standing on the x-axis, its centre C, the contact point I and a point M on the rim, at the bottom left. The triangle CHM is right-angled at H, on the segment CI; the angle at C is labelled a. The arc from M to I and the segment from O to I have the same colour.
   ---
   C = point(\pi/3, 1, couleur="noir", etiquette="haut-droite")
   I = point(\pi/3, 0, couleur="noir", etiquette="bas")
   M = point(\pi/3 - sin(60), 1 - cos(60), couleur="rouge", etiquette="gauche")
   H = point(\pi/3, 1 - cos(60), couleur="noir", etiquette="droite")
   cercle(C, rayon=1, couleur="bleu", epaisseur=2)
   segment(C, I, couleur="noir")
   segment(C, M, couleur="noir")
   segment(M, H, couleur="noir", trait="pointilles")
   angle(M, H, C, marque="carre", couleur="noir")
   angle(M, C, I, couleur="noir")
   texte(0.9, 0.75, "a", couleur="noir")
   arc(M, C, I, couleur="orange", epaisseur=4)
   segment(point(0, 0, visible=faux), I, couleur="orange", epaisseur=4)
   ```

   a. Give the coordinates of ~C~ for any angle ~a~. Deduce, without trigonometry, the coordinates of ~M~ for ~a=0~, ~a=90~ and ~a=180~.
   b. Suppose that ~0<a<90~. Express $x(a)$ and $y(a)$ in terms of ~a~, $\sin a$ and $\cos a$.
   c. Suppose that ~90<a<180~. Express $x(a)$ and $y(a)$ in terms of ~a~, $\sin(180-a)$ and $\cos(180-a)$.
2. A whole arch.
   a. Remember that $\sin30^\circ=\cos60^\circ=\dfrac{1}{2}$ and $\cos30^\circ=\sin60^\circ=\dfrac{\sqrt{3}}{2}$. Work out the exact coordinates of ~M~ for ~a=30~, ~a=60~, ~a=120~ and ~a=150~. Round them to two decimal places.
   b. If we play the film of the motion backwards, we see the same arch. So we assume that it is symmetrical about the vertical line through $(\pi\,;0)$. The positions for ~a~ and for ~360-a~ have the same ~y~-coordinate, and their ~x~-coordinates add up to $2\pi$. Plot the thirteen positions of ~M~, every $30^\circ$, then draw the arch (scale: ~2~ cm for one unit).
3. Length and area of an arch.

   **A new tool: all angles.** Sine and cosine also exist for an angle greater than $90^\circ$: they are defined in Year 12, and Python knows them. *Example.* The sine of $180^\circ$ is ~0~ and its cosine is ~-1~. We assume that, with them, the formulas in question 1) b) are true for all angles.

   **In Python.** The functions `sin` and `cos` do not expect degrees. They expect the length of the arc on a circle of radius ~1~, that is, $\dfrac{\pi a}{180}$. The function `radians` works out this number. *Example.* `radians(180)` is about ~3.14~, and `sin(radians(30))` is about ~0.5~.

   **The method.** We divide the turn into ~n~ equal angles and join the positions of ~M~ with line segments. When the angle goes from ~a~ to ~b~, we add the length of the segment and the area of the trapezium between this segment and the ground. This trapezium has two vertical sides, of lengths $y(a)$ and $y(b)$. Its area is its width multiplied by the mean of these two lengths. At the start and at the end of the arch, it is a triangle, but the same calculation works.

   a. Write a function `arche(n)` that displays the total length, then the total area (`arche` means arch). Run it for ~n=12~, ~n=100~ and ~n=1000~.
   b. Compare the length with the diameter of the wheel, and the area with that of the disc. What conjectures can you make?
   c. A bicycle wheel has a radius of ~35~ cm: all the lengths are multiplied by ~35~. We assume that the conjecture about the length is true. The bicycle moves forward by ~10~ km. How far does a point on the tyre travel?
4. The train that goes backwards. A train wheel of radius ~1~ rolls without slipping along a rail. It has an edge, called a flange, that goes lower than the rail. Let ~N~ be a point on this flange, on the ray $[CM)$, at distance ~1.2~ from ~C~.
   a. Give the coordinates of ~N~ at the start, then express its coordinates in terms of ~a~ when ~0<a<90~.
   b. Study the positions of ~N~ for ~a=0~, ~a=30~ and ~a=60~. Explain the sentence: "In a train moving forward, there are always points going backwards."
