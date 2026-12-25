Le théorème de Thalès parle de longueurs. Les vecteurs permettent de le démontrer en quelques lignes, avec sa réciproque.

$ABC$ est un triangle non aplati. Le point $M$ est sur la droite $(AB)$, le point $N$ est sur la droite $(AC)$, et tous deux sont distincts de $A$. On note ~x~ et ~y~ les nombres tels que $\overrightarrow{AM}=x\overrightarrow{AB}$ et $\overrightarrow{AN}=y\overrightarrow{AC}$.

```figure
fenetre: -1 ; 10 ; -1 ; 7
taille: moyenne
description: Un triangle ABC, en bleu. M est sur le segment AB et N est sur le segment AC. Le segment MN est orange.
---
polygone(point(3, 6, visible=faux), point(0, 0, visible=faux), point(9, 0, visible=faux), couleur="bleu", epaisseur=2, opacite_fond=0)
segment(point(1, 2, visible=faux), point(7, 2, visible=faux), couleur="orange", epaisseur=2)
A = point(3, 6, couleur="noir", etiquette="haut")
B = point(0, 0, couleur="noir", etiquette="bas-gauche")
C = point(9, 0, couleur="noir", etiquette="bas-droite")
M = point(1, 2, couleur="orange", etiquette="gauche")
N = point(7, 2, couleur="orange", etiquette="haut-droite")
```

**Un outil.** Si deux vecteurs $\vec{u}$ et $\vec{v}$ ne sont pas colinéaires et si $p\,\vec{u}=q\,\vec{v}$, alors ~p=0~ et ~q=0~.

Par exemple, si $(a-3)\,\vec{u}=(b+1)\,\vec{v}$, alors ~a-3=0~ et ~b+1=0~, donc ~a=3~ et ~b=-1~.

1. Démontrer l'outil. On pourra supposer que ~p~ n'est pas nul et exprimer $\vec{u}$ en fonction de $\vec{v}$.
2. Le théorème et sa réciproque.
   a. On suppose que $(MN)$ est parallèle à $(BC)$. Il existe donc un nombre ~k~ tel que $\overrightarrow{MN}=k\overrightarrow{BC}$. Démontrer que ~x=y=k~. En déduire que, pour les longueurs, $\dfrac{AM}{AB}=\dfrac{AN}{AC}=\dfrac{MN}{BC}$.
   b. On suppose maintenant que ~x=y~. Démontrer que $(MN)$ est parallèle à $(BC)$.
3. On sait seulement que, pour les longueurs, $AM=\dfrac{1}{2}AB$ et $AN=\dfrac{1}{2}AC$. Les droites $(MN)$ et $(BC)$ sont-elles forcément parallèles ? On étudiera tous les cas possibles pour ~x~ et ~y~.
4. Un segment $[AB]$ est tracé. On veut placer un point $R$ tel que $\overrightarrow{AR}=\dfrac{1}{5}\overrightarrow{AB}$, sans rien mesurer. Proposer une construction avec un compas, une règle non graduée et une équerre. La justifier.
