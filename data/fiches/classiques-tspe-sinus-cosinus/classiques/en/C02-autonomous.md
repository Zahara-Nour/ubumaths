A ladder is carried flat along a corridor that turns through a right angle. The two parts of the corridor are ~2.56~ m and ~1.08~ m wide. What is the longest ladder that can go round the corner? The thickness of the ladder is ignored. The figure shows the corridor seen from above. A segment $[AB]$ rests on the two outer walls and touches the inner corner ~C~. Let ~\theta~ be the angle, in radians, between $[AB]$ and the outer wall of the ~2.56~ m wide part, with $0<\theta<\dfrac{\pi}{2}$.

```figure
fenetre: -0.6 ; 6.3 ; -0.6 ; 4.8
taille: moyenne
description: The corridor seen from above. The horizontal part is 2.56 m wide, the vertical part is 1.08 m wide. The segment [AB] has A on the outer wall of the first part and B on the outer wall of the second, and touches the inner corner C. The angle θ is at A, between [AB] and the wall.
---
W0 = point(0, 0, visible=faux)
segment(point(0, 4.7, visible=faux), W0, couleur="noir", epaisseur=3)
segment(W0, point(6, 0, visible=faux), couleur="noir", epaisseur=3)
C = point(1.08, 2.56, etiquette="haut-droite")
segment(point(1.08, 4.7, visible=faux), C, couleur="noir", epaisseur=3)
segment(C, point(6, 2.56, visible=faux), couleur="noir", epaisseur=3)
A = point(4.131, 0, etiquette="bas")
B = point(0, 3.466, etiquette="gauche")
segment(A, B, couleur="orange", epaisseur=3)
angle(B, A, W0, couleur="rouge", arcRadiusPx=26)
texte(3.144, 0.359, "θ", couleur="rouge")
vecteur(point(5.1, 0, visible=faux), point(5.1, 2.56, visible=faux), couleur="bleu")
vecteur(point(5.1, 2.56, visible=faux), point(5.1, 0, visible=faux), couleur="bleu")
texte(5.7, 1.28, "2.56 m", couleur="bleu")
vecteur(point(0, 4.4, visible=faux), point(1.08, 4.4, visible=faux), couleur="bleu")
vecteur(point(1.08, 4.4, visible=faux), point(0, 4.4, visible=faux), couleur="bleu")
texte(1.72, 4.4, "1.08 m", couleur="bleu")
```

1. Express the length ~AB~, in metres, in terms of ~\theta~. We write it $L(\theta)$.
2. Let $\theta_0$ be the angle in $\left]0\,;\dfrac{\pi}{2}\right[$ whose associated point on the unit circle has coordinates $\left(\dfrac{3}{5}\,;\dfrac{4}{5}\right)$. Prove that ~L~ reaches a minimum at $\theta_0$. Calculate this minimum.
3. During the turn, the angle ~\theta~ takes every value between ~0~ and $\dfrac{\pi}{2}$. What is the length of the longest ladder that goes round when it is held flat? Justify.
4. The ceiling is ~2.40~ m above the floor. The ladder is tilted: one end is on the floor, the other touches the ceiling. Does a ladder of ~5.50~ m go round? What is the maximum length, rounded down to the nearest centimetre?
