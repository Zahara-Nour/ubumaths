La figure ci-dessous correspond à la maquette d'un projet architectural.

Il s'agit d'une maison de forme cubique $(ABCDEFGH)$ accolée à un garage de forme cubique $(BIJKLMNO)$ où $L$ est le milieu du segment $[BF]$ et $K$ est le milieu du segment $[BC]$.

Le garage est surmonté d'un toit de forme pyramidale $(LMNOP)$ de base carrée $LMNO$ et de sommet $P$ positionné sur la façade de la maison.

```figure
fenetre: -0.6 ; 7.3 ; -5 ; 5.6
taille: grande
description: Deux cubes en perspective. La maison ABCDEFGH : A à gauche, B en bas devant, D au fond, E, F, G et H au-dessus de A, B, C et D. Le garage BIJKLMNO, deux fois plus petit, est collé à la face BCGF : I est sur la droite (AB) après B, K est le milieu de [BC] et L celui de [BF]. Le toit LMNOP du garage, coloré, est une pyramide dont le sommet P est sur la face BCGF. Les arêtes cachées sont en tirets. Les vecteurs i, j et k partent de A, le long de [AB], [AD] et [AE] ; chacun s'arrête au milieu de l'arête.
---
A = point(0, 0, etiquette="gauche")
B = point(2.5, -2.6, etiquette="bas-gauche")
C = point(5.7, -0.58, etiquette="droite")
D = point(3.2, 2.02, etiquette="haut-gauche")
E = point(0, 2.96, etiquette="gauche")
F = point(2.5, 0.36, etiquette="haut")
G = point(5.7, 2.38, etiquette="droite")
H = point(3.2, 4.98, etiquette="haut")
I = point(3.75, -3.9, etiquette="bas-gauche")
J = point(5.35, -2.89, etiquette="droite")
K = point(4.1, -1.59, etiquette="bas-gauche")
L = point(2.5, -1.12, etiquette="gauche")
M = point(3.75, -2.42, etiquette="bas-droite")
N = point(5.35, -1.41, etiquette="droite")
O = point(4.1, -0.11, etiquette="haut-droite")
P = point(3.567, 0.047, etiquette="haut")
t1 = polygone(P, L, M, couleur="noir", remplissage="orange", opacite_fond=0.5, epaisseur=0)
t2 = polygone(P, M, N, couleur="noir", remplissage="orange", opacite_fond=0.35, epaisseur=0)
t3 = polygone(P, N, O, couleur="noir", remplissage="orange", opacite_fond=0.6, epaisseur=0)
s1 = segment(A, B)
s2 = segment(A, E)
s3 = segment(E, F)
s4 = segment(F, G)
s5 = segment(G, H)
s6 = segment(H, E)
s7 = segment(F, B)
s8 = segment(G, C)
s9 = segment(C, point(4.96, -1.047, visible=faux))
s10 = segment(B, point(4.96, -1.047, visible=faux), trait="tirets")
s11 = segment(D, C, trait="tirets")
s12 = segment(D, H, trait="tirets")
s13 = segment(B, I)
s14 = segment(I, J)
s15 = segment(I, M)
s16 = segment(J, N)
s17 = segment(K, J, trait="tirets")
s18 = segment(K, O, trait="tirets")
s19 = segment(L, O, trait="tirets")
s20 = segment(L, M)
s21 = segment(M, N)
s22 = segment(N, O)
s23 = segment(O, P)
s24 = segment(P, L)
s25 = segment(P, M)
s26 = segment(P, N)
s27 = segment(A, point(4.992, 3.151, visible=faux), trait="tirets")
a1 = vecteur(2.05, 1.294, ancre=(4.992, 3.151), couleur="noir")
a2 = vecteur(0.95, -0.988, ancre=(3.75, -3.9), couleur="noir")
a3 = vecteur(0, 1.3, ancre=(0, 2.96), couleur="noir")
v1 = vecteur(1.25, -1.3, ancre=(0, 0), couleur="noir")
v2 = vecteur(1.6, 1.01, ancre=(0, 0), couleur="noir")
v3 = vecteur(0, 1.48, ancre=(0, 0), couleur="noir")
texte(0.45, -0.95, "i⃗")
texte(0.65, 0.85, "j⃗")
texte(-0.3, 0.8, "k⃗")
```

On munit l'espace du repère orthonormé $(A\,;\vec{i},\vec{j},\vec{k})$, avec $\vec{i}\,=\dfrac{1}{2}\overrightarrow{AB}$, $\vec{j}\,=\dfrac{1}{2}\overrightarrow{AD}$ et $\vec{k}\,=\dfrac{1}{2}\overrightarrow{AE}$.

1.
   1. Par lecture graphique, donner les coordonnées des points $H$, $M$ et $N$.
   2. Déterminer une représentation paramétrique de la droite $(HM)$.
2. L'architecte place le point $P$ à l'intersection de la droite $(HM)$ et du plan $(BCF)$.

   Montrer que les coordonnées de $P$ sont $\left(2\,;\,\dfrac{2}{3}\,;\,\dfrac{4}{3}\right)$.
3.
   1. Calculer le produit scalaire $\overrightarrow{PM}\,\cdot\overrightarrow{PN}$.
   2. Calculer la distance $PM$.

      On admet que la distance $PN$ est égale à $\dfrac{\sqrt{11}}{3}$.
   3. Pour satisfaire à des contraintes techniques, le toit ne peut être construit que si l'angle $\widehat{MPN}$ ne dépasse pas $55°$.

      Le toit pourra-t-il être construit ?
4. Justifier que les droites $(HM)$ et $(EN)$ sont sécantes.

   Quel est leur point d'intersection ?
