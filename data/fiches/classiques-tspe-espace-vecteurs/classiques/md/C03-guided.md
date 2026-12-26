Quand on coupe un cube par un plan, on peut obtenir un triangle, un carré ou un rectangle. Peut-on obtenir un hexagone régulier ?

Soit $ABCDEFGH$ un cube d'arête $c$ : $ABCD$ est la face du bas, et $E$, $F$, $G$ et $H$ sont au-dessus de $A$, $B$, $C$ et $D$. On se place dans le repère $(A\,;\overrightarrow{AB}\,,\overrightarrow{AD}\,,\overrightarrow{AE})$. On note $I$ le milieu de $[BC]$, $J$ celui de $[CD]$, $K$ celui de $[DH]$, $L$ celui de $[EH]$, $M$ celui de $[EF]$ et $N$ celui de $[BF]$. Les points $I$, $J$ et $K$ sont placés sur la figure.

```figure
fenetre: -2.23 ; 4.55 ; -1.99 ; 4.55
taille: moyenne
description: Le cube ABCDEFGH en perspective, avec ABCD en bas. Les arêtes cachées, issues de A, sont en tirets. Les milieux I de [BC], J de [CD] et K de [DH] sont marqués.
---
segment(point(0, 0, visible=faux), point(-1.68, -1.44, visible=faux), couleur="noir", trait="tirets")
segment(point(0, 0, visible=faux), point(4, 0, visible=faux), couleur="noir", trait="tirets")
segment(point(0, 0, visible=faux), point(0, 4, visible=faux), couleur="noir", trait="tirets")
segment(point(-1.68, -1.44, visible=faux), point(2.32, -1.44, visible=faux), couleur="noir")
segment(point(-1.68, -1.44, visible=faux), point(-1.68, 2.56, visible=faux), couleur="noir")
segment(point(2.32, -1.44, visible=faux), point(4, 0, visible=faux), couleur="noir")
segment(point(2.32, -1.44, visible=faux), point(2.32, 2.56, visible=faux), couleur="noir")
segment(point(4, 0, visible=faux), point(4, 4, visible=faux), couleur="noir")
segment(point(0, 4, visible=faux), point(-1.68, 2.56, visible=faux), couleur="noir")
segment(point(0, 4, visible=faux), point(4, 4, visible=faux), couleur="noir")
segment(point(-1.68, 2.56, visible=faux), point(2.32, 2.56, visible=faux), couleur="noir")
segment(point(2.32, 2.56, visible=faux), point(4, 4, visible=faux), couleur="noir")
A = point(0, 0, couleur="noir", etiquette="haut-gauche")
B = point(-1.68, -1.44, couleur="noir", etiquette="bas-gauche")
C = point(2.32, -1.44, couleur="noir", etiquette="bas-droite")
D = point(4, 0, couleur="noir", etiquette="bas-droite")
E = point(0, 4, couleur="noir", etiquette="haut-gauche")
F = point(-1.68, 2.56, couleur="noir", etiquette="haut-gauche")
G = point(2.32, 2.56, couleur="noir", etiquette="haut-gauche")
H = point(4, 4, couleur="noir", etiquette="haut-droite")
I = point(0.32, -1.44, couleur="orange", etiquette="haut")
J = point(3.16, -0.72, couleur="orange", etiquette="bas-droite")
K = point(4, 2, couleur="orange", etiquette="gauche")
```

**Rappel.** Si $I$, $J$ et $K$ ne sont pas alignés, un point $P$ est dans le plan $(IJK)$ si et seulement si $\overrightarrow{IP}$ est une combinaison linéaire de $\overrightarrow{IJ}$ et $\overrightarrow{IK}$.

1. Le plan $(IJK)$.
   a. Donner les coordonnées des points $I$, $J$, $K$, $L$, $M$ et $N$.
   b. Calculer les coordonnées de $\overrightarrow{IJ}$ et de $\overrightarrow{IK}$. Démontrer que $I$, $J$ et $K$ ne sont pas alignés.
2. Six points dans un même plan.
   a. Chercher deux réels $x$ et $y$ tels que $\overrightarrow{IL}=x\overrightarrow{IJ}+y\overrightarrow{IK}$. Que peut-on en déduire pour $L$ ?
   b. De la même façon, démontrer que $M$ et $N$ sont dans le plan $(IJK)$.
3. La section du cube par le plan $(IJK)$.
   a. Démontrer que ce plan coupe la face $ABCD$ suivant le segment $[IJ]$.
   b. Donner, sans refaire la démonstration, le segment obtenu dans chacune des cinq autres faces. Quelle est la section ?
4. Un hexagone régulier. Soit $O$ le centre du cube, de coordonnées $\left(\dfrac{1}{2}\,;\dfrac{1}{2}\,;\dfrac{1}{2}\right)$.
   a. Démontrer que $O$ est le milieu de $[IL]$, de $[JM]$ et de $[KN]$.
   b. Démontrer que $\overrightarrow{IJ}=\dfrac{1}{2}\overrightarrow{BD}$ et que $\overrightarrow{OI}=\dfrac{1}{2}\overrightarrow{EB}$. En déduire les longueurs $IJ$ et $OI$ en fonction de $c$.
   c. On admet que les autres côtés de $IJKLMN$ et les longueurs $OJ$, $OK$, $OL$, $OM$ et $ON$ se calculent de même : tous sont des moitiés de diagonales de faces. Démontrer que l'hexagone est régulier.
5. L'aire de la section.
   a. Exprimer l'aire de l'hexagone en fonction de $c$. Est-elle plus grande que l'aire d'une face du cube ?
   b. Calculer cette aire pour $c=4$ cm : valeur exacte, puis arrondi au dixième.
6. La section d'un cube par un plan peut-elle être un heptagone, c'est-à-dire un polygone à sept côtés ?
