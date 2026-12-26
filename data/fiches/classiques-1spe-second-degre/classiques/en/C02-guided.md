In the 9th century, in Baghdad, the scholar Al-Khwarizmi solved the equation ~x^2+10x=39~ with the help of a diagram. He started from a square of side ~x~, with ~x>0~, and attached to it two rectangles with sides ~x~ and ~5~. The diagram is not to scale.

Source: Al-Khwarizmi, The Compendious Book on Calculation by Completion and Balancing, 9th century.

```figure
fenetre: -0.8 ; 6.8 ; -0.8 ; 6.6
taille: petite
description: A square of side x; to its right and above it, two rectangles with sides x and 5. The missing corner, at the top right, is drawn with dotted lines.
---
A = point(0, 0, visible=faux)
B = point(4, 0, visible=faux)
C = point(4, 4, visible=faux)
D = point(0, 4, visible=faux)
E = point(6.4, 0, visible=faux)
F = point(6.4, 4, visible=faux)
G = point(4, 6.4, visible=faux)
H = point(0, 6.4, visible=faux)
K = point(6.4, 6.4, visible=faux)
polygone(A, B, C, D, couleur="bleu", remplissage="bleu", opacite_fond=0.3)
polygone(B, E, F, C, couleur="orange", remplissage="orange", opacite_fond=0.3)
polygone(D, C, G, H, couleur="orange", remplissage="orange", opacite_fond=0.3)
segment(G, K, couleur="gris", trait="pointilles")
segment(K, F, couleur="gris", trait="pointilles")
texte(2, -0.45, "x")
texte(5.2, -0.45, "5")
texte(-0.45, 2, "x")
texte(-0.45, 5.2, "5")
```

1. The equation ~x^2+10x=39~.
   a. Express the shaded area in terms of ~x~. Why is it equal to ~39~?
   b. Work out the area of the missing corner, drawn with dotted lines.
   c. Deduce the area of the large square obtained by adding this corner, then the value of ~x~.
   d. Al-Khwarizmi kept only positive solutions. Use algebra to find all the real solutions of the equation.
2. Using the same method, find the positive solution of ~x^2+6x=55~. What is the other solution?
3. The general case. Let ~b~ and ~c~ be two strictly positive real numbers, and consider the equation ~x^2+bx=c~.
   a. Show that this equation is equivalent to $\left(x+\dfrac{b}{2}\right)^2=c+\dfrac{b^2}{4}$.
   b. Deduce that it has only one positive solution and express it in terms of ~b~ and ~c~.
   c. Check that this solution is equal to $\dfrac{-b+\sqrt{\Delta}}{2}$, where $\Delta$ is the discriminant of ~x^2+bx-c~.
4. Al-Khwarizmi treated equations of the type ~x^2+21=10x~ separately.
   a. Write ~x^2-10x+21~ in completed square form.
   b. Solve the equation. What is different from question 3)?
