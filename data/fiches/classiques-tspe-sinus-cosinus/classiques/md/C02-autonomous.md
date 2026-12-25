On porte une échelle à plat dans un couloir qui tourne à angle droit. Les deux parties du couloir sont larges de ~2.56~ m et de ~1.08~ m. Quelle est la plus longue échelle qui passe le tournant ? On néglige l'épaisseur de l'échelle. La figure montre le couloir vu de dessus. Un segment $[AB]$ s'appuie sur les deux murs extérieurs et touche le coin intérieur ~C~. On note ~\theta~ l'angle, en radians, entre $[AB]$ et le mur extérieur du couloir large de ~2.56~ m, avec $0<\theta<\dfrac{\pi}{2}$.

```figure
fenetre: -0.6 ; 6.3 ; -0.6 ; 4.8
taille: moyenne
description: Le couloir vu de dessus. La partie horizontale est large de 2.56 m, la partie verticale de 1.08 m. Le segment [AB] a son extrémité A sur le mur extérieur de la première partie, B sur celui de la seconde, et touche le coin intérieur C. L'angle θ est en A, entre [AB] et le mur.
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

1. Exprimer la longueur ~AB~, en mètres, en fonction de ~\theta~. On la note $L(\theta)$.
2. Soit $\theta_0$ l'angle de $\left]0\,;\dfrac{\pi}{2}\right[$ dont le point image sur le cercle trigonométrique a pour coordonnées $\left(\dfrac{3}{5}\,;\dfrac{4}{5}\right)$. Démontrer que ~L~ atteint un minimum en $\theta_0$. Calculer ce minimum.
3. Pendant le tournant, l'angle ~\theta~ prend toutes les valeurs entre ~0~ et $\dfrac{\pi}{2}$. Quelle est la longueur de la plus longue échelle qui passe, tenue à plat ? Justifier.
4. Le plafond est à ~2.40~ m du sol. On incline l'échelle : une extrémité est au sol, l'autre touche le plafond. Une échelle de ~5.50~ m passe-t-elle ? Quelle est la longueur maximale, au centimètre près par défaut ?
