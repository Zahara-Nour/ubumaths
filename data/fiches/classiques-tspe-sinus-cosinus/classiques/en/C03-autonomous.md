The mathematician Regiomontanus set this problem in the 15th century. A painting ~3~ m high hangs on a wall. Its lower edge ~A~ is ~1~ m above eye level, its upper edge ~B~ is ~4~ m above. The eye ~O~ is at a distance ~x~ from the wall, in metres, with ~x>0~. The point ~H~ is the foot of the perpendicular from ~O~ to the wall. Let ~\theta~ be the angle $\widehat{AOB}$, in radians. From very close or from very far away, the painting is hard to see. Where should you stand to make the angle ~\theta~ as large as possible?

```figure
fenetre: -1 ; 5.6 ; -0.8 ; 4.8
taille: moyenne
description: Side view. On the vertical wall, from bottom to top: H at eye level, A 1 m higher, B 3 m above A. The painting is the segment [AB]. The eye O is at the distance x from the wall, level with H. The angle θ is the angle AOB.
---
segment(point(0, -0.6, visible=faux), point(0, 4.7, visible=faux), couleur="noir", epaisseur=2)
H = point(0, 0, etiquette="bas-gauche")
A = point(0, 1, etiquette="gauche")
B = point(0, 4, etiquette="gauche")
O = point(5, 0, etiquette="droite")
segment(A, B, couleur="bleu", epaisseur=5)
segment(H, O, couleur="noir", trait="tirets")
segment(O, A, couleur="orange", epaisseur=2)
segment(O, B, couleur="orange", epaisseur=2)
angle(O, H, A, marque="carre", couleur="noir", arcRadiusPx=10)
angle(B, O, A, couleur="rouge", arcRadiusPx=34)
texte(3.776, 0.57, "θ", couleur="rouge")
texte(-0.5, 2.5, "3 m", couleur="bleu")
texte(-0.5, 0.5, "1 m")
texte(2.5, -0.32, "x")
```

1. Recall that the area of the triangle ~OAB~ is equal to $\dfrac{1}{2}\times OA\times OB\times\sin\theta$. Express $\sin\theta$ in terms of ~x~.
2. How far from the wall should you stand? Give the exact value of $\sin\theta$ at this distance, then ~\theta~ in degrees, to one decimal place.
3. The edges of the painting are now ~a~ and ~b~ metres above eye level, with ~0<a<b~. Express in terms of ~a~ and ~b~ the best distance, then the value of $\sin\theta$ at this distance.
4. In rugby, a try is scored outside the posts, ~10~ m from the nearer one. The posts are ~5.6~ m apart. The kicker moves back from the point where the try was scored, at right angles to the line of the posts. How far back should the kicker go to see the gap between the posts at the largest angle? Give this angle in degrees, to one decimal place.
