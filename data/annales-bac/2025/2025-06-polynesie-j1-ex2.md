Deux avions sont en approche d'un aéroport.

On munit l'espace d'un repère orthonormé $(O\,;\vec{i},\vec{j},\vec{k})$ dont l'origine $O$ est le pied de la tour de contrôle, et le sol est le plan $P_0$ d'équation $z=0$.

L'unité des axes correspond à 1 km.

On modélise les avions par des points.

```figure
fenetre: -6.1 ; 4.8 ; -1.9 ; 5.6
taille: grande
description: Repère de l'espace en perspective, axes x, y et z gradués de 2 en 2. Deux droites descendent vers le sol. La droite dA passe par le point A et la droite dB par le point B ; chacune est en trait plein au-dessus du sol, puis en tirets en dessous.
---
ax = vecteur(point(-6, 0.3, visible=faux), point(4.7, -0.1, visible=faux), couleur="noir", epaisseur=1)
ay = vecteur(point(-3, -1, visible=faux), point(3, 1, visible=faux), couleur="noir", epaisseur=1)
az = vecteur(point(0, -1.8, visible=faux), point(0, 5.5, visible=faux), couleur="noir", epaisseur=1)
a1 = segment(point(-4.1, 5.5, visible=faux), point(-1.7, -0.3, visible=faux), couleur="noir", epaisseur=2.5)
a2 = segment(point(-1.7, -0.3, visible=faux), point(-1.4, -1, visible=faux), couleur="noir", epaisseur=2.5, trait="tirets")
b1 = segment(point(-6, 5.5, visible=faux), point(1, -0.4, visible=faux), couleur="noir", epaisseur=2.5)
b2 = segment(point(1, -0.4, visible=faux), point(1.8, -1, visible=faux), couleur="noir", epaisseur=2.5, trait="tirets")
gx0 = segment(point(-4.80, 0.185, visible=faux), point(-4.80, 0.325, visible=faux), couleur="noir", epaisseur=1)
texte(-4.80, 0.375, "−8", ancre="bas")
gx1 = segment(point(-3.60, 0.140, visible=faux), point(-3.60, 0.280, visible=faux), couleur="noir", epaisseur=1)
texte(-3.60, 0.330, "−6", ancre="bas")
gx2 = segment(point(-2.40, 0.095, visible=faux), point(-2.40, 0.235, visible=faux), couleur="noir", epaisseur=1)
texte(-2.40, 0.285, "−4", ancre="bas")
gx3 = segment(point(-1.20, 0.051, visible=faux), point(-1.20, 0.191, visible=faux), couleur="noir", epaisseur=1)
texte(-1.20, 0.241, "−2", ancre="bas")
gx5 = segment(point(1.20, -0.039, visible=faux), point(1.20, 0.101, visible=faux), couleur="noir", epaisseur=1)
texte(1.20, -0.069, "2", ancre="haut")
gx6 = segment(point(2.40, -0.084, visible=faux), point(2.40, 0.056, visible=faux), couleur="noir", epaisseur=1)
texte(2.40, -0.114, "4", ancre="haut")
gx7 = segment(point(3.60, -0.129, visible=faux), point(3.60, 0.011, visible=faux), couleur="noir", epaisseur=1)
texte(3.60, -0.159, "6", ancre="haut")
gy0 = segment(point(-2.40, -0.870, visible=faux), point(-2.40, -0.730, visible=faux), couleur="noir", epaisseur=1)
texte(-2.46, -0.76, "−8", ancre="bas-droite")
gy1 = segment(point(-1.80, -0.670, visible=faux), point(-1.80, -0.530, visible=faux), couleur="noir", epaisseur=1)
texte(-1.86, -0.56, "−6", ancre="bas-droite")
gy2 = segment(point(-1.20, -0.470, visible=faux), point(-1.20, -0.330, visible=faux), couleur="noir", epaisseur=1)
texte(-1.16, -0.480, "−4", ancre="haut")
gy3 = segment(point(-0.60, -0.270, visible=faux), point(-0.60, -0.130, visible=faux), couleur="noir", epaisseur=1)
texte(-0.56, -0.280, "−2", ancre="haut")
gy5 = segment(point(0.60, 0.130, visible=faux), point(0.60, 0.270, visible=faux), couleur="noir", epaisseur=1)
texte(0.60, 0.280, "2", ancre="bas")
gy6 = segment(point(1.20, 0.330, visible=faux), point(1.20, 0.470, visible=faux), couleur="noir", epaisseur=1)
texte(1.20, 0.480, "4", ancre="bas")
gy7 = segment(point(1.80, 0.530, visible=faux), point(1.80, 0.670, visible=faux), couleur="noir", epaisseur=1)
texte(1.80, 0.680, "6", ancre="bas")
gy8 = segment(point(2.40, 0.730, visible=faux), point(2.40, 0.870, visible=faux), couleur="noir", epaisseur=1)
texte(2.40, 0.880, "8", ancre="bas")
gz0 = segment(point(-0.07, -1.30, visible=faux), point(0.07, -1.30, visible=faux), couleur="noir", epaisseur=1)
texte(0.15, -1.30, "−2", ancre="gauche")
gz4 = segment(point(-0.07, 1.30, visible=faux), point(0.07, 1.30, visible=faux), couleur="noir", epaisseur=1)
texte(0.15, 1.30, "2", ancre="gauche")
gz6 = segment(point(-0.07, 2.60, visible=faux), point(0.07, 2.60, visible=faux), couleur="noir", epaisseur=1)
texte(0.15, 2.60, "4", ancre="gauche")
gz8 = segment(point(-0.07, 3.90, visible=faux), point(0.07, 3.90, visible=faux), couleur="noir", epaisseur=1)
texte(0.15, 3.90, "6", ancre="gauche")
texte(4.6, -0.2, "x", ancre="haut")
texte(3.12, 1, "y", ancre="gauche")
texte(-0.15, 5.3, "z", ancre="droite")
texte(-3.25, 4.1, "d", ancre="gauche")
texte(-3.05, 3.98, "A", ancre="gauche")
texte(-4.75, 3.7, "d", ancre="gauche")
texte(-4.55, 3.58, "B", ancre="gauche")
A = point(-3.9, 5.02, etiquette="haut-droite")
B = point(-4.8, 4.49, etiquette="bas-gauche")
```

