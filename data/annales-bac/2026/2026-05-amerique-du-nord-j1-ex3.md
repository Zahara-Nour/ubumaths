Dans cet exercice l'unité est le cm.

On considère une pyramide à base carrée $SABCD$ comme dans la figure ci-dessous.

```figure
fenetre: -1.9 ; 1.95 ; -0.85 ; 2.35
taille: grande
description: Pyramide SABCD à base carrée en perspective. D et C sont devant, A et B derrière ; S est à la verticale de O, centre du carré ABCD. Les arêtes [DC], [CB], [SD], [SC] et [SB] sont en trait plein ; les arêtes cachées [DA], [AB] et [SA] et les diagonales [AC] et [DB] sont en tirets. Trois flèches partent de O et arrivent en I, milieu de [CD], en J, milieu de [BC], et en K, milieu de [OS].
---
O = point(0, 0, etiquette="aucune", couleur="noir")
A = point(-0.5, 0.5, etiquette="aucune", couleur="noir")
B = point(1.5, 0.5, etiquette="aucune", couleur="noir")
C = point(0.5, -0.5, etiquette="aucune", couleur="noir")
D = point(-1.5, -0.5, etiquette="aucune", couleur="noir")
S = point(0, 2, etiquette="aucune", couleur="noir")
I = point(-0.5, -0.5, etiquette="aucune", couleur="noir")
J = point(1, 0, etiquette="aucune", couleur="noir")
K = point(0, 1, etiquette="aucune", couleur="noir")
a1 = segment(D, A, trait="tirets")
a2 = segment(A, B, trait="tirets")
a3 = segment(D, B, trait="tirets")
a4 = segment(A, C, trait="tirets")
a5 = segment(S, A, trait="tirets")
b1 = segment(D, C)
b2 = segment(C, B)
b3 = segment(S, D)
b4 = segment(S, C)
b5 = segment(S, B)
v1 = vecteur(-0.5, -0.5, ancre=(0, 0), couleur="noir")
v2 = vecteur(1, 0, ancre=(0, 0), couleur="noir")
v3 = vecteur(0, 1, ancre=(0, 0), couleur="noir")
texte(-0.28, 0.65, "A")
texte(1.68, 0.58, "B")
texte(0.6, -0.7, "C")
texte(-1.65, -0.65, "D")
texte(0, 2.18, "S")
texte(0.13, 0.19, "O")
texte(-0.55, -0.7, "I")
texte(1.2, -0.06, "J")
texte(-0.13, 1.1, "K")
```

Dans cette figure :

- $AB=BC=CD=DA=OS=2~\text{cm}$ ;
- $I$ est le milieu de $[CD]$, $J$ le milieu de $[BC]$ et $K$ le milieu de $[OS]$.

L'espace est muni du repère orthonormé $\left(O\,;\overrightarrow{OI},\overrightarrow{OJ},\overrightarrow{OK}\right)$.

On admet que $B(-1\,;\,1\,;\,0)$, $C(1\,;\,1\,;\,0)$ et $S(0\,;\,0\,;\,2)$.

Les parties A et B sont indépendantes.

**Partie A**

1. Donner les coordonnées des points $A$ et $D.$
2. Calculer le produit scalaire $\overrightarrow{SC}\,\cdot\,\overrightarrow{SB}$.
3. En déduire la mesure de l'angle $\widehat{BSC}$ arrondie au dixième de degré près.

**Partie B**

On se propose dans cette partie de déterminer la distance du point $O$ au plan $(SBC)$.

1. Soit $\vec{n}$ le vecteur de coordonnées $\begin{pmatrix}0\\2\\1\end{pmatrix}.$
   1. Justifier que le vecteur $\vec{n}$ est normal au plan $(SBC)$.
   2. En déduire qu'une équation cartésienne du plan $(SBC)$ est $2y+z-2=0$.
2. On note $H$ le projeté orthogonal du point $O$ sur le plan $(SBC)$.
   1. Justifier qu'une représentation paramétrique de la droite $(OH)$ est :

      $$\begin{cases}x=0\\
      y=2t\\
      z=t\end{cases}\quad\text{avec }t\in\mathbb{R}.$$
   2. Calculer les coordonnées du point $H$.
   3. En déduire que la distance du point $O$ au plan $(SBC)$ est égale à $\dfrac{2\sqrt{5}}{5}~\text{cm}.$

**Partie C**

On se propose ici de retrouver le résultat de la **partie B** par une autre méthode.

1. On rappelle que le volume d'une pyramide est donné par :

   $$V=\dfrac{1}{3}\times~\text{aire de la base}\;\times~\text{hauteur}.$$

   1. Calculer le volume de la pyramide $SABCD$.
   2. En déduire que le volume de la pyramide $OCBS$ est égal à $\dfrac{2}{3}~\text{cm}^3.$
2. Déterminer l'aire du triangle $SBC$.
3. Déduire des questions précédentes que la distance du point $O$ au plan $(SBC)$ est égale à $\dfrac{2\sqrt{5}}{5}~\text{cm}.$
