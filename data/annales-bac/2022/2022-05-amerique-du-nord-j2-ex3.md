Une exposition d'art contemporain a lieu dans une salle en forme de pavé droit de largeur $6~\text{m},$ de longueur $8~\text{m}$ et de hauteur $4~\text{m}$. Elle est représentée par le parallélépipède rectangle $OBCDEFGH$ où $OB=6~\text{m}$, $OD=8~\text{m}$ et $OE=4~\text{m}$.

On utilise le repère orthonormé $(O\,;\vec{i},\vec{j},\vec{k})$ tel que $\vec{i}\,=\tfrac{1}{6}\overrightarrow{OB}$, $\vec{j}\,=\tfrac{1}{8}\overrightarrow{OD}$ et $\vec{k}\,=\tfrac{1}{4}\overrightarrow{OE}$.

```figure
fenetre: -3.5 ; 5.7 ; -3.1 ; 3.7
taille: grande
description: Pavé droit OBCDEFGH en perspective. O est le sommet caché du bas, au fond ; les arêtes [OB], [OD] et [OE], cachées, sont en tirets et portent les vecteurs du repère. A est le milieu de l'arête [BF], T le milieu de l'arête [EF], et R est sur l'arête [FG], plus près de F. Le triangle ART est coloré, son côté [AT] en tirets. Le point S est sur le sol OBCD.
---
g1 = polygone(point(0, 0, visible=faux), point(-2.82, -1.22, visible=faux), point(-2.82, 1.76, visible=faux), point(0, 2.98, visible=faux), couleur="gris", remplissage="gris", opacite_fond=0.15, epaisseur=0)
g2 = polygone(point(2.18, -2.44, visible=faux), point(5, -1.22, visible=faux), point(5, 1.76, visible=faux), point(2.18, 0.54, visible=faux), couleur="gris", remplissage="gris", opacite_fond=0.25, epaisseur=0)
g3 = polygone(point(-2.82, 0.27, visible=faux), point(-0.945, 1.302, visible=faux), point(-1.41, 2.37, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.25, epaisseur=0)
O = point(0, 0, visible=faux)
B = point(-2.82, -1.22, etiquette="bas-gauche")
C = point(2.18, -2.44, etiquette="bas")
D = point(5, -1.22, etiquette="bas-droite")
E = point(0, 2.98, etiquette="haut")
F = point(-2.82, 1.76, etiquette="gauche")
G = point(2.18, 0.54, etiquette="bas-droite")
H = point(5, 1.76, etiquette="haut-droite")
A = point(-2.82, 0.27, etiquette="gauche")
R = point(-0.945, 1.302, etiquette="haut-droite")
T = point(-1.41, 2.37, etiquette="haut")
S = point(0.153, -0.991, etiquette="bas")
s1 = segment(B, C)
s2 = segment(C, D)
s3 = segment(D, H)
s4 = segment(H, G)
s5 = segment(G, C)
s6 = segment(G, F)
s7 = segment(F, B)
s8 = segment(F, E)
s9 = segment(E, H)
s10 = segment(O, B, trait="tirets")
s11 = segment(O, D, trait="tirets")
s12 = segment(O, E, trait="tirets")
s13 = segment(A, R, couleur="orange")
s14 = segment(R, T, couleur="orange")
s15 = segment(A, T, couleur="orange", trait="tirets")
v1 = vecteur(-0.47, -0.2033, ancre=(0, 0), couleur="noir")
v2 = vecteur(0.625, -0.1525, ancre=(0, 0), couleur="noir")
v3 = vecteur(0, 0.745, ancre=(0, 0), couleur="noir")
texte(0.02, -0.3, "O")
texte(-0.55, 0.12, "i⃗")
texte(0.72, 0.12, "j⃗")
texte(-0.25, 0.65, "k⃗")
```

Dans ce repère, on a, en particulier : $C(6\,;\,8\,;\,0),$ $F(6\,;\,0\,;\,4)$ et $G(6\,;\,8\,;\,4)$.

Une des œuvres exposées est un triangle de verre représenté par le triangle $ART$ qui a pour sommets $A(6\,;\,0\,;\,2)$, $R(6\,;\,3\,;\,4)$ et $T(3\,;\,0\,;\,4)$. Enfin, $S$ est le point de coordonnées $\left(3\,;\,\dfrac{5}{2}\,;\,0\right)$.

1.
   1. Vérifier que le triangle $ART$ est isocèle en $A$.
   2. Calculer le produit scalaire $\overrightarrow{AR}\,\cdot\,\overrightarrow{AT}$.
   3. En déduire une valeur approchée à $0{,}1$ degré près de l'angle $\widehat{RAT}$.
2.
   1. Justifier que le vecteur $\vec{n}\begin{pmatrix}2\\-2\\3\end{pmatrix}$ est un vecteur normal au plan $(ART)$.
   2. En déduire une équation cartésienne du plan $(ART)$.
