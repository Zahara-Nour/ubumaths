Dans un triangle, les trois médianes se coupent en un même point : le centre de gravité. Que devient cette propriété dans l'espace ?

Soit $ABCD$ un **tétraèdre** : ses quatre sommets ne sont pas coplanaires. Une **médiane** du tétraèdre joint un sommet au centre de gravité de la face opposée. On note $A'$, $B'$, $C'$ et $D'$ les centres de gravité des triangles $BCD$, $ACD$, $ABD$ et $ABC$. On note $I$ le milieu de $[CD]$, et on rappelle que $\overrightarrow{BA'}=\dfrac{2}{3}\overrightarrow{BI}$.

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

1. Démontrer que $\overrightarrow{A'B}+\overrightarrow{A'C}+\overrightarrow{A'D}=\vec{0}$. En déduire $\overrightarrow{AA'}$ en fonction de $\overrightarrow{AB}$, $\overrightarrow{AC}$ et $\overrightarrow{AD}$.
2. Soit $G$ le point défini par $\overrightarrow{AG}=\dfrac{3}{4}\overrightarrow{AA'}$. Démontrer que $G$ est le seul point de l'espace tel que :

   $$\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}+\overrightarrow{GD}=\vec{0}$$

3. Démontrer que les quatre médianes du tétraèdre sont concourantes en $G$, et que $G$ est leur seul point commun.
4. Comparer les tétraèdres $A'B'C'D'$ et $ABCD$ : arêtes, volumes, point de concours des médianes.
