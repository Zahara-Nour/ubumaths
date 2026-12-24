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

1. The golden ratio.
   a. Suppose that ~x<2~. Write down the length and the width of the remaining rectangle, then explain why the starting rectangle is golden if and only if $\dfrac{x}{1}=\dfrac{1}{x-1}$.
   b. Show that this equality is equivalent to ~x^2-x-1=0~.
   c. Solve this equation. Deduce the only possible value of ~x~, then check that ~x<2~.
   d. What happens if ~x>=2~?
2. Let $\phi$ be the value found in question 1) c): it is the **golden ratio**. Answer without a calculator, using only the equality $\phi^2-\phi-1=0$.
   a. Show that $\phi^2=\phi+1$ and that $\dfrac{1}{\phi}=\phi-1$.
   b. Write $\phi^3$, then $\phi^4$, in the form $a\phi+b$, where ~a~ and ~b~ are integers.
3. A construction. Let ~ABCD~ be a square of side ~1~ and ~M~ the midpoint of $[AB]$. The circle with centre ~M~ passing through ~C~ meets the ray $[MB)$ at ~E~.
   a. Draw a diagram.
   b. Work out ~MC~.
   c. Show that $AE=\phi$. How can the construction of a golden rectangle be completed?
4. When a sheet of A4 paper is folded in half across its length, the result is a sheet of the same shape. Take its width as the unit and let ~x~ be its length.
   a. Explain why $\dfrac{x}{1}=\dfrac{1}{\frac{x}{2}}$.
   b. Deduce ~x~. Is a sheet of A4 paper a golden rectangle?
