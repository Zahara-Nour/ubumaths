On considère un cercle de centre $O$ et de rayon $R$, et un point $M$ du plan. Une droite passant par $M$ coupe le cercle en deux points $A$ et $B$. Si on fait tourner cette droite autour de $M$, les longueurs $MA$ et $MB$ changent. Pourtant, une quantité ne change pas.

```figure
fenetre: -7.4 ; 4.4 ; -3.6 ; 4
taille: moyenne
description: Un cercle de centre O et un point M à l'extérieur. Une droite passant par M coupe le cercle en A, puis en B. Le segment [AE] est un diamètre ; le segment [BE] est en tirets.
---
O = point(0, 0, couleur="noir", etiquette="haut")
M = point(-6.2, -1.6, couleur="noir", etiquette="bas-droite")
A = point(-2.995, -0.173, couleur="noir", etiquette="haut-gauche")
B = point(2.133, 2.11, couleur="noir", etiquette="haut")
E = point(2.995, 0.173, couleur="noir", etiquette="droite")
droite(M, B, couleur="noir")
cercle(O, rayon=3, couleur="bleu")
segment(A, E, couleur="orange")
segment(B, E, couleur="orange", trait="tirets")
```

**Un outil nouveau.** On appelle **puissance** du point $M$ par rapport au cercle le nombre $MO^2-R^2$. Il ne dépend que du point et du cercle, et il peut être négatif. On démontre à la question 2) qu'on la retrouve sur n'importe quelle droite passant par $M$ et coupant le cercle en deux points $A$ et $B$ :

$$\overrightarrow{MA}\cdot\overrightarrow{MB}=MO^2-R^2$$

**Rappel.** Si deux vecteurs non nuls sont colinéaires, leur produit scalaire est égal au produit de leurs normes quand ils ont le même sens, et à l'opposé de ce produit quand ils sont de sens contraires.

1. Pour s'entraîner.
   a. Le rayon du cercle est ~R=5~. Calculer la puissance de $M$ quand $MO=13$, quand $MO=5$, puis quand $MO=3$.
   b. Dans le cas général, comment le signe de la puissance indique-t-il si $M$ est à l'extérieur du cercle, sur le cercle ou à l'intérieur ?
2. La démonstration. Soit $E$ le point du cercle diamétralement opposé à $A$. Les points $A$ et $B$ sont distincts.
   a. On suppose que $B$ n'est pas en $E$. Pourquoi a-t-on $\overrightarrow{BA}\cdot\overrightarrow{BE}=0$ ? En déduire que $\overrightarrow{MA}\cdot\overrightarrow{BE}=0$.
   b. En écrivant $\overrightarrow{ME}=\overrightarrow{MB}+\overrightarrow{BE}$, démontrer que $\overrightarrow{MA}\cdot\overrightarrow{MB}=\overrightarrow{MA}\cdot\overrightarrow{ME}$.
   c. Que devient cette égalité quand $B$ est en $E$ ? Que peut-on dire alors de la droite $(AB)$ ?
   d. Exprimer $\overrightarrow{MA}$ et $\overrightarrow{ME}$ en fonction de $\overrightarrow{MO}$ et $\overrightarrow{OA}$, puis démontrer que $\overrightarrow{MA}\cdot\overrightarrow{MB}=MO^2-R^2$.
3. Avec des longueurs. On suppose que $M$ n'est pas sur le cercle.
   a. Les vecteurs $\overrightarrow{MA}$ et $\overrightarrow{MB}$ ont-ils le même sens quand $M$ est à l'extérieur du cercle ? Et quand $M$ est à l'intérieur ? Utiliser le signe de la puissance.
   b. Une deuxième droite passant par $M$ coupe le cercle en $C$ et $D$. Démontrer que $MA\times MB=MC\times MD$, que $M$ soit à l'extérieur ou à l'intérieur du cercle.
   c. On suppose que $M$ est à l'extérieur. Une droite passant par $M$ est tangente au cercle en $T$ : elle est perpendiculaire à $(OT)$. Démontrer que $MT^2=MO^2-R^2$, puis que $MT^2=MA\times MB$.
4. Deux exemples, avec ~R=5~.
   a. On suppose que $MO=13$. Calculer $MT$. Une droite passant par $M$ coupe le cercle en $A$ et $B$, avec $MA=9$. Calculer $MB$, puis $AB$, puis la distance du point $O$ à cette droite, au centième près.
   b. On suppose que $MO=3$. Une droite passant par $M$ coupe le cercle en $A$ et $B$, avec $MA=2$. Calculer $MB$, puis $AB$. Que peut-on dire de la corde $[AB]$ ?
5. Jusqu'où voit-on ? On assimile la Terre à une boule de rayon $R=6370$ km. L'œil d'un observateur est en $M$, à une hauteur ~h~ au-dessus de la mer, en km. Le point le plus lointain qu'il voit sur la mer est le point $T$ où une droite passant par $M$ est tangente à la Terre. On néglige la courbure des rayons lumineux dans l'air.
   a. Démontrer que $MT=\sqrt{h(2R+h)}$.
   b. Calculer $MT$, au dixième de kilomètre près, du haut d'un phare de ~50~ m, puis d'un sommet de ~3000~ m.
