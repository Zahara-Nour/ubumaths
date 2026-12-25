Pierre Varignon, mathématicien français (1654-1722), s'est intéressé aux milieux des côtés d'un quadrilatère. Quelle figure forment-ils ?

$ABCD$ est un quadrilatère quelconque. On note $I$, $J$, $K$ et $L$ les milieux respectifs de $[AB]$, $[BC]$, $[CD]$ et $[DA]$.

```figure
fenetre: -1 ; 9 ; -1 ; 9
taille: moyenne
description: Un quadrilatère ABCD, en bleu. Les milieux I, J, K et L de ses côtés sont marqués, sans être reliés.
---
polygone(point(0, 0, visible=faux), point(8, 2, visible=faux), point(6, 8, visible=faux), point(2, 6, visible=faux), couleur="bleu", epaisseur=2, opacite_fond=0)
A = point(0, 0, couleur="noir", etiquette="bas-gauche")
B = point(8, 2, couleur="noir", etiquette="droite")
C = point(6, 8, couleur="noir", etiquette="haut")
D = point(2, 6, couleur="noir", etiquette="haut-gauche")
I = point(4, 1, couleur="orange", etiquette="bas")
J = point(7, 5, couleur="orange", etiquette="droite")
K = point(4, 7, couleur="orange", etiquette="haut")
L = point(1, 3, couleur="orange", etiquette="gauche")
```

1. Démontrer que $IJKL$ est un parallélogramme. On pourra comparer $\overrightarrow{IJ}$ et $\overrightarrow{LK}$ au vecteur $\overrightarrow{AC}$. Le résultat est-il encore vrai si le quadrilatère a un creux ?
2. On suppose que $ABCD$ est convexe : ses diagonales $[AC]$ et $[BD]$ se coupent. À quelle condition sur ces diagonales $IJKL$ est-il un losange ? un rectangle ? un carré ?
3. On suppose encore que $ABCD$ est convexe, et on note ~S~ son aire. Exprimer l'aire de $IJKL$ en fonction de ~S~. On pourra comparer les triangles $BIJ$ et $BAC$.
4. Le problème à l'envers. On donne un parallélogramme $IJKL$ et un point $A$ quelconque. Soit $B$ le symétrique de $A$ par rapport à $I$, $C$ celui de $B$ par rapport à $J$, et $D$ celui de $C$ par rapport à $K$. Démontrer que $L$ est le milieu de $[DA]$. Combien de quadrilatères ont $IJKL$ comme parallélogramme des milieux ?