L'avion Alpha transmet à la tour sa position en $A(-7\,;\,1\,;\,7)$ et sa trajectoire est dirigée par le vecteur $\vec{u}\,(2\,;\,-1\,;\,-3)$.

L'avion Bêta transmet une trajectoire définie par la droite $d_B$ passant par le point $B$ dont une représentation paramétrique est :

$$\begin{cases}x=-11+5t\\
y=-5+t\\
z=11-4t\end{cases}\quad\text{où }t\text{ décrit }\mathbb{R}$$

1. S'il ne dévie pas de sa trajectoire, déterminer les coordonnées du point $S$ en lequel l'avion Bêta touchera le sol.
2.
   1. Déterminer une représentation paramétrique de la droite $d_A$ caractérisant la trajectoire de l'avion Alpha.
   2. Les deux avions peuvent-ils entrer en collision ?
3.
   1. Démontrer que l'avion Alpha passe par la position $E(-3\,;\,-1\,;\,1)$.
   2. Justifier qu'une équation cartésienne du plan $P_E$ passant par $E$ et perpendiculaire à la droite $d_A$ est :

      $$2x-y-3z+8=0.$$
   3. Vérifier que le point $F(-1\,;\,-3\,;\,3)$ est le point d'intersection du plan $P_E$ et de la droite $d_B$.
   4. Calculer la valeur exacte de la distance $EF$, puis vérifier que cela correspond à une distance de $3\,464~\text{m}$, à $1~\text{m}$ près.
4. La réglementation aérienne stipule que deux avions en approche doivent être à tout instant à au moins 3 milles nautiques l'un de l'autre (1 mille nautique vaut $1\,852~\text{m}$).

   Si les avions Alpha et Bêta sont respectivement en $E$ et $F$ au même instant, leur distance de sécurité est-elle respectée ?
