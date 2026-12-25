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

1. Un parallélogramme.
   a. Exprimer $\overrightarrow{IJ}$ et $\overrightarrow{LK}$ en fonction de $\overrightarrow{AC}$. Que peut-on en déduire pour $IJKL$ ?
   b. Exprimer $\overrightarrow{IL}$ en fonction de $\overrightarrow{BD}$. Démontrer que $\overrightarrow{IJ}$ et $\overrightarrow{IL}$ ne sont pas colinéaires.
   c. Les points $I$, $J$, $K$ et $L$ sont-ils coplanaires ?
2. Le plan $(IJK)$.
   a. Démontrer que $(\overrightarrow{AC}\,;\overrightarrow{BD})$ est une base de la direction du plan $(IJK)$. En déduire que ce plan est parallèle aux droites $(AC)$ et $(BD)$.
   b. Démontrer qu'aucun des points $A$, $B$, $C$ et $D$ n'est dans le plan $(IJK)$. On pourra supposer que $A$ y est, et regarder ce qui en résulte pour $B$, puis $C$, puis $D$.
   c. Le plan $(IJK)$ peut-il contenir la droite $(AC)$ ou la droite $(BD)$ ?
3. Trois segments, un seul milieu. Soit $M$ le milieu de $[AC]$ et $N$ le milieu de $[BD]$.
   a. Exprimer $\overrightarrow{IM}$ et $\overrightarrow{NK}$ en fonction de $\overrightarrow{BC}$.
   b. Démontrer que les segments $[IK]$, $[JL]$ et $[MN]$ ont le même milieu $O$.
4. Des cas particuliers. On compare ici des longueurs.
   a. Démontrer que $IJKL$ est un losange si et seulement si $AC=BD$.
   b. Quelle égalité entre $IK$ et $JL$ caractérise le cas où $IJKL$ est un rectangle ?
5. Le tétraèdre régulier. On suppose que les six segments qui joignent deux des points $A$, $B$, $C$ et $D$ ont la même longueur $a$.
   a. Calculer $AK$ et $BK$ en fonction de $a$.
   b. Dans le triangle $ABK$, démontrer que $IK^2=\dfrac{a^2}{2}$. On admet que, de même, $JL^2=\dfrac{a^2}{2}$.
   c. Quelle est la nature de $IJKL$ ? Exprimer son aire en fonction de $a$, puis la calculer pour $a=6$ cm.
