Un jardinier veut tracer un massif ovale. Il plante deux piquets $F(4\,;0)$ et $F'(-4\,;0)$, et noue à chacun une extrémité d'une corde de longueur ~10~ (repère orthonormé, unité : ~1~ m). Puis il déplace un crayon $M$ en gardant toujours la corde tendue : $MF+MF'=10$. Quelle courbe obtient-il ?

```figure
fenetre: -6.2 ; 6.2 ; -1.2 ; 3.4
axes: oui
graduations: non
description: Deux piquets F et F′ sur l'axe des abscisses, en 4 et en −4. Le crayon M tend la corde : elle forme les segments [F′M] et [MF].
---
F = point(4, 0, etiquette="bas")
F' = point(-4, 0, etiquette="bas")
M = point(3, 2.4, couleur="bleu", etiquette="haut-droite")
O = point(0, 0, etiquette="bas-gauche")
segment(F', M, couleur="orange")
segment(M, F, couleur="orange")
texte(-1.2, 1.65, "corde", couleur="orange")
```

**Un objet nouveau : l'ellipse**

Soit $F$ et $F'$ deux points distincts et ~a~ un réel tel que $2a>FF'$. L'**ellipse** de **foyers** $F$ et $F'$ associée à ~a~ est l'ensemble des points $M$ du plan tels que $MF+MF'=2a$.

**Exemple.** Ici $FF'=8$ et ~2a=10~, donc ~a=5~. Pour $M(4\,;1.8)$, on calcule $MF=1.8$ et $MF'=\sqrt{8^2+1.8^2}=\sqrt{67.24}=8.2$. La somme vaut ~10~ : $M$ est sur l'ellipse. Pour $N(4\,;2)$, $NF=2$ et $NF'=\sqrt{68}\approx8.25$ : la somme n'est pas égale à ~10~, $N$ n'est pas sur l'ellipse.

1. Les premiers points.
   a. Soit $M(x\,;0)$ un point de l'axe des abscisses. Que vaut $MF+MF'$ si ~-4<=x<=4~ ? Exprimer cette somme en fonction de ~x~ si ~x>4~, puis si ~x< -4~. En déduire les points de l'ellipse situés sur cet axe.
   b. Déterminer les points de l'ellipse situés sur l'axe des ordonnées.
2. Une équation. Soit $M(x\,;y)$ un point de l'ellipse.
   a. Exprimer $MF^2$ et $MF'^2$ en fonction de ~x~ et ~y~, puis vérifier que $MF'^2-MF^2=16x$.
   b. En factorisant $MF'^2-MF^2$, montrer que $MF'-MF=\dfrac{8x}{5}$. En déduire que $MF=5-\dfrac{4x}{5}$ et $MF'=5+\dfrac{4x}{5}$.
   c. En écrivant $MF^2$ de deux façons, démontrer que $\dfrac{x^2}{25}+\dfrac{y^2}{9}=1$.
   d. Réciproquement, soit $M(x\,;y)$ un point tel que $\dfrac{x^2}{25}+\dfrac{y^2}{9}=1$. Justifier que ~-5<=x<=5~, démontrer que $MF^2=\left(5-\dfrac{4x}{5}\right)^2$, puis que $MF+MF'=10$. Conclure.
3. Le cas général. Soit ~a~ et ~c~ deux réels tels que ~0<c<a~, et l'ellipse des points $M$ tels que $MF+MF'=2a$, avec $F(c\,;0)$ et $F'(-c\,;0)$. On pose $b=\sqrt{a^2-c^2}$.
   a. En reprenant la question 2), démontrer que $MF=a-\dfrac{cx}{a}$ pour tout point $M(x\,;y)$ de l'ellipse, puis que l'ellipse a pour équation $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$.
   b. Déterminer les points de l'ellipse situés sur les axes. En déduire, en fonction de ~a~ et ~b~, la longueur et la largeur de l'ellipse.
   c. Le jardinier veut un massif de ~4~ m de long sur ~2.4~ m de large. À quelle distance l'un de l'autre doit-il planter les piquets ? Quelle longueur de corde faut-il entre les deux piquets ?
4. Un cercle aplati. On revient à l'ellipse d'équation $\dfrac{x^2}{25}+\dfrac{y^2}{9}=1$. Soit $\mathcal{C}$ le cercle de centre $O$ et de rayon ~5~.
   a. Soit $P(x\,;y)$ un point du plan et $Q\left(x\,;\dfrac{3y}{5}\right)$. Démontrer que $P$ est sur $\mathcal{C}$ si et seulement si $Q$ est sur l'ellipse. Comment obtient-on l'ellipse à partir du cercle ?
   b. On découpe le disque de rayon ~5~ en bandes verticales très fines, presque rectangulaires. Que deviennent la largeur et la hauteur de chaque bande quand on aplatit le disque ? On admet que l'aire de l'intérieur de l'ellipse s'obtient ainsi. Calculer cette aire, en m², au dixième près.
5. Une comète. L'orbite de la comète de Halley est à peu près une ellipse dont le Soleil occupe un foyer $F$, avec $a\approx17.8$ et $c\approx17.2$. L'unité est l'unité astronomique (ua), la distance moyenne de la Terre au Soleil. On choisit le repère comme à la question 3) : le Soleil est en $F(c\,;0)$.

   Source : NASA, Jet Propulsion Laboratory, Small-Body Database ; valeurs arrondies.

   a. Avec la formule $MF=a-\dfrac{cx}{a}$, déterminer entre quelles valeurs varie $MF$ quand $M$ parcourt l'ellipse.
   b. Calculer la plus petite et la plus grande distance de la comète au Soleil.
