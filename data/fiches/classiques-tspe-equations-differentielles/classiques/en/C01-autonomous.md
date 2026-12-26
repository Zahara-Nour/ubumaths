Around 1638, Florimond de Beaune sent Descartes some “backwards” problems: finding a curve when its tangents are known. In 1684, Leibniz published a solution to one of them. Here are two problems of this kind.

For the first one, ~f~ is a differentiable function on $\mathbb{R}$ that takes strictly positive values. Let ~M~ be the point of its curve with horizontal coordinate ~a~. Let ~H~ be the foot of the perpendicular from ~M~ to the horizontal axis, and ~T~ the point where the tangent at ~M~ crosses this axis. The figure shows a case where ~f~ is increasing.

```figure
fenetre: -1.9 ; 3.6 ; -0.8 ; 4.4
taille: moyenne
description: An increasing curve above the horizontal axis. The tangent at a point M of the curve crosses the horizontal axis at T. H is the projection of M onto this axis, to the right of T. The segment TH is in orange.
---
vecteur(point(-1.8, 0, visible=faux), point(3.5, 0, visible=faux), couleur="gris")
vecteur(point(0, -0.5, visible=faux), point(0, 4.3, visible=faux), couleur="gris")
pour i de 0 a 40:
    P[i] = point(-1.8 + 4.6*(i/40), 2.71828^(-0.9 + 2.3*(i/40)), visible=faux)
pour i de 0 a 39:
    segment(P[i], P[i+1], couleur="bleu", epaisseur=2)
segment(point(-0.8, -0.4451, visible=faux), point(2.7, 3.4494, visible=faux), couleur="noir")
T = point(-0.4, 0, etiquette="bas", couleur="noir")
H = point(1.6, 0, etiquette="bas", couleur="noir")
M = point(1.6, 2.2255, etiquette="haut-gauche", couleur="noir")
segment(M, H, couleur="gris", trait="pointilles")
segment(T, H, couleur="orange", epaisseur=3)
```


1. Assume that $f'(x)>0$ for every real number ~x~. Determine all the functions ~f~ such that ~TH=2~ for every point ~M~ of the curve, then the one that satisfies ~f(0)=1~. Deduce a way of drawing the tangents to the curve with a ruler, without calculating a derivative.
2. Assume now that $f'(x)<0$ for every real number ~x~. Determine all the functions ~f~ such that ~TH=2~ for every point ~M~ of the curve.
3. The second problem. We look for the functions ~g~, differentiable on $\mathbb{R}$, whose curve has the following property: at every point with coordinates $(x\,;y)$, the gradient of the tangent is equal to half of ~x-y~. Check that the function $x\mapsto x-2$ is suitable, then determine all the functions ~g~ and the one whose curve passes through the origin.
4. Study the variations of this last function. Compare its curve with the line with equation ~y=x-2~ as ~x~ tends to $+\infty$, then draw both.
