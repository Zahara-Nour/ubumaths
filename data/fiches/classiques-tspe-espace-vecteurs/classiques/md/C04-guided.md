Une grande diagonale d'un cube joint deux sommets opposés. Deux plans, qui passent chacun par trois sommets, la coupent. En quels points ?

Soit $ABCDEFGH$ un cube : $ABCD$ est la face du bas, et $E$, $F$, $G$ et $H$ sont au-dessus de $A$, $B$, $C$ et $D$. On s'intéresse à la diagonale $[AG]$ et aux plans $(BDE)$ et $(CFH)$.

```figure
fenetre: -2.23 ; 4.55 ; -1.99 ; 4.55
taille: moyenne
description: Le cube ABCDEFGH en perspective, en gris, avec ABCD en bas. La diagonale [AG] est tracée en tirets noirs, le triangle BDE en tirets bleus, le triangle CFH en trait plein orange.
---
segment(point(0, 0, visible=faux), point(-1.68, -1.44, visible=faux), couleur="gris", trait="tirets")
segment(point(0, 0, visible=faux), point(4, 0, visible=faux), couleur="gris", trait="tirets")
segment(point(0, 0, visible=faux), point(0, 4, visible=faux), couleur="gris", trait="tirets")
segment(point(-1.68, -1.44, visible=faux), point(2.32, -1.44, visible=faux), couleur="gris")
segment(point(-1.68, -1.44, visible=faux), point(-1.68, 2.56, visible=faux), couleur="gris")
segment(point(2.32, -1.44, visible=faux), point(4, 0, visible=faux), couleur="gris")
segment(point(2.32, -1.44, visible=faux), point(2.32, 2.56, visible=faux), couleur="gris")
segment(point(4, 0, visible=faux), point(4, 4, visible=faux), couleur="gris")
segment(point(0, 4, visible=faux), point(-1.68, 2.56, visible=faux), couleur="gris")
segment(point(0, 4, visible=faux), point(4, 4, visible=faux), couleur="gris")
segment(point(-1.68, 2.56, visible=faux), point(2.32, 2.56, visible=faux), couleur="gris")
segment(point(2.32, 2.56, visible=faux), point(4, 4, visible=faux), couleur="gris")
segment(point(-1.68, -1.44, visible=faux), point(4, 0, visible=faux), couleur="bleu", epaisseur=2, trait="tirets")
segment(point(4, 0, visible=faux), point(0, 4, visible=faux), couleur="bleu", epaisseur=2, trait="tirets")
segment(point(-1.68, -1.44, visible=faux), point(0, 4, visible=faux), couleur="bleu", epaisseur=2, trait="tirets")
segment(point(2.32, -1.44, visible=faux), point(-1.68, 2.56, visible=faux), couleur="orange", epaisseur=2)
segment(point(-1.68, 2.56, visible=faux), point(4, 4, visible=faux), couleur="orange", epaisseur=2)
segment(point(2.32, -1.44, visible=faux), point(4, 4, visible=faux), couleur="orange", epaisseur=2)
segment(point(0, 0, visible=faux), point(2.32, 2.56, visible=faux), couleur="noir", epaisseur=2, trait="tirets")
A = point(0, 0, couleur="noir", etiquette="haut-gauche")
B = point(-1.68, -1.44, couleur="noir", etiquette="bas-gauche")
C = point(2.32, -1.44, couleur="noir", etiquette="bas-droite")
D = point(4, 0, couleur="noir", etiquette="bas-droite")
E = point(0, 4, couleur="noir", etiquette="haut-gauche")
F = point(-1.68, 2.56, couleur="noir", etiquette="haut-gauche")
G = point(2.32, 2.56, couleur="noir", etiquette="haut-gauche")
H = point(4, 4, couleur="noir", etiquette="haut-droite")
```

**Rappel.** Le centre de gravité d'un triangle $BDE$ est le seul point $P$ tel que $\overrightarrow{PB}+\overrightarrow{PD}+\overrightarrow{PE}=\vec{0}$.

1. Démontrer que $\overrightarrow{AG}=\overrightarrow{AB}+\overrightarrow{AD}+\overrightarrow{AE}$.
2. Le plan $(BDE)$. Soit $P$ le point défini par $\overrightarrow{AP}=\dfrac{1}{3}\overrightarrow{AG}$.
   a. Démontrer que $\overrightarrow{PB}+\overrightarrow{PD}+\overrightarrow{PE}=\vec{0}$. Que représente $P$ pour le triangle $BDE$ ?
   b. Démontrer que $\overrightarrow{BP}=\dfrac{1}{3}\left(\overrightarrow{BD}+\overrightarrow{BE}\right)$. En déduire que $P$ est dans le plan $(BDE)$.
   c. Expliquer pourquoi $P$ est le seul point commun à la droite $(AG)$ et au plan $(BDE)$.
3. Le plan $(CFH)$. Soit $Q$ le point défini par $\overrightarrow{GQ}=\dfrac{1}{3}\overrightarrow{GA}$.
   a. Exprimer $\overrightarrow{GC}$, $\overrightarrow{GF}$ et $\overrightarrow{GH}$ en fonction de $\overrightarrow{AB}$, $\overrightarrow{AD}$ et $\overrightarrow{AE}$. Démontrer que $\overrightarrow{GC}+\overrightarrow{GF}+\overrightarrow{GH}=\overrightarrow{GA}$.
   b. En déduire que $Q$ est le centre de gravité du triangle $CFH$ et le seul point commun à $(AG)$ et à $(CFH)$.
   c. Comparer les longueurs $AP$, $PQ$ et $QG$.
   d. Démontrer que les plans $(BDE)$ et $(CFH)$ sont strictement parallèles.
4. Et dans un pavé droit ?
   a. A-t-on utilisé, dans les questions 1) à 3), que les arêtes du cube ont la même longueur ? Conclure.
   b. Soit $ABCDEFGH$ un pavé droit tel que $AB=3$ cm, $AD=4$ cm et $AE=12$ cm. Calculer $AG$, puis $AP$.
5. Retour au cube, d'arête $a$.
   a. Démontrer que $AP=\dfrac{a\sqrt{3}}{3}$.
   b. Quelle est la nature du triangle $BDE$ ? Démontrer que $BP=\dfrac{a\sqrt{6}}{3}$.
   c. Démontrer que les droites $(AP)$ et $(BP)$ sont perpendiculaires. Que peut-on dire de $(DP)$ et de $(EP)$ ?
6. Les plans $(BDE)$ et $(CFH)$ découpent le cube d'arête $a$ en trois morceaux. Calculer le volume de chacun en fonction de $a$.
