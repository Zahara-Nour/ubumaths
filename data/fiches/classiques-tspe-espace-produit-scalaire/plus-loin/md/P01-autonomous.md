Dans un plan, un seul cercle passe par trois points non alignés. Dans l'espace, combien de sphères passent par les quatre sommets d'un tétraèdre ? On va démontrer qu'il y en a toujours une et une seule, puis la trouver sur des exemples.

**Rappels.** La **sphère** de centre $\Omega$ et de rayon $r$ est l'ensemble des points situés à la distance $r$ de $\Omega$. Le plan passant par un point $K$ et de vecteur normal $\vec{n}$ est l'ensemble des points $M$ tels que $\overrightarrow{KM}\cdot\vec{n}=0$.

**Définition.** Le **plan médiateur** d'un segment $[AB]$ est le plan passant par le milieu $I$ de $[AB]$ et de vecteur normal $\overrightarrow{AB}$.

```figure
fenetre: -2.716 ; 2.716 ; -2.046 ; 2.046
taille: moyenne
description: Un segment [AB] de milieu I et, vue en perspective, une partie du plan passant par I et perpendiculaire à (AB). Un point M de ce plan est relié à A et à B. Les parties des segments situées derrière le plan sont en tirets.
---
polygone(point(-1.261, -1.073, visible=faux), point(1.261, -1.746, visible=faux), point(1.261, 1.073, visible=faux), point(-1.261, 1.746, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.12)
segment(point(0, 0, visible=faux), point(-2.216, -0.97, visible=faux), couleur="noir", epaisseur=2)
segment(point(0, 0, visible=faux), point(1.261, 0.552, visible=faux), couleur="noir", epaisseur=2, trait="tirets")
segment(point(1.261, 0.552, visible=faux), point(2.216, 0.97, visible=faux), couleur="noir", epaisseur=2)
segment(point(0.394, 0.834, visible=faux), point(-2.216, -0.97, visible=faux), couleur="orange", epaisseur=2)
segment(point(0.394, 0.834, visible=faux), point(1.261, 0.899, visible=faux), couleur="orange", epaisseur=2, trait="tirets")
segment(point(1.261, 0.899, visible=faux), point(2.216, 0.97, visible=faux), couleur="orange", epaisseur=2)
A = point(2.216, 0.97, couleur="noir", etiquette="aucune")
texte(2.333, 1.29, "A")
B = point(-2.216, -0.97, couleur="noir", etiquette="aucune")
texte(-2.457, -0.73, "B")
I = point(0, 0, couleur="noir", etiquette="aucune")
texte(0.144, -0.308, "I")
M = point(0.394, 0.834, couleur="noir", etiquette="aucune")
texte(0.115, 1.029, "M")
```

Dans tout l'exercice, $ABCD$ est un tétraèdre : ses quatre sommets ne sont pas dans un même plan.

1. **Une sphère et une seule.** Démontrer que le plan médiateur de $[AB]$ est l'ensemble des points $M$ tels que $MA=MB$. En déduire qu'une seule sphère passe par $A$, $B$, $C$ et $D$ : on l'appelle la **sphère circonscrite** au tétraèdre. On pourra couper les plans médiateurs de $[AB]$ et de $[AC]$, puis étudier la position de leur intersection par rapport au plan médiateur de $[AD]$.
2. **Un exemple.** Dans un repère orthonormé, on donne $A(0\,;0\,;0)$, $B(4\,;0\,;0)$, $C(6\,;6\,;0)$ et $D(0\,;2\,;6)$. On admet que ces points sont les sommets d'un tétraèdre. Démontrer que $MA=MB$ équivaut à $\overrightarrow{AM}\cdot\overrightarrow{AB}=\dfrac{AB^2}{2}$, puis déterminer le centre et le rayon de la sphère circonscrite à $ABCD$.
3. **Le tétraèdre régulier.** Un tétraèdre est **régulier** quand ses six arêtes ont la même longueur $a$. Démontrer que le rayon de sa sphère circonscrite est $\dfrac{a\sqrt{6}}{4}$. On pourra choisir quatre sommets d'un cube d'arête $c$ qui forment un tétraèdre régulier.
4. **Le point de Monge.** Ce point porte le nom de Gaspard Monge, fondateur de la géométrie descriptive. $ABCD$ est de nouveau un tétraèdre quelconque et $\Omega$ est le centre de sa sphère circonscrite. On définit le point $N$ par :

   $$\overrightarrow{\Omega N}=\dfrac{1}{2}\left(\overrightarrow{\Omega A}+\overrightarrow{\Omega B}+\overrightarrow{\Omega C}+\overrightarrow{\Omega D}\right)$$

   À chaque arête, on associe le plan qui passe par son milieu et qui est orthogonal à l'arête opposée, celle qui n'a aucun sommet en commun avec elle. Démontrer que $N$ est dans ces six plans. Calculer les coordonnées de $N$ pour le tétraèdre de la question 2), puis vérifier le résultat pour l'arête $[AB]$.
