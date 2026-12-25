The idea is to translate the parchment into vectors, then to see whether the coordinates of the well disappear from the result.

1. The vector $\overrightarrow{AM}$ is $\overrightarrow{GA}$ after a right-angle turn to the right, and $\overrightarrow{BN}$ is $\overrightarrow{GB}$ after a right-angle turn to the left. Here are two examples.

   - For $G(2\,;-4)$: $\overrightarrow{GA}(-2\,;4)$ gives $\overrightarrow{AM}(4\,;2)$, so $M(4\,;2)$. And $\overrightarrow{GB}(8\,;4)$ gives $\overrightarrow{BN}(-4\,;8)$, so $N(6\,;8)$. The midpoint of $[MN]$ is $T(5\,;5)$.
   - For $G(6\,;2)$: $\overrightarrow{GA}(-6\,;-2)$ gives $\overrightarrow{AM}(-2\,;6)$, so $M(-2\,;6)$. And $\overrightarrow{GB}(4\,;-2)$ gives $\overrightarrow{BN}(2\,;4)$, so $N(12\,;4)$. The midpoint of $[MN]$ is again $T(5\,;5)$.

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

   **We conjecture that the treasure is always at $T(5\,;5)$, wherever the well was.**

2.
   a. We have $\overrightarrow{GA}(-x\,;-y)$. A right-angle turn to the right gives $\overrightarrow{AM}(-y\,;x)$, so $M(-y\,;x)$.

      We have $\overrightarrow{GB}(10-x\,;-y)$. A right-angle turn to the left gives $\overrightarrow{BN}(y\,;10-x)$, so $N(10+y\,;10-x)$. The coordinates of the midpoint of $[MN]$ are:

      $$\begin{align*} \dfrac{-y+(10+y)}{2} &= \dfrac{10}{2}=5 \\ \dfrac{x+(10-x)}{2} &= \dfrac{10}{2}=5 \end{align*}$$

      The numbers ~x~ and ~y~ have disappeared: **the treasure is at $T(5\,;5)$, wherever the well was.**

      One possible route: start at the oak, take ~50~ steps towards the pine, make a right-angle turn to the left, then take another ~50~ steps.

   b. We have $\overrightarrow{AT}(5\,;5)$, $\overrightarrow{BT}(-5\,;5)$ and $\overrightarrow{AB}(10\,;0)$, so $AT^2=BT^2=50$ and $AB^2=100$. We have $AT=BT$ and $AT^2+BT^2=AB^2$. By the converse of Pythagoras' theorem, **$ATB$ is an isosceles right-angled triangle, with its right angle at $T$**.

      Moreover, $AT=\sqrt{50}=5\sqrt{2}\approx7.07$, and one unit represents ~10~ steps. **The treasure is about ~71~ steps from the oak.**

3.
   a. At the oak, $\overrightarrow{GA}(-x\,;-y)$ gives $\overrightarrow{AM}(y\,;-x)$, so $M(y\,;-x)$. At the pine, $\overrightarrow{GB}(10-x\,;-y)$ gives $\overrightarrow{BN}(-y\,;x-10)$, so $N(10-y\,;x-10)$. The coordinates of the midpoint are:

      $$\begin{align*} \dfrac{y+(10-y)}{2} &= 5 \\ \dfrac{-x+(x-10)}{2} &= -5 \end{align*}$$

      **We always end up at the point $T'(5\,;-5)$**, the reflection of $T$ in $(AB)$. So if we are not sure about right and left, it is enough to dig in two places.

   b. This time we have $M(-y\,;x)$ and $N(10-y\,;x-10)$. The coordinates of the midpoint are:

      $$\begin{align*} \dfrac{-y+(10-y)}{2} &= 5-y \\ \dfrac{x+(x-10)}{2} &= x-5 \end{align*}$$

      The midpoint has coordinates $(5-y\,;x-5)$: it changes with the well. **No, it can no longer be found.**
