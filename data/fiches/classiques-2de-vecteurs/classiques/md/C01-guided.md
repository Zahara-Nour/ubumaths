Pierre Varignon, mathématicien français (1654-1722), s'est intéressé aux milieux des côtés d'un quadrilatère. Quelle figure forment-ils ? Les vecteurs répondent en deux lignes.

Dans tout l'exercice, $I$, $J$, $K$ et $L$ sont les milieux respectifs de $[AB]$, $[BC]$, $[CD]$ et $[DA]$.

```figure
fenetre: -1 ; 9 ; -1 ; 9
taille: moyenne
grille: 1
description: Un quadrilatère ABCD, en bleu, avec A(0 ; 0), B(8 ; 2), C(6 ; 8) et D(2 ; 6). Les milieux I, J, K et L de ses côtés sont marqués, sans être reliés.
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

1. Un exemple. Sur la figure, le repère est orthonormé, avec $A(0\,;0)$, $B(8\,;2)$, $C(6\,;8)$ et $D(2\,;6)$.
   a. Calculer les coordonnées de $I$, $J$, $K$ et $L$.
   b. Calculer les coordonnées des vecteurs $\overrightarrow{IJ}$ et $\overrightarrow{LK}$. Que peut-on en déduire pour $IJKL$ ?
2. Le cas général. $ABCD$ est maintenant un quadrilatère quelconque, sans coordonnées.
   a. Écrire $\overrightarrow{IJ}=\overrightarrow{IB}+\overrightarrow{BJ}$. Exprimer $\overrightarrow{IB}$ en fonction de $\overrightarrow{AB}$, et $\overrightarrow{BJ}$ en fonction de $\overrightarrow{BC}$. En déduire que $\overrightarrow{IJ}=\dfrac{1}{2}\overrightarrow{AC}$.
   b. Écrire de même $\overrightarrow{LK}=\overrightarrow{LD}+\overrightarrow{DK}$. Montrer que $\overrightarrow{LK}=\dfrac{1}{2}\overrightarrow{AC}$. Conclure.
   c. Tracer un quadrilatère avec un creux, puis les milieux de ses côtés. Le résultat est-il encore vrai ? Pourquoi ?
3. La forme de $IJKL$. On suppose que $ABCD$ est convexe : ses diagonales $[AC]$ et $[BD]$ se coupent.
   a. Montrer que, pour les longueurs, $IJ=\dfrac{1}{2}AC$ et $JK=\dfrac{1}{2}BD$. En déduire que le périmètre de $IJKL$ est égal à $AC+BD$. Le calculer dans l'exemple de la question 1).
   b. À quelle condition sur les diagonales de $ABCD$ le parallélogramme $IJKL$ est-il un losange ? un rectangle ? un carré ?
   c. Quelle est la nature de $IJKL$ quand $ABCD$ est un losange ? quand $ABCD$ est un rectangle ?
4. L'aire. $ABCD$ est toujours convexe. On note ~S~ son aire.
   a. Comparer les côtés des triangles $BIJ$ et $BAC$. En déduire que l'aire de $BIJ$ est le quart de celle de $BAC$.
   b. Montrer que les triangles $BIJ$ et $DKL$ ont ensemble pour aire $\dfrac{1}{4}S$. Que dire des triangles $AIL$ et $CJK$ ?
   c. En déduire l'aire de $IJKL$ en fonction de ~S~. Calculer ces deux aires dans l'exemple de la question 1). On pourra placer $ABCD$ dans un carré de côté ~8~.
5. Le problème à l'envers. On connaît les milieux, et on cherche le quadrilatère.
   a. On reprend les points $I$, $J$, $K$ et $L$ de la question 1), mais avec $A(1\,;0)$. Soit $B$ le symétrique de $A$ par rapport à $I$, $C$ celui de $B$ par rapport à $J$, et $D$ celui de $C$ par rapport à $K$. Calculer les coordonnées de $B$, $C$ et $D$. Vérifier que $L$ est le milieu de $[DA]$.
   b. Cas général. $IJKL$ est un parallélogramme donné et $A$ est un point quelconque. On construit $B$, $C$ et $D$ comme à la question a). Soit $L'$ le milieu de $[DA]$. À l'aide de la question 2), montrer que $\overrightarrow{L'K}=\overrightarrow{IJ}$. En déduire que $L'=L$.
   c. Combien de quadrilatères ont $IJKL$ comme parallélogramme des milieux ?
