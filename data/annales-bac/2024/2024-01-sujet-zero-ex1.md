L'exercice est constitué de deux parties indépendantes.

**Partie 1**

On considère l'équation différentielle :

$$(E)~:\ y'+y=\mathrm{e}^{-x}$$

1. Soit $u$ la fonction définie sur $\mathbb{R}$ par $u(x)=x\,\mathrm{e}^{-x}$.

   Vérifier que la fonction $u$ est une solution de l'équation différentielle $(E)$.
2. On considère l'équation différentielle $(E')$ : $y'+y=0$.

   Résoudre l'équation différentielle $(E')$ sur $\mathbb{R}.$
3. En déduire toutes les solutions de l'équation différentielle $(E)$ sur $\mathbb{R}$.
4. Déterminer l'unique solution $g$ de l'équation différentielle $(E)$ telle que $g(0)=2$.

**Partie 2**

Dans cette partie, $k$ est un nombre réel fixé que l'on cherche à déterminer.

On considère la fonction $f_k$ définie sur $\mathbb{R}$ par :

$$f_k(x)=(x+k)\,\mathrm{e}^{-x}.$$

Soit $h$ la fonction définie sur $\mathbb{R}$ par :

$$h(x)=\mathrm{e}^{-x}.$$

On note $C_k$ la courbe représentative de la fonction $f_k$ dans un repère orthogonal et $C$ la courbe représentative de la fonction $h$.

On a représenté sur le graphique en fin d'exercice les courbes $C_k$ et $C$ sans indiquer les unités sur les axes ni le nom des courbes.

1. Sur le graphique en fin d'exercice à rendre avec la copie, l'une des courbes est en traits pointillés, l'autre est en trait plein. Laquelle est la courbe $C$ ?
2. En expliquant la démarche utilisée, déterminer la valeur du nombre réel $k$ et placer sur le graphique ci-dessous, à rendre avec la copie, l'unité sur chacun des axes du graphique.

```figure
fenetre: -2.6 ; 4.6 ; -0.6 ; 3.1
taille: grande
description: Deux courbes dans un repère sans unités ni noms. La courbe en trait plein descend, reste au-dessus de l'axe des abscisses et s'en rapproche vers la droite. La courbe en pointillés part de sous l'axe des abscisses, le coupe à gauche de l'origine, monte jusqu'à un maximum situé sur l'autre courbe, puis redescend. Elle coupe l'axe des ordonnées deux fois plus haut que la courbe en trait plein.
---
ax = vecteur(point(-2.5, 0, visible=faux), point(4.5, 0, visible=faux), couleur="noir", epaisseur=1.2)
ay = vecteur(point(0, -0.5, visible=faux), point(0, 3, visible=faux), couleur="noir", epaisseur=1.2)
c = polygone(point(-1.3, 3.669, visible=faux), point(-1.153, 3.166, visible=faux), point(-1.005, 2.732, visible=faux), point(-0.858, 2.357, visible=faux), point(-0.71, 2.034, visible=faux), point(-0.563, 1.755, visible=faux), point(-0.415, 1.514, visible=faux), point(-0.268, 1.307, visible=faux), point(-0.12, 1.127, visible=faux), point(0.027, 0.973, visible=faux), point(0.175, 0.839, visible=faux), point(0.322, 0.724, visible=faux), point(0.47, 0.625, visible=faux), point(0.617, 0.539, visible=faux), point(0.765, 0.465, visible=faux), point(0.912, 0.402, visible=faux), point(1.06, 0.346, visible=faux), point(1.207, 0.299, visible=faux), point(1.355, 0.258, visible=faux), point(1.502, 0.223, visible=faux), point(1.65, 0.192, visible=faux), point(1.797, 0.166, visible=faux), point(1.945, 0.143, visible=faux), point(2.092, 0.123, visible=faux), point(2.24, 0.106, visible=faux), point(2.388, 0.092, visible=faux), point(2.535, 0.079, visible=faux), point(2.682, 0.068, visible=faux), point(2.83, 0.059, visible=faux), point(2.978, 0.051, visible=faux), point(3.125, 0.044, visible=faux), point(3.272, 0.038, visible=faux), point(3.42, 0.033, visible=faux), point(3.567, 0.028, visible=faux), point(3.715, 0.024, visible=faux), point(3.862, 0.021, visible=faux), point(4.01, 0.018, visible=faux), point(4.157, 0.016, visible=faux), point(4.305, 0.014, visible=faux), point(4.452, 0.012, visible=faux), point(4.6, 0.01, visible=faux), point(6, 0.002, visible=faux), point(6, 5, visible=faux), point(-1.3, 5, visible=faux), couleur="rouge", epaisseur=2)
d = polygone(point(-2.2, -1.805, visible=faux), point(-2.064, -0.504, visible=faux), point(-1.928, 0.495, visible=faux), point(-1.792, 1.248, visible=faux), point(-1.656, 1.802, visible=faux), point(-1.52, 2.195, visible=faux), point(-1.384, 2.458, visible=faux), point(-1.248, 2.619, visible=faux), point(-1.112, 2.7, visible=faux), point(-0.976, 2.718, visible=faux), point(-0.84, 2.687, visible=faux), point(-0.704, 2.62, visible=faux), point(-0.568, 2.527, visible=faux), point(-0.432, 2.415, visible=faux), point(-0.296, 2.291, visible=faux), point(-0.16, 2.159, visible=faux), point(-0.024, 2.024, visible=faux), point(0.112, 1.888, visible=faux), point(0.248, 1.754, visible=faux), point(0.384, 1.624, visible=faux), point(0.52, 1.498, visible=faux), point(0.656, 1.378, visible=faux), point(0.792, 1.265, visible=faux), point(0.928, 1.158, visible=faux), point(1.064, 1.057, visible=faux), point(1.2, 0.964, visible=faux), point(1.336, 0.877, visible=faux), point(1.472, 0.797, visible=faux), point(1.608, 0.723, visible=faux), point(1.744, 0.655, visible=faux), point(1.88, 0.592, visible=faux), point(2.016, 0.535, visible=faux), point(2.152, 0.483, visible=faux), point(2.288, 0.435, visible=faux), point(2.424, 0.392, visible=faux), point(2.56, 0.353, visible=faux), point(2.696, 0.317, visible=faux), point(2.832, 0.285, visible=faux), point(2.968, 0.255, visible=faux), point(3.104, 0.229, visible=faux), point(3.24, 0.205, visible=faux), point(3.376, 0.184, visible=faux), point(3.512, 0.164, visible=faux), point(3.648, 0.147, visible=faux), point(3.784, 0.131, visible=faux), point(3.92, 0.117, visible=faux), point(4.056, 0.105, visible=faux), point(4.192, 0.094, visible=faux), point(4.328, 0.083, visible=faux), point(4.464, 0.074, visible=faux), point(4.6, 0.066, visible=faux), point(6, 0.02, visible=faux), point(6, -3, visible=faux), point(-2.2, -3, visible=faux), couleur="vert", epaisseur=2, trait="tirets")
```
