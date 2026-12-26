Le théorème de Thalès parle de longueurs. Les vecteurs permettent de le démontrer en quelques lignes, avec sa réciproque. Ils évitent aussi un piège.

Dans tout l'exercice, $ABC$ est un triangle non aplati. Le point $M$ est sur la droite $(AB)$, le point $N$ est sur la droite $(AC)$, et tous deux sont distincts de $A$.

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

1. Un exemple. Sur la figure, $\overrightarrow{AM}=\dfrac{2}{3}\overrightarrow{AB}$ et $\overrightarrow{AN}=\dfrac{2}{3}\overrightarrow{AC}$.
   a. Écrire $\overrightarrow{MN}=\overrightarrow{MA}+\overrightarrow{AN}$. En déduire que $\overrightarrow{MN}=\dfrac{2}{3}\overrightarrow{BC}$.
   b. Que peut-on en déduire pour les droites $(MN)$ et $(BC)$ ? Pour les longueurs, donner la valeur des rapports $\dfrac{AM}{AB}$, $\dfrac{AN}{AC}$ et $\dfrac{MN}{BC}$.
2. Un outil. Soit $\vec{u}$ et $\vec{v}$ deux vecteurs **non colinéaires**, et ~p~ et ~q~ deux nombres tels que $p\,\vec{u}=q\,\vec{v}$. On veut montrer que ~p=0~ et ~q=0~.
   a. On suppose que ~p~ n'est pas nul. Exprimer $\vec{u}$ en fonction de $\vec{v}$. Pourquoi est-ce impossible ?
   b. On a donc ~p=0~. En déduire que ~q=0~.
   c. Un exemple : trouver les nombres ~a~ et ~b~ tels que $(a-3)\,\vec{u}=(b+1)\,\vec{v}$.
3. Le théorème. On note ~x~ et ~y~ les nombres tels que $\overrightarrow{AM}=x\overrightarrow{AB}$ et $\overrightarrow{AN}=y\overrightarrow{AC}$. On suppose que $(MN)$ est parallèle à $(BC)$.
   a. Pourquoi existe-t-il un nombre ~k~ tel que $\overrightarrow{MN}=k\overrightarrow{BC}$ ? En passant par $A$, montrer que $y\overrightarrow{AC}-x\overrightarrow{AB}=k\overrightarrow{AC}-k\overrightarrow{AB}$.
   b. En déduire que $(y-k)\overrightarrow{AC}=(x-k)\overrightarrow{AB}$, puis que ~x=y=k~.
   c. En déduire que, pour les longueurs, $\dfrac{AM}{AB}=\dfrac{AN}{AC}=\dfrac{MN}{BC}$.
4. La réciproque. On suppose maintenant que ~x=y~.
   a. Montrer que $\overrightarrow{MN}=x\overrightarrow{BC}$. Conclure.
   b. Tracer une figure avec $x=y=-\dfrac{1}{2}$. Où est le point $A$ par rapport à $M$ et $B$ ? À quoi reconnaît-on cette situation sur le signe de ~x~ ?
5. Le piège. On prend $x=\dfrac{1}{2}$ et $y=-\dfrac{1}{2}$.
   a. Vérifier que, pour les longueurs, $\dfrac{AM}{AB}=\dfrac{AN}{AC}$. Tracer une figure. Les droites $(MN)$ et $(BC)$ semblent-elles parallèles ?
   b. On suppose que $\overrightarrow{MN}=k\overrightarrow{BC}$. Montrer que :

      $$\left(-\dfrac{1}{2}-k\right)\overrightarrow{AC}=\left(\dfrac{1}{2}-k\right)\overrightarrow{AB}$$

      Conclure.
   c. Au collège, la réciproque demande aussi que les points soient « dans le même ordre ». Que devient cette condition pour ~x~ et ~y~ ?
6. Une application : partager un segment $[AB]$ en trois parties égales, sans le mesurer.
   a. Tracer un segment $[AB]$, puis une demi-droite d'origine $A$ qui ne passe pas par $B$. Avec un compas, y placer $E$, $F$ et $G$ tels que $\overrightarrow{AE}=\overrightarrow{EF}=\overrightarrow{FG}$. Tracer $(GB)$. La parallèle à $(GB)$ passant par $E$ coupe $[AB]$ en $R$. Celle qui passe par $F$ coupe $[AB]$ en $T$.
   b. Montrer que $\overrightarrow{AR}=\dfrac{1}{3}\overrightarrow{AB}$ et $\overrightarrow{AT}=\dfrac{2}{3}\overrightarrow{AB}$. Conclure.
