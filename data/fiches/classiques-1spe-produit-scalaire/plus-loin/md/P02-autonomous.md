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

**Un outil nouveau.** On appelle **puissance** du point $M$ par rapport au cercle le nombre $MO^2-R^2$. Il ne dépend que du point et du cercle. Par exemple, si ~R=2~ et $MO=6$, la puissance de $M$ vaut ~6^2-2^2=32~. On démontre à la question 2) qu'on la retrouve sur n'importe quelle droite passant par $M$ et coupant le cercle en deux points $A$ et $B$ :

$$\overrightarrow{MA}\cdot\overrightarrow{MB}=MO^2-R^2$$

**Rappel.** Si deux vecteurs non nuls sont colinéaires, leur produit scalaire est égal au produit de leurs normes quand ils ont le même sens, et à l'opposé de ce produit quand ils sont de sens contraires.

1. Pour s'entraîner : calculer la puissance de $M$ quand ~R=5~ et $MO=13$, puis $MO=5$, puis $MO=3$. Dans le cas général, que dit le signe de la puissance sur la position de $M$ ?
2. Démontrer l'égalité $\overrightarrow{MA}\cdot\overrightarrow{MB}=MO^2-R^2$. On utilisera le point $E$ diamétralement opposé à $A$ : on démontrera d'abord que $\overrightarrow{MA}\cdot\overrightarrow{MB}=\overrightarrow{MA}\cdot\overrightarrow{ME}$, sans oublier le cas où $B$ est en $E$, puis on fera apparaître le point $O$.
3. On suppose que $M$ n'est pas sur le cercle. Une deuxième droite passant par $M$ coupe le cercle en $C$ et $D$. Démontrer que $MA\times MB=MC\times MD$, que $M$ soit à l'extérieur ou à l'intérieur du cercle. Si $M$ est à l'extérieur et si une droite passant par $M$ est tangente au cercle en $T$ (elle est alors perpendiculaire à $(OT)$), démontrer que $MT^2=MA\times MB$. **Application**, avec ~R=5~ :
   a. $MO=13$ et $MA=9$ : calculer $MT$, $MB$, $AB$, puis la distance de $O$ à la droite $(AB)$, au centième près ;
   b. $MO=3$ et $MA=2$ : calculer $MB$ et $AB$. Que peut-on dire de la corde $[AB]$ ?
4. On assimile la Terre à une boule de rayon $R=6370$ km. L'œil d'un observateur est en $M$, à une hauteur ~h~ au-dessus de la mer, en km. Le point le plus lointain qu'il voit sur la mer est le point $T$ où une droite passant par $M$ est tangente à la Terre (on néglige la courbure des rayons lumineux dans l'air). Exprimer $MT$ en fonction de ~h~ et de $R$, puis calculer cette distance, au dixième de kilomètre près, du haut d'un phare de ~50~ m et d'un sommet de ~3000~ m.
