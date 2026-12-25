Dans un triangle, les trois médianes se coupent en un même point : le centre de gravité. Que devient cette propriété dans l'espace ?

Soit $ABCD$ un **tétraèdre** : ses quatre sommets ne sont pas coplanaires. Une **médiane** du tétraèdre joint un sommet au centre de gravité de la face opposée. On note $I$ le milieu de $[CD]$ et $A'$ le centre de gravité du triangle $BCD$. On rappelle que $A'$ est sur la médiane $[BI]$ de ce triangle, avec $\overrightarrow{BA'}=\dfrac{2}{3}\overrightarrow{BI}$.

```figure
fenetre: -0.55 ; 6.55 ; -2.55 ; 4.95
taille: moyenne
description: Un tétraèdre ABCD, de sommet A en haut. I est le milieu de l'arête [CD]. Dans la face BCD, la médiane [BI] est bleue et passe par le centre de gravité A' de cette face. Le segment [AA'] est orange.
---
segment(point(2.4, 4.4, visible=faux), point(0, 0, visible=faux), couleur="noir")
segment(point(2.4, 4.4, visible=faux), point(1.2, -2, visible=faux), couleur="noir")
segment(point(2.4, 4.4, visible=faux), point(6, 0, visible=faux), couleur="noir")
segment(point(0, 0, visible=faux), point(1.2, -2, visible=faux), couleur="noir")
segment(point(0, 0, visible=faux), point(6, 0, visible=faux), couleur="noir", trait="tirets")
segment(point(1.2, -2, visible=faux), point(6, 0, visible=faux), couleur="noir")
segment(point(0, 0, visible=faux), point(3.6, -1, visible=faux), couleur="bleu", trait="tirets")
segment(point(2.4, 4.4, visible=faux), point(2.4, -0.667, visible=faux), couleur="orange", epaisseur=2, trait="tirets")
A = point(2.4, 4.4, couleur="noir", etiquette="haut-gauche")
B = point(0, 0, couleur="noir", etiquette="bas-gauche")
C = point(1.2, -2, couleur="noir", etiquette="bas-gauche")
D = point(6, 0, couleur="noir", etiquette="bas-droite")
I = point(3.6, -1, couleur="noir", etiquette="bas-droite")
A' = point(2.4, -0.667, couleur="noir", etiquette="bas-gauche")
```

1. Le centre de gravité d'une face.
   a. Exprimer $\overrightarrow{A'B}$, puis $\overrightarrow{A'C}+\overrightarrow{A'D}$, en fonction de $\overrightarrow{BI}$. En déduire que $\overrightarrow{A'B}+\overrightarrow{A'C}+\overrightarrow{A'D}=\vec{0}$.
   b. Dans cette égalité, décomposer chaque vecteur en passant par $A$. En déduire :

      $$\overrightarrow{AA'}=\dfrac{1}{3}\left(\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD}\right)$$

2. Le point $G$. On le définit par $\overrightarrow{AG}=\dfrac{3}{4}\overrightarrow{AA'}$.
   a. Exprimer $\overrightarrow{AG}$ en fonction de $\overrightarrow{AB}$, $\overrightarrow{AC}$ et $\overrightarrow{AD}$.
   b. Démontrer que $\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}+\overrightarrow{GD}=\vec{0}$.
3. Les quatre médianes.
   a. Soit $P$ un point tel que $\overrightarrow{PA}+\overrightarrow{PB}+\overrightarrow{PC}+\overrightarrow{PD}=\vec{0}$. Démontrer que $P=G$.
   b. Soit $B'$ le centre de gravité du triangle $ACD$ et $H$ le point défini par $\overrightarrow{BH}=\dfrac{3}{4}\overrightarrow{BB'}$. Expliquer pourquoi $H=G$. Que peut-on dire des deux autres médianes ? Comparer la position de $G$ sur chaque médiane avec le cas du triangle.
   c. Démontrer que $A'$ n'est pas sur la droite $(AB)$. En déduire que $G$ est le seul point commun aux quatre médianes.
4. Le petit tétraèdre. On note aussi $C'$ et $D'$ les centres de gravité des triangles $ABD$ et $ABC$.
   a. Exprimer $\overrightarrow{AB'}$ en fonction de $\overrightarrow{AC}$ et $\overrightarrow{AD}$. En déduire que $\overrightarrow{A'B'}=-\dfrac{1}{3}\overrightarrow{AB}$.
   b. Comparer les arêtes du tétraèdre $A'B'C'D'$ à celles de $ABCD$ : directions et longueurs. Par quel nombre le volume est-il divisé ?
   c. Démontrer que $\overrightarrow{GA'}=-\dfrac{1}{3}\overrightarrow{GA}$. En déduire que les médianes du petit tétraèdre se coupent aussi en $G$.
