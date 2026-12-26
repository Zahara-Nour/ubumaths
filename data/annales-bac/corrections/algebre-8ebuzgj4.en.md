1. The ~x~-coordinate lies between ~1~ and ~4~, the ~y~-coordinate between ~5~ and ~6~: the set is the inside of a rectangle. The horizontal sides are included (~5<=y<=6~), without their endpoints; the vertical sides, dashed, are excluded (~1<x<4~).

   ```figure
   fenetre: -1 ; 6 ; -1 ; 7
   axes: oui
   grille: 1
   description: Rectangle with x between 1 and 4 and y between 5 and 6, vertical sides dashed.
   ---
   A = point(1, 5, visible=faux)
   B = point(4, 5, visible=faux)
   C = point(4, 6, visible=faux)
   D = point(1, 6, visible=faux)
   polygone(A, B, C, D, remplissage="bleu", couleur="bleu", trait="tirets", opacite_fond=0.2)
   segment(A, B, couleur="bleu")
   segment(D, C, couleur="bleu")
   ```
2. First solve the two double inequalities.

   $$\begin{align*}1\leqslant 2x+1\leqslant 4 &\iff 0\leqslant 2x\leqslant 3\\
   &\iff 0\leqslant x\leqslant \dfrac{3}{2}\end{align*}$$

   For ~y~, divide by ~-5~, which is negative: the inequalities are reversed.

   $$\begin{align*}5<2-5y<6 &\iff 3<-5y<4\\
   &\iff -\dfrac{4}{5}<y<-\dfrac{3}{5}\end{align*}$$

   The set is again the inside of a rectangle. This time, the vertical sides are included, without their endpoints, and the horizontal sides, dashed, are excluded.

   ```figure
   fenetre: -0.6 ; 2 ; -1.2 ; 0.6
   axes: oui
   grille: 0.2
   graduations: 1
   description: Rectangle with x between 0 and 1.5 and y between -0.8 and -0.6, horizontal sides dashed.
   ---
   A = point(0, -0.8, visible=faux)
   B = point(1.5, -0.8, visible=faux)
   C = point(1.5, -0.6, visible=faux)
   D = point(0, -0.6, visible=faux)
   polygone(A, B, C, D, remplissage="bleu", couleur="bleu", trait="tirets", opacite_fond=0.2)
   segment(A, D, couleur="bleu")
   segment(B, C, couleur="bleu")
   ```
