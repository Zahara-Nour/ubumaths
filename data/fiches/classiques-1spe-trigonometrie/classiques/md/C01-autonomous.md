Au IIIe siècle av. J.-C., Ératosthène calcule le tour de la Terre. À midi, le jour du solstice d'été, le Soleil est à la verticale de Syène. Au même moment, à Alexandrie, ses rayons font avec la verticale un angle $\alpha$ égal à $\dfrac{1}{50}$ de tour. On suppose que les rayons du Soleil sont parallèles, que la Terre est une sphère de centre ~O~ et de rayon ~R~, et que Syène ~S~ et Alexandrie ~A~ sont sur un même méridien, à ~5000~ stades l'une de l'autre. Sur la figure, l'angle $\alpha$ est exagéré.

Source : Cléomède, Théorie élémentaire, livre I, qui rapporte la méthode d'Ératosthène.

```figure
fenetre: -5.8 ; 4 ; -0.7 ; 6.8
taille: moyenne
description: Coupe d'une partie de la Terre, de centre O. Les rayons du Soleil sont parallèles ; l'un d'eux arrive en S en suivant la droite (OS). En A, le rayon et la droite (OA) prolongée forment l'angle α.
---
arc(point(0, 0, visible=faux), rayon=4, debut=25, fin=155, couleur="bleu", epaisseur=2)
O = point(0, 0, etiquette="bas")
S = point(0, 4, etiquette="bas-droite")
A = point(-2.294, 3.277, etiquette="aucune")
texte(-2.42, 2.62, "A")
V = point(-3.327, 4.751, visible=faux)
segment(O, V, couleur="noir", trait="tirets")
segment(O, S, couleur="noir", trait="tirets")
R0 = point(-2.294, 6.6, visible=faux)
segment(R0, point(-2.294, 3.277, visible=faux), couleur="orange", epaisseur=2)
F0 = point(-2.294, 5.7, visible=faux)
segment(F0, point(-2.424, 6, visible=faux), couleur="orange")
segment(F0, point(-2.164, 6, visible=faux), couleur="orange")
R1 = point(-1.147, 6.6, visible=faux)
segment(R1, point(-1.147, 3.832, visible=faux), couleur="orange", epaisseur=2)
F1 = point(-1.147, 5.7, visible=faux)
segment(F1, point(-1.277, 6, visible=faux), couleur="orange")
segment(F1, point(-1.017, 6, visible=faux), couleur="orange")
R2 = point(0, 6.6, visible=faux)
segment(R2, point(0, 4, visible=faux), couleur="orange", epaisseur=2)
F2 = point(0, 5.7, visible=faux)
segment(F2, point(-0.13, 6, visible=faux), couleur="orange")
segment(F2, point(0.13, 6, visible=faux), couleur="orange")
R3 = point(1.147, 6.6, visible=faux)
segment(R3, point(1.147, 3.832, visible=faux), couleur="orange", epaisseur=2)
F3 = point(1.147, 5.7, visible=faux)
segment(F3, point(1.017, 6, visible=faux), couleur="orange")
segment(F3, point(1.277, 6, visible=faux), couleur="orange")
angle(R0, A, V, couleur="rouge")
texte(-2.714, 4.627, "α", couleur="rouge")
texte(2.75, 6.2, "rayons", couleur="orange")
texte(-4.5, 5.2, "verticale en A")
```

1. Déterminer, en stades, le rayon et le tour de la Terre.
2. Les historiens discutent encore de la longueur du stade : les estimations vont de ~157.5~ m à ~185~ m. Comparer le résultat d'Ératosthène au tour de la Terre par les pôles, environ ~40008~ km.

   Source : calcul à partir du système géodésique mondial WGS 84.

3. À Alexandrie, ce jour-là à midi, quelle est la longueur de l'ombre d'un bâton vertical de ~1~ m sur un sol horizontal ?
4. Vers l'an 1000, une autre méthode, attribuée à Al-Biruni, évite le voyage. Du sommet ~M~ d'une montagne de hauteur ~H~, on regarde l'horizon : le regard touche la Terre en ~T~ et fait un angle $\beta$ avec l'horizontale. La droite ~(MT)~ est tangente au cercle, donc perpendiculaire au rayon $[OT]$.

   Source : Al-Biruni, Détermination des coordonnées des cités.

   ```figure
   fenetre: -2.9 ; 4.3 ; -0.7 ; 6
   taille: moyenne
   description: Coupe de la Terre, sans respecter l'échelle : du sommet M d'une montagne de hauteur H, le regard touche la Terre en T. Le triangle OTM est rectangle en T. L'angle β est compris entre l'horizontale en M et le regard.
   ---
   M1 = point(-0.9, 3.897, visible=faux)
   M2 = point(0.9, 3.897, visible=faux)
   M = point(0, 5.2, etiquette="haut")
   polygone(M1, M, M2, couleur="gris", remplissage="gris", opacite_fond=0.3)
   arc(point(0, 0, visible=faux), rayon=4, debut=25, fin=130, couleur="bleu", epaisseur=2)
   O = point(0, 0, etiquette="bas")
   T = point(2.556, 3.077, etiquette="haut-droite")
   Q = point(3.45, 2.334, visible=faux)
   N = point(3.6, 5.2, visible=faux)
   N1 = point(-1.5, 5.2, visible=faux)
   segment(N1, N, couleur="noir", trait="tirets")
   segment(M, Q, couleur="orange", epaisseur=2)
   segment(O, M, couleur="noir")
   segment(O, T, couleur="noir")
   angle(O, T, M, marque="carre", couleur="noir")
   angle(T, M, N, couleur="rouge")
   texte(1.25, 4.72, "β", couleur="rouge")
   texte(-0.25, 4.45, "H")
   texte(-0.3, 2.2, "R")
   texte(1.578, 1.388, "R")
   texte(2.7, 5.5, "horizontale")
   ```

   Exprimer ~R~ en fonction de ~H~ et de $\cos\beta$. On imagine une montagne de hauteur ~H=1~ km : comparer les rayons obtenus pour $\beta=1.02^\circ$ et pour $\beta=1.01^\circ$ (calculatrice en mode degré). Qu'en penser ?
