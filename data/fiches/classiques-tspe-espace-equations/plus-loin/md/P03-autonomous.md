Comment un téléphone sait-il où il se trouve ? Il écoute des satellites. Chacun envoie sans arrêt sa position et l'heure. Le récepteur mesure la durée du trajet du signal, qui avance à la vitesse de la lumière, environ $300\,000$ km/s. Il en déduit sa distance au satellite.

**Une sphère par satellite.** Le récepteur $M$ est alors sur une **sphère** centrée sur le satellite : l'ensemble des points situés à une distance donnée de ce satellite. Dans un repère orthonormé, soit $S(a\,;b\,;c)$ un point et $r$ un nombre strictement positif. Une distance est positive, donc $SM=r$ équivaut à $SM^2=r^2$. Le point $M(x\,;y\,;z)$ est donc sur la sphère de centre $S$ et de rayon $r$ si et seulement si :

$$(x-a)^2+(y-b)^2+(z-c)^2=r^2$$

```figure
fenetre: -3 ; 2.9 ; -1.8 ; 2.2
taille: moyenne
description: Schéma dans un plan : deux cercles centrés sur les satellites S1 et S2 se coupent en deux points. L'un est le récepteur M, l'autre est marqué d'un point d'interrogation.
---
cercle(point(-1.1, 0.3, visible=faux), rayon=1.7, couleur="bleu", epaisseur=2)
cercle(point(1.2, -0.1, visible=faux), rayon=1.5, couleur="orange", epaisseur=2)
segment(point(-1.1, 0.3, visible=faux), point(0.372, 1.151, visible=faux), couleur="bleu", trait="tirets")
segment(point(1.2, -0.1, visible=faux), point(0.372, 1.151, visible=faux), couleur="orange", trait="tirets")
Q1 = point(-1.1, 0.3, couleur="noir", etiquette="aucune")
texte(-1.394, 0.47, "S₁")
Q2 = point(1.2, -0.1, couleur="noir", etiquette="aucune")
texte(1.259, -0.435, "S₂")
M = point(0.372, 1.151, couleur="noir", etiquette="aucune")
texte(0.457, 1.469, "M")
K = point(-0.002, -0.998, couleur="noir", etiquette="aucune")
texte(-0.031, -1.326, "?")
```

**Les données.** L'unité est le millier de kilomètres. Les positions sont simplifiées pour le calcul : le récepteur est au sol, et le sol est près de $z=0$. Les satellites sont $S_1(1\,;2\,;20)$, $S_2(17\,;2\,;12)$, $S_3(1\,;17\,;20)$ et $S_4(-14\,;2\,;20)$.

1. **Trois satellites.** On suppose d'abord que l'horloge du récepteur est parfaitement à l'heure. Les signaux de $S_1$, $S_2$ et $S_3$ arrivent après $\dfrac{1}{15}$ s, $\dfrac{1}{15}$ s et $\dfrac{1}{12}$ s de trajet. Écrire les équations des trois sphères. En les soustrayant deux à deux, démontrer que le récepteur est sur une droite, dont on donnera une représentation paramétrique. En déduire sa position.
2. **Une horloge décalée.** Les horloges des satellites sont extrêmement précises, pas celle du récepteur. Son décalage est le même pour tous les satellites : toutes les distances affichées sont donc fausses de la même quantité $b$. La distance réelle est la distance affichée moins $b$. Ce nombre $b$, positif ou négatif, est inconnu. De combien de mètres se trompe-t-on sur une distance quand l'horloge du récepteur est décalée d'un millionième de seconde ? Le récepteur affiche maintenant les distances $23$, $23$, $28$ et $28$ pour $S_1$, $S_2$, $S_3$ et $S_4$. Écrire quatre équations, puis exprimer $x$, $y$ et $z$ en fonction de $b$.
3. **La position et l'heure.** Déterminer la position du récepteur et le décalage de son horloge, en secondes. On pourra poser $b=3s$. Pourquoi un quatrième satellite est-il nécessaire ?