3. Un rayon laser dirigé vers le triangle $ART$ est émis du plancher à partir du point $S$. On admet que ce rayon est orthogonal au plan $(ART)$.
   1. Soit $\Delta$ la droite orthogonale au plan $(ART)$ et passant par le point $S$.

      Justifier que le système ci-dessous est une représentation paramétrique de la droite $\Delta$ :

      $$\begin{cases}x=3+2k\\
      y=\tfrac{5}{2}-2k\\
      z=3k\end{cases}\quad\text{avec }k\in\mathbb{R}.$$
   2. Soit $L$ le point d'intersection de la droite $\Delta$ avec le plan $(ART)$. Démontrer que $L$ a pour coordonnées $\left(5\,;\,\dfrac{1}{2}\,;\,3\right)$.
4. L'artiste installe un rail représenté par le segment $[DK]$ où $K$ est le milieu du segment $[EH]$.

   Sur ce rail, il positionne une source lumineuse laser en un point $N$ du segment $[DK]$ et il oriente ce second rayon laser vers le point $S$.

   ```figure
   fenetre: -3.5 ; 5.7 ; -3.1 ; 3.7
   taille: grande
   description: Même pavé droit OBCDEFGH, avec le triangle ART et le point S. K est le milieu de l'arête [EH] ; le segment [DK] est en tirets et porte le point N. Le point L est dans le triangle ART. Deux rayons en pointillés, fléchés, vont de S vers L et de N vers S.
   ---
   g1 = polygone(point(0, 0, visible=faux), point(-2.82, -1.22, visible=faux), point(-2.82, 1.76, visible=faux), point(0, 2.98, visible=faux), couleur="gris", remplissage="gris", opacite_fond=0.15, epaisseur=0)
   g2 = polygone(point(2.18, -2.44, visible=faux), point(5, -1.22, visible=faux), point(5, 1.76, visible=faux), point(2.18, 0.54, visible=faux), couleur="gris", remplissage="gris", opacite_fond=0.25, epaisseur=0)
   g3 = polygone(point(-2.82, 0.27, visible=faux), point(-0.945, 1.302, visible=faux), point(-1.41, 2.37, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.25, epaisseur=0)
   O = point(0, 0, visible=faux)
   B = point(-2.82, -1.22, etiquette="bas-gauche")
   C = point(2.18, -2.44, etiquette="bas")
   D = point(5, -1.22, etiquette="bas-droite")
   E = point(0, 2.98, etiquette="haut")
   F = point(-2.82, 1.76, etiquette="gauche")
   G = point(2.18, 0.54, etiquette="bas-droite")
   H = point(5, 1.76, etiquette="haut-droite")
   A = point(-2.82, 0.27, etiquette="gauche")
   R = point(-0.945, 1.302, etiquette="haut-droite")
   T = point(-1.41, 2.37, etiquette="haut")
   S = point(0.153, -0.991, etiquette="bas")
   s1 = segment(B, C)
   s2 = segment(C, D)
   s3 = segment(D, H)
   s4 = segment(H, G)
   s5 = segment(G, C)
   s6 = segment(G, F)
   s7 = segment(F, B)
   s8 = segment(F, E)
   s9 = segment(E, H)
   s10 = segment(O, B, trait="tirets")
   s11 = segment(O, D, trait="tirets")
   s12 = segment(O, E, trait="tirets")
   s13 = segment(A, R, couleur="orange")
   s14 = segment(R, T, couleur="orange")
   s15 = segment(A, T, couleur="orange", trait="tirets")
   v1 = vecteur(-0.47, -0.2033, ancre=(0, 0), couleur="noir")
   v2 = vecteur(0.625, -0.1525, ancre=(0, 0), couleur="noir")
   v3 = vecteur(0, 0.745, ancre=(0, 0), couleur="noir")
   texte(0.02, -0.3, "O")
   texte(-0.55, 0.12, "i⃗")
   texte(0.72, 0.12, "j⃗")
   texte(-0.25, 0.65, "k⃗")
   K = point(2.5, 2.37, etiquette="haut")
   N = point(3.05, 1.58, etiquette="haut-droite")
   L = point(-2.0375, 1.1421, etiquette="bas")
   k1 = segment(D, K, trait="tirets")
   l1 = segment(S, L, trait="pointilles", couleur="rouge")
   l2 = segment(N, S, trait="pointilles", couleur="rouge")
   f1 = vecteur(point(-0.833, -0.0311, visible=faux), point(-1.052, 0.1822, visible=faux), couleur="rouge")
   f2 = vecteur(point(1.8913, 0.5525, visible=faux), point(1.6595, 0.3469, visible=faux), couleur="rouge")
   ```

   1. Montrer que, pour tout réel $t$ de l'intervalle $[0\,;\,1]$, le point $N$ de coordonnées $(0\,;\,8-4t\,;\,4t)$ est un point du segment $[DK]$.
   2. Calculer les coordonnées exactes du point $N$ tel que les deux rayons laser représentés par les segments $[SL]$ et $[SN]$ soient perpendiculaires.
