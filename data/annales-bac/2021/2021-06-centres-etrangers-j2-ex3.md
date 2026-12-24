$ABCDEFGH$ est un cube. $I$ est le centre de la face $ADHE$ et $J$ est un point du segment $[CG].$ Il existe donc $a\in[0\,;\,1]$ tel que $\overrightarrow{CJ}\,=a\,\overrightarrow{CG}$.

On note $(d)$ la droite passant par $I$ et parallèle à $(FJ)$.

On note $K$ et $L$ les points d'intersection de la droite $(d)$ et des droites $(AE)$ et $(DH)$.

On se place dans le repère $(A\,;\overrightarrow{AB},\,\overrightarrow{AD},\,\overrightarrow{AE})$.

**Partie A : dans cette partie** $a=\dfrac{2}{3}$

```figure
fenetre: -1.9 ; 7 ; -0.6 ; 6.3
taille: moyenne
description: Cube ABCDEFGH en perspective, la face ABFE devant. Les arêtes cachées [AD], [DC] et [DH] sont en tirets. Le segment [CG] est partagé en trois parties égales par les points P et J, J étant le plus près de G. La droite (d) passe par K sur [AE], par I, centre de la face de gauche ADHE, et par L sur [DH]. Le quadrilatère FJLK est grisé.
---
q = polygone(point(4, 4, visible=faux), point(6, 4.267, visible=faux), point(2, 2.933, visible=faux), point(0, 2.667, visible=faux), couleur="noir", remplissage="gris", opacite_fond=0.35, epaisseur=0)
A = point(0, 0, etiquette="bas-gauche")
B = point(4, 0, etiquette="bas-droite")
C = point(6, 1.6, etiquette="droite")
D = point(2, 1.6, etiquette="haut-gauche")
E = point(0, 4, etiquette="haut-gauche")
F = point(4, 4, etiquette="haut-gauche")
G = point(6, 5.6, etiquette="haut-droite")
H = point(2, 5.6, etiquette="haut")
K = point(0, 2.667, etiquette="aucune")
I = point(1, 2.8, etiquette="bas")
L = point(2, 2.933, etiquette="bas-droite")
P = point(6, 2.933, etiquette="droite")
J = point(6, 4.267, etiquette="droite")
s1 = segment(A, B)
s2 = segment(B, F)
s3 = segment(F, E)
s4 = segment(E, A)
s5 = segment(B, C)
s6 = segment(C, G)
s7 = segment(G, F)
s8 = segment(G, H)
s9 = segment(H, E)
s10 = segment(A, D, trait="tirets")
s11 = segment(D, C, trait="tirets")
s12 = segment(D, H, trait="tirets")
f1 = segment(K, F)
f2 = segment(F, J)
f3 = segment(L, J)
d1 = segment(point(-1.6, 2.453, visible=faux), L)
d2 = segment(L, point(6, 3.467, visible=faux), trait="tirets")
d3 = segment(point(6, 3.467, visible=faux), point(6.8, 3.573, visible=faux))
m1 = segment(point(5.88, 2.22, visible=faux), point(6.12, 2.22, visible=faux))
m2 = segment(point(5.88, 2.31, visible=faux), point(6.12, 2.31, visible=faux))
m3 = segment(point(5.88, 3.6, visible=faux), point(6.12, 3.6, visible=faux))
m4 = segment(point(5.88, 3.69, visible=faux), point(6.12, 3.69, visible=faux))
m5 = segment(point(5.88, 4.89, visible=faux), point(6.12, 4.89, visible=faux))
m6 = segment(point(5.88, 4.98, visible=faux), point(6.12, 4.98, visible=faux))
nd = texte(-1.1, 2.1, "(d)")
nk = texte(-0.4, 3.05, "K")
```

1. Donner les coordonnées des points $F$, $I$ et $J$.
2. Déterminer une représentation paramétrique de la droite $(d)$.
3.
   1. Montrer que le point de coordonnées $\left(0\,;\,0\,;\,\dfrac{2}{3}\right)$ est le point $K$.
   2. Déterminer les coordonnées du point $L$, intersection des droites $(d)$ et $(DH)$.
4.
   1. Démontrer que le quadrilatère $FJLK$ est un parallélogramme.
   2. Démontrer que le quadrilatère $FJLK$ est un losange.
   3. Le quadrilatère $FJLK$ est-il un carré ?

**Partie B : cas général**

On admet que les coordonnées des points $K$ et $L$ sont : $K\left(0\,;\,0\,;\,1-\dfrac{a}{2}\right)$ et $L\left(0\,;\,1\,;\,\dfrac{a}{2}\right)$.

On rappelle que $a\in[0\,;\,1]$.

1. Déterminer les coordonnées de $J$ en fonction de $a$.
2. Montrer que le quadrilatère $FJLK$ est un parallélogramme.
3. Existe-t-il des valeurs de $a$ telles que le quadrilatère $FJLK$ soit un losange ? Justifier.
4. Existe-t-il des valeurs de $a$ telles que le quadrilatère $FJLK$ soit un carré ? Justifier.
