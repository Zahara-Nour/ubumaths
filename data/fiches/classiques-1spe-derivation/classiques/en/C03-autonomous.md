In a coordinate system with perpendicular axes, equal units and origin ~O~, consider the hyperbola which is the curve of the function ~f~ defined on $]0\,;+\infty[$ by ~f(x)=1/x~. Each tangent to this curve forms a right-angled triangle with the axes. Which of these triangles has the largest area?

```figure
fenetre: -0.5 ; 5 ; -0.5 ; 5
axes: oui
taille: moyenne
description: One branch of a hyperbola and two of its tangents. Each tangent forms a right-angled triangle with the two axes; one is tall and narrow, the other is low and wide.
---
O = point(0, 0, etiquette="bas-gauche")
pour i de 0 a 40:
    P[i] = point(0.2 + 4.8*(i/40)^2, 1/(0.2 + 4.8*(i/40)^2), visible=faux)
pour i de 0 a 39:
    segment(P[i], P[i+1], couleur="bleu", epaisseur=2)
A1 = point(1, 0, visible=faux)
B1 = point(0, 4, visible=faux)
polygone(O, A1, B1, couleur="orange", remplissage="orange", opacite_fond=0.25)
A = point(4, 0, etiquette="bas")
B = point(0, 1, etiquette="gauche")
polygone(O, A, B, couleur="vert", remplissage="vert", opacite_fond=0.25)
M1 = point(0.5, 2, etiquette="aucune")
M = point(2, 0.5, etiquette="haut-droite")
```

Let ~a>0~. Let ~M~ be the point of the curve with ~x~-coordinate ~a~. The tangent at ~M~ crosses the ~x~-axis at ~A~ and the ~y~-axis at ~B~.

1. Find the coordinates of ~A~ and ~B~ in terms of ~a~, then answer the question above. What does this result become for the curve with equation $y=\dfrac{k}{x}$, where ~x>0~ and ~k>0~?
2. What is the position of the point ~M~ on the segment $[AB]$? Deduce a way of drawing the tangent at ~M~ with a ruler, without calculating a gradient.
3. Prove that the curve of ~f~ is above each of its tangents.
4. For which value of ~a~ is the segment $[AB]$ shortest? What is its length then? You may expand $4\left(a-\dfrac{1}{a}\right)^2+8$.
