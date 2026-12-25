Les deux pans d'un toit se coupent suivant une arête, le faîtage. Quand les deux gouttières sont parallèles, le faîtage leur est parallèle. C'est l'image du théorème suivant.

**Théorème du toit.** Soit $P_1$ et $P_2$ deux plans sécants suivant une droite $\Delta$. Soit $d_1$ une droite de $P_1$ et $d_2$ une droite de $P_2$. Si $d_1$ et $d_2$ sont parallèles, alors $\Delta$ est parallèle à $d_1$ et à $d_2$.

```figure
fenetre: -5.15 ; 3.15 ; -3.202 ; 1.882
taille: moyenne
description: Les deux pans d'un toit, vus d'en haut : les plans P₁ et P₂ se coupent suivant la droite Δ, le faîtage, en orange. La droite d₁ est tracée dans le plan P₁ et la droite d₂ dans le plan P₂, en bleu.
---
polygone(point(0, 0.9, visible=faux), point(-2, -1.5, visible=faux), point(0.6, -2.4, visible=faux), point(2.6, 0, visible=faux), couleur="gris", epaisseur=0, remplissage="gris", opacite_fond=0.2)
polygone(point(0, 0.9, visible=faux), point(-2, -1.5, visible=faux), point(-4.6, -2.4, visible=faux), point(-2.6, 0, visible=faux), couleur="bleu", epaisseur=0, remplissage="bleu", opacite_fond=0.15)
segment(point(0, 0.9, visible=faux), point(-2.6, 0, visible=faux), couleur="gris")
segment(point(-2.6, 0, visible=faux), point(-4.6, -2.4, visible=faux), couleur="gris")
segment(point(-4.6, -2.4, visible=faux), point(-2, -1.5, visible=faux), couleur="gris")
segment(point(0, 0.9, visible=faux), point(2.6, 0, visible=faux), couleur="gris")
segment(point(2.6, 0, visible=faux), point(0.6, -2.4, visible=faux), couleur="gris")
segment(point(0.6, -2.4, visible=faux), point(-2, -1.5, visible=faux), couleur="gris")
segment(point(0.36, 1.332, visible=faux), point(-2.36, -1.932, visible=faux), couleur="orange", epaisseur=3)
segment(point(-1.72, 0.612, visible=faux), point(-4.44, -2.652, visible=faux), couleur="bleu", epaisseur=2)
segment(point(2.44, 0.612, visible=faux), point(-0.28, -2.652, visible=faux), couleur="bleu", epaisseur=2)
texte(-2.092, -0.678, "P₁", couleur="noir")
texte(0.04, -0.66, "P₂", couleur="noir")
texte(-2.58, -2.196, "Δ", couleur="orange")
texte(-4.66, -2.916, "d₁", couleur="bleu")
texte(-0.5, -2.916, "d₂", couleur="bleu")
```

1. La preuve, par l'absurde. Soit $\vec{u}$ un vecteur directeur de $d_1$ et de $d_2$, et $\vec{w}$ un vecteur directeur de $\Delta$. On suppose que $\vec{u}$ et $\vec{w}$ ne sont pas colinéaires.
   a. Démontrer que $(\vec{u}\,;\vec{w})$ est une base de la direction de $P_1$, et aussi de celle de $P_2$.
   b. En déduire une contradiction, puis conclure.
2. Une pyramide. Soit $SABCD$ une pyramide dont la base $ABCD$ est un parallélogramme.

   ```figure
   fenetre: -1.9 ; 5.15 ; -1.75 ; 4.39
   taille: moyenne
   description: Une pyramide de sommet S, dont la base ABCD est un parallélogramme, en perspective : [AD] est à l'avant, [BC] à l'arrière. Les arêtes cachées, issues de B, sont en tirets. Le point M est sur l'arête [SA], près de S.
   ---
   segment(point(1.07, 3.84, visible=faux), point(-1.35, -1.2, visible=faux), couleur="noir")
   segment(point(1.07, 3.84, visible=faux), point(0, 0, visible=faux), couleur="noir", trait="tirets")
   segment(point(1.07, 3.84, visible=faux), point(4.6, 0, visible=faux), couleur="noir")
   segment(point(1.07, 3.84, visible=faux), point(3.25, -1.2, visible=faux), couleur="noir")
   segment(point(-1.35, -1.2, visible=faux), point(0, 0, visible=faux), couleur="noir", trait="tirets")
   segment(point(-1.35, -1.2, visible=faux), point(3.25, -1.2, visible=faux), couleur="noir")
   segment(point(0, 0, visible=faux), point(4.6, 0, visible=faux), couleur="noir", trait="tirets")
   segment(point(4.6, 0, visible=faux), point(3.25, -1.2, visible=faux), couleur="noir")
   S = point(1.07, 3.84, couleur="noir", etiquette="haut-gauche")
   A = point(-1.35, -1.2, couleur="noir", etiquette="bas-gauche")
   B = point(0, 0, couleur="noir", etiquette="haut-gauche")
   C = point(4.6, 0, couleur="noir", etiquette="bas-droite")
   D = point(3.25, -1.2, couleur="noir", etiquette="bas-droite")
   M = point(0.263, 2.16, couleur="orange", etiquette="haut-gauche")
   ```

   a. Démontrer que les plans $(SAB)$ et $(SCD)$ sont sécants. Déterminer leur droite d'intersection.
   b. De même, déterminer l'intersection des plans $(SAD)$ et $(SBC)$.
3. Une section. Soit $M$ le point de $[SA]$ tel que $\overrightarrow{SM}=\dfrac{1}{3}\overrightarrow{SA}$. On coupe la pyramide par le plan $(BCM)$.
   a. Démontrer que les plans $(BCM)$ et $(SAD)$ se coupent suivant la parallèle à $(AD)$ passant par $M$.
   b. Soit $N$ le point défini par $\overrightarrow{SN}=\dfrac{1}{3}\overrightarrow{SD}$. Démontrer que $\overrightarrow{MN}=\dfrac{1}{3}\overrightarrow{AD}$. En déduire que la droite de la question 3) a) coupe $[SD]$ en $N$.
   c. Quelle est la nature de la section $BCNM$ ? Calculer $MN$ pour $BC=6$ cm.
4. Trois plans. Soit $Q_1$, $Q_2$ et $Q_3$ trois plans sécants deux à deux suivant trois droites distinctes : $a_1$ est l'intersection de $Q_2$ et $Q_3$, $a_2$ celle de $Q_1$ et $Q_3$, $a_3$ celle de $Q_1$ et $Q_2$.
   a. On suppose que $a_2$ et $a_3$ se coupent en un point $O$. Démontrer que $a_1$ passe par $O$.
   b. On suppose que $a_2$ et $a_3$ ne se coupent pas. Pourquoi sont-elles parallèles ? Démontrer que $a_1$ leur est parallèle.
   c. Donner un exemple de chacun des deux cas avec trois faces d'un solide usuel.
