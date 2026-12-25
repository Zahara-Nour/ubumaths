Pierre Varignon, mathématicien français (1654-1722), s'est intéressé aux milieux des côtés d'un quadrilatère. Dans le plan, ils forment un parallélogramme. Est-ce encore vrai quand les quatre sommets ne sont pas dans un même plan ?

Soit $A$, $B$, $C$ et $D$ quatre points **non coplanaires**. La ligne fermée $ABCD$ est un **quadrilatère gauche** : ses côtés sont $[AB]$, $[BC]$, $[CD]$ et $[DA]$, ses diagonales sont $[AC]$ et $[BD]$. On note $I$, $J$, $K$ et $L$ les milieux respectifs de $[AB]$, $[BC]$, $[CD]$ et $[DA]$.

```figure
fenetre: -0.55 ; 6.55 ; -1.65 ; 4.45
taille: moyenne
description: Quatre points non coplanaires A, B, C et D. Les côtés [AB], [BC], [CD] et [DA] sont bleus, les diagonales [AC] et [BD] sont grises. Les milieux I, J, K et L des quatre côtés sont marqués, sans être reliés.
---
segment(point(4.4, 3.9, visible=faux), point(0, 0, visible=faux), couleur="bleu", epaisseur=2)
segment(point(0, 0, visible=faux), point(1.7, -1.1, visible=faux), couleur="bleu", epaisseur=2)
segment(point(1.7, -1.1, visible=faux), point(6, -0.3, visible=faux), couleur="bleu", epaisseur=2)
segment(point(4.4, 3.9, visible=faux), point(6, -0.3, visible=faux), couleur="bleu", epaisseur=2)
segment(point(4.4, 3.9, visible=faux), point(1.7, -1.1, visible=faux), couleur="gris")
segment(point(0, 0, visible=faux), point(6, -0.3, visible=faux), couleur="gris", trait="tirets")
A = point(4.4, 3.9, couleur="noir", etiquette="haut-droite")
B = point(0, 0, couleur="noir", etiquette="haut-gauche")
C = point(1.7, -1.1, couleur="noir", etiquette="bas-gauche")
D = point(6, -0.3, couleur="noir", etiquette="bas-droite")
I = point(2.2, 1.95, couleur="noir", etiquette="haut-gauche")
J = point(0.85, -0.55, couleur="noir", etiquette="bas-gauche")
K = point(3.85, -0.7, couleur="noir", etiquette="bas-droite")
L = point(5.2, 1.8, couleur="noir", etiquette="haut-droite")
```

1. Démontrer que $IJKL$ est un parallélogramme non aplati, et que ses quatre sommets sont coplanaires.
2. Démontrer que le plan $(IJK)$ est parallèle aux droites $(AC)$ et $(BD)$, et qu'il ne contient aucun des points $A$, $B$, $C$ et $D$.
3. Soit $M$ le milieu de $[AC]$ et $N$ le milieu de $[BD]$. Démontrer que les segments $[IK]$, $[JL]$ et $[MN]$ ont le même milieu.
4. On suppose que $ABCD$ est un tétraèdre régulier : ses six arêtes ont la même longueur $a$.
   a. Calculer les longueurs $IK$ et $JL$ en fonction de $a$. On pourra utiliser les triangles $ABK$ et $BCL$.
   b. On coupe le tétraèdre par le plan $(IJK)$ : la section est $IJKL$. Quelle est sa nature ? Calculer son aire pour $a=6$ cm.
