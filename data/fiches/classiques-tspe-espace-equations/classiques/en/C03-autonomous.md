In 1525, the painter Albrecht Dürer published a treatise on geometry for artists. An engraving in it shows a frame and a stretched thread, used to draw an object in perspective.

The unit is the decimetre and the coordinate system is orthonormal. The eye is at the origin $O(0\,;0\,;0)$. The window, or picture plane, is the plane ~P~ with equation ~y=2~. The **image** of a point $M(x\,;y\,;z)$, with ~y>2~, is the point $M'$ where the line $(OM)$ passes through the window.

```figure
fenetre: -0.6 ; 7.1 ; -3 ; 1.5
taille: grande
description: On the left, the eye O. In the middle, the window P, a vertical square. On the right, behind the window, a cube. The line joining O to a vertex M of the cube passes through the window at M'.
---
segment(point(3.922, -2.46, visible=faux), point(4.982, -2.984, visible=faux), couleur="bleu", epaisseur=2)
segment(point(5.618, -2.133, visible=faux), point(6.678, -2.657, visible=faux), couleur="bleu", trait="tirets")
segment(point(4.982, -2.984, visible=faux), point(4.982, -1.082, visible=faux), couleur="bleu", epaisseur=2)
segment(point(6.678, -2.657, visible=faux), point(6.678, -0.755, visible=faux), couleur="bleu", epaisseur=2)
segment(point(4.982, -1.082, visible=faux), point(3.922, -0.558, visible=faux), couleur="bleu", epaisseur=2)
segment(point(6.678, -0.755, visible=faux), point(5.618, -0.231, visible=faux), couleur="bleu", epaisseur=2)
segment(point(3.922, -0.558, visible=faux), point(3.922, -2.46, visible=faux), couleur="bleu", epaisseur=2)
segment(point(5.618, -0.231, visible=faux), point(5.618, -2.133, visible=faux), couleur="bleu", trait="tirets")
segment(point(3.922, -2.46, visible=faux), point(5.618, -2.133, visible=faux), couleur="bleu", trait="tirets")
segment(point(4.982, -2.984, visible=faux), point(6.678, -2.657, visible=faux), couleur="bleu", epaisseur=2)
segment(point(4.982, -1.082, visible=faux), point(6.678, -0.755, visible=faux), couleur="bleu", epaisseur=2)
segment(point(3.922, -0.558, visible=faux), point(5.618, -0.231, visible=faux), couleur="bleu", epaisseur=2)
polygone(point(1.325, -1.486, visible=faux), point(2.809, -2.22, visible=faux), point(2.809, 0.443, visible=faux), point(1.325, 1.177, visible=faux), couleur="noir", remplissage="jaune", opacite_fond=0.25, epaisseur=2)
O = point(0, 0, etiquette="haut-gauche")
M' = point(1.961, -0.279, etiquette="haut-droite")
M = point(3.922, -0.558, etiquette="haut")
segment(O, M', couleur="orange", epaisseur=2)
segment(M', M, couleur="orange", epaisseur=2)
texte(1.575, 0.777, "P")
```

On the window, $M'$ is located by its coordinates $(X\,;Z)$: its first and third coordinates in space.

1. Express ~X~ and ~Z~ in terms of ~x~, ~y~ and ~z~. Under what condition do two points have the same image?
2. The front face of a cube has vertices $A(1\,;4\,;-3)$, $B(3\,;4\,;-3)$, $C(3\,;4\,;-1)$ and $D(1\,;4\,;-1)$. The vertices of the back face are $A_1$, $B_1$, $C_1$ and $D_1$: they have the same first and third coordinates, but ~y=6~. Draw this cube as the eye sees it on the window, with ~4~ cm for one unit and the hidden edges dashed.
3. A line passes through $M(x\,;y\,;z)$ and has direction vector $\vec{w}\begin{pmatrix}a\\b\\c\end{pmatrix}$, with ~b>0~. Show that the image of a point that moves away forwards along this line, without limit, tends to a point of the window that depends only on $\vec{w}$: the **vanishing point** of this direction. Where are the vanishing points of horizontal lines? What happens if ~b=0~?
4. Find the vanishing point ~F~ of the edges perpendicular to the window, then the vanishing points $V_1$ and $V_2$ of the diagonals $(DC_1)$ and $(CD_1)$ of the top face. A picture is painted according to these rules. How do these points tell you where to place your eye to look at it?
