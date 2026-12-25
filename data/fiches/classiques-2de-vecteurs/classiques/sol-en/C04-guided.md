The idea is to translate the parchment into vectors, then to see whether the coordinates of the well disappear from the result.

1.
   a. We have **$\overrightarrow{GA}(-2\,;4)$**. After a right-angle turn to the right, $(a\,;b)$ becomes $(b\,;-a)$, so **$\overrightarrow{AM}(4\,;2)$**. Since $A$ is the origin, **$M(4\,;2)$**.
   b. We have **$\overrightarrow{GB}(8\,;4)$**. After a right-angle turn to the left, $(a\,;b)$ becomes $(-b\,;a)$, so **$\overrightarrow{BN}(-4\,;8)$**. We add these coordinates to those of $B$: $N(10-4\,;0+8)$, that is **$N(6\,;8)$**.
   c. $T$ is the midpoint of $[MN]$: $T\left(\dfrac{4+6}{2}\,;\dfrac{2+8}{2}\right)$, that is **$T(5\,;5)$**.

      ```figure
      fenetre: -2 ; 12 ; -5 ; 9
      taille: moyenne
      axes: oui
      grille: 1
      graduations: 2
      description: The well G(2 ; -4), the oak A, the pine B. The vectors GA and GB are blue. The vectors AM and BN, in orange, are perpendicular to them, with M(4 ; 2) and N(6 ; 8). The treasure T(5 ; 5), in red, is the midpoint of MN.
      ---
      segment(point(4, 2, visible=faux), point(6, 8, visible=faux), couleur="gris", trait="tirets")
      angle(point(2, -4, visible=faux), point(0, 0, visible=faux), point(4, 2, visible=faux), marque="carre", couleur="gris")
      angle(point(2, -4, visible=faux), point(10, 0, visible=faux), point(6, 8, visible=faux), marque="carre", couleur="gris")
      vecteur(point(2, -4, visible=faux), point(0, 0, visible=faux), couleur="bleu", epaisseur=2)
      vecteur(point(2, -4, visible=faux), point(10, 0, visible=faux), couleur="bleu", epaisseur=2)
      vecteur(point(0, 0, visible=faux), point(4, 2, visible=faux), couleur="orange", epaisseur=2)
      vecteur(point(10, 0, visible=faux), point(6, 8, visible=faux), couleur="orange", epaisseur=2)
      A = point(0, 0, couleur="noir", etiquette="haut-gauche")
      B = point(10, 0, couleur="noir", etiquette="haut-droite")
      G = point(2, -4, couleur="bleu", etiquette="bas")
      M = point(4, 2, couleur="noir", etiquette="droite")
      N = point(6, 8, couleur="noir", etiquette="haut")
      T = point(5, 5, couleur="rouge", etiquette="gauche")
      ```

2. We have $\overrightarrow{GA}(-6\,;-2)$, so $\overrightarrow{AM}(-2\,;6)$ and **$M(-2\,;6)$**. We have $\overrightarrow{GB}(4\,;-2)$, so $\overrightarrow{BN}(2\,;4)$ and **$N(12\,;4)$**.

   The midpoint of $[MN]$ is $T\left(\dfrac{-2+12}{2}\,;\dfrac{6+4}{2}\right)$, that is **$T(5\,;5)$**. The well has changed, and so have the stakes, but **the treasure is in the same place**.

3.
   a. We have $\overrightarrow{GA}(-x\,;-y)$. A right-angle turn to the right gives $(b\,;-a)$ with $a=-x$ and $b=-y$. So $\overrightarrow{AM}(-y\,;x)$, and **$M(-y\,;x)$**.
   b. We have $\overrightarrow{GB}(10-x\,;-y)$. A right-angle turn to the left gives $(-b\,;a)$ with $a=10-x$ and $b=-y$. So $\overrightarrow{BN}(y\,;10-x)$, and **$N(10+y\,;10-x)$**.
   c. We work out the coordinates of the midpoint of $[MN]$:

      $$\begin{align*} \dfrac{-y+(10+y)}{2} &= \dfrac{10}{2}=5 \\ \dfrac{x+(10-x)}{2} &= \dfrac{10}{2}=5 \end{align*}$$

      The numbers ~x~ and ~y~ have disappeared: **the treasure is at $T(5\,;5)$, wherever the well was**. The well is not needed at all.

      One possible route: start at the oak, take ~50~ steps towards the pine, make a right-angle turn to the left, then take another ~50~ steps.

4.
   a. We have $\overrightarrow{AT}(5\,;5)$, $\overrightarrow{BT}(-5\,;5)$ and $\overrightarrow{AB}(10\,;0)$. So **$AT^2=25+25=50$, $BT^2=50$ and $AB^2=100$**.

      First, $AT=BT$. Next, $AT^2+BT^2=100=AB^2$: by the converse of Pythagoras' theorem, the triangle has a right angle at $T$. **$ATB$ is an isosceles right-angled triangle, with its right angle at $T$.**

   b. $AT=\sqrt{50}=5\sqrt{2}\approx7.07$. One unit represents ~10~ steps. **The treasure is about ~71~ steps from the oak.**

5.
   a. At the oak, we turn left: $\overrightarrow{GA}(-x\,;-y)$ gives $\overrightarrow{AM}(y\,;-x)$, so **$M(y\,;-x)$**. At the pine, we turn right: $\overrightarrow{GB}(10-x\,;-y)$ gives $\overrightarrow{BN}(-y\,;x-10)$, so **$N(10-y\,;x-10)$**.

      $$\begin{align*} \dfrac{y+(10-y)}{2} &= 5 \\ \dfrac{-x+(x-10)}{2} &= -5 \end{align*}$$

      **We get $T'(5\,;-5)$, which does not depend on the well.** It is the reflection of $T$ in the line $(AB)$.

   b. This time we have $M(-y\,;x)$, as in question 3), and $N(10-y\,;x-10)$, as in question a). The midpoint of $[MN]$ has coordinates:

      $$\begin{align*} \dfrac{-y+(10-y)}{2} &= 5-y \\ \dfrac{x+(x-10)}{2} &= x-5 \end{align*}$$

      **The midpoint is the point with coordinates $(5-y\,;x-5)$: it depends on the well. Without the well, it cannot be found.**

   c. The treasure is at $T(5\,;5)$ or at $T'(5\,;-5)$. **We must dig in two places, at most.**
