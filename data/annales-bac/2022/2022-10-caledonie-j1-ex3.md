Une maison est constituée d'un parallélépipède rectangle $ABCDEFGH$ surmonté d'un prisme $EFIHGJ$ dont une base est le triangle $EIF$ isocèle en $I$.

Cette maison est représentée ci-dessous.

```figure
fenetre: -1.9 ; 8.9 ; -0.9 ; 4.9
taille: grande
description: Maison en perspective. Un pavé droit ABCDEFGH, avec A en bas à gauche devant, B à droite devant, C et D derrière, et E, F, G, H au-dessus de A, B, C, D. Il est surmonté d'un toit en forme de prisme : I est le sommet de devant, au-dessus du milieu de [EF], et J celui de derrière, au-dessus du milieu de [HG]. Les arêtes cachées [DC], [BC], [CG] et [HG] sont en tirets. Les vecteurs i, j et k partent de A, le long de [AB], [AD] et [AE]. À droite de la maison, plus bas, le point R est relié par un segment au milieu de [BC] ; la partie du segment cachée par la maison est en tirets.
---
A = point(0, 0, etiquette="bas")
B = point(5.08, 0.52, etiquette="bas-droite")
C = point(3.81, 1.55, etiquette="haut-droite")
D = point(-1.27, 1.03, etiquette="gauche")
E = point(0, 1.55, etiquette="aucune")
F = point(5.08, 2.07, etiquette="droite")
G = point(3.81, 3.10, etiquette="haut-droite")
H = point(-1.27, 2.58, etiquette="gauche")
I = point(2.54, 3.35, etiquette="aucune")
J = point(1.27, 4.38, etiquette="haut")
R = point(8.24, 0, etiquette="haut-droite")
s1 = segment(A, B)
s2 = segment(A, D)
s3 = segment(D, H)
s4 = segment(A, E)
s5 = segment(E, H)
s6 = segment(E, F)
s7 = segment(B, F)
s8 = segment(F, G)
s9 = segment(E, I)
s10 = segment(I, F)
s11 = segment(H, J)
s12 = segment(J, G)
s13 = segment(I, J)
s14 = segment(D, C, trait="tirets")
s15 = segment(B, C, trait="tirets")
s16 = segment(C, G, trait="tirets")
s17 = segment(H, G, trait="tirets")
s18 = segment(point(4.445, 1.035, visible=faux), point(5.08, 0.862, visible=faux), trait="tirets")
s19 = segment(point(5.08, 0.862, visible=faux), R)
v1 = vecteur(1.693, 0.173, ancre=(0, 0), couleur="noir")
v2 = vecteur(-0.635, 0.515, ancre=(0, 0), couleur="noir")
v3 = vecteur(0, 1.55, ancre=(0, 0), couleur="noir")
texte(0, 1.98, "E")
texte(2.08, 3.38, "I")
texte(0.95, -0.25, "i⃗")
texte(-0.6, 0.12, "j⃗")
texte(0.32, 0.75, "k⃗")
```

On a $AB=3,$ $AD=2,$ $AE=1$.

On définit les vecteurs $\vec{i}\,=\dfrac{1}{3}\overrightarrow{AB}$, $\vec{j}\,=\dfrac{1}{2}\overrightarrow{AD}$, $\vec{k}\,=\,\overrightarrow{AE}$.

On munit ainsi l'espace du repère orthonormé $(A\,;\vec{i},\vec{j},\vec{k})$.

1. Donner les coordonnées du point $G$.
2. Le vecteur $\vec{n}$ de coordonnées $(2\,;\,0\,;\,-3)$ est vecteur normal au plan $(EHI)$.

   Déterminer une équation cartésienne du plan $(EHI)$.
3. Déterminer les coordonnées du point $I$.
4. Déterminer une mesure au degré près de l'angle $\widehat{EIF}$.
5. Afin de raccorder la maison au réseau électrique, on souhaite creuser une tranchée rectiligne depuis un relais électrique situé en contrebas de la maison.

   Le relais est représenté par le point $R$ de coordonnées $(6\,;\,-3\,;\,-1)$.

   La tranchée est assimilée à un segment d'une droite $\Delta$ passant par $R$ et dirigée par le vecteur $\vec{u}$ de coordonnées $(-3\,;\,4\,;\,1).$ On souhaite vérifier que la tranchée atteindra la maison au niveau de l'arête $[BC].$

   1. Donner une représentation paramétrique de la droite $\Delta$.
   2. On admet qu'une équation du plan $(BFG)$ est $x=3$.

      Soit $K$ le point d'intersection de la droite $\Delta$ avec le plan $(BFG)$.

      Déterminer les coordonnées du point $K$.
   3. Le point $K$ appartient-il bien à l'arête $[BC]$ ?
