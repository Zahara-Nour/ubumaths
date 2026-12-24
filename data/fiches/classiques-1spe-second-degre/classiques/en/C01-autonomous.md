A square of side ~1~ is cut off a rectangle of length ~x~ and width ~1~, with ~x>1~. The rectangle is called a **golden rectangle** if the remaining rectangle has the same shape, that is, the same ratio of length to width.

```figure
fenetre: -0.25 ; 1.85 ; -0.25 ; 1.2
taille: petite
description: A rectangle of length x and width 1, divided into a square of side 1 and a smaller rectangle.
---
A = point(0, 0, visible=faux)
B = point(1, 0, visible=faux)
C = point(1, 1, visible=faux)
D = point(0, 1, visible=faux)
E = point(1.618, 0, visible=faux)
F = point(1.618, 1, visible=faux)
polygone(A, B, C, D, couleur="bleu", remplissage="bleu", opacite_fond=0.3)
polygone(B, E, F, C, couleur="orange", remplissage="orange", opacite_fond=0.3)
texte(0.809, -0.12, "x")
texte(-0.1, 0.5, "1")
texte(0.5, 1.1, "1")
```

1. Show that there is only one value of ~x~ for which the rectangle is golden. Call it $\phi$: give its exact value, then its value to 3 decimal places.
2. Without a calculator, write $\dfrac{1}{\phi}$, $\phi^3$ and $\phi^4$ in the form $a\phi+b$, where ~a~ and ~b~ are integers.
3. Let ~ABCD~ be a square of side ~1~ and ~M~ the midpoint of $[AB]$. The circle with centre ~M~ passing through ~C~ meets the ray $[MB)$ at ~E~. Show that this diagram can be used to construct a golden rectangle.
4. When a sheet of A4 paper is folded in half across its length, the result is a sheet of the same shape. Is it a golden rectangle?
