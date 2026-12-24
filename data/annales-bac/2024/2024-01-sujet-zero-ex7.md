On considère les fonctions $f_k$ définies sur $\mathbb{R}$ par :

$$f_k(x)=x+k\,\mathrm{e}^{-x},$$

où $k$ est un réel strictement positif.

1. On s'intéresse dans cette question au cas $k=0{,}5$, donc à la fonction $f_{0{,}5}$ définie sur $\mathbb{R}$ par :

   $$f_{0{,}5}(x)=x+0{,}5\,\mathrm{e}^{-x}.$$

   1. Montrer que la dérivée de $f_{0{,}5}$, notée $f'_{0{,}5},$ vérifie $f'_{0{,}5}(x)=1-0{,}5\,\mathrm{e}^{-x}$.
   2. Montrer que la fonction $f_{0{,}5}$ admet un minimum en $\ln(0{,}5)$.

Soit $k$ un réel strictement positif. On donne le tableau de variations de la fonction $f_k$.

```variation
variable: x
domain: -inf, \ln k, +inf

variation: f_k(x)
  -inf: +inf, top
  \ln k: f_k(\ln k), bottom
  +inf: +inf, top
```

2. Montrer que pour tout réel positif $k$, $f_k(\ln k)=\ln k+1$.

On note $\mathcal{C}_k$ la courbe représentative de la fonction $f_k$ dans un plan muni d'un repère orthonormé.

On note $A_k$ le point de la courbe $\mathcal{C}_k$ d'abscisse $\ln k$.

On a représenté ci-dessous quelques courbes $\mathcal{C}_k$ pour différentes valeurs de $k$.

```figure
fenetre: -4.3 ; 9 ; -0.8 ; 9
taille: grande
description: Dix courbes, pour k = 0,5, puis 1, puis 1,5, et ainsi de suite jusqu'à 5. Chacune descend très vite, atteint un minimum, puis remonte et se rapproche des autres, comme une droite. Plus k est grand, plus la courbe est à droite et haute. Un point noir marque le minimum de chaque courbe : A0,5 à gauche de l'axe des ordonnées, A1 sur cet axe en (0 ; 1), A1,5 un peu à droite, et ainsi de suite jusqu'à A5, près de (1,6 ; 2,6).
---
ax = vecteur(point(-4.2, 0, visible=faux), point(8.9, 0, visible=faux), couleur="noir", epaisseur=1)
ay = vecteur(point(0, 0, visible=faux), point(0, 8.9, visible=faux), couleur="noir", epaisseur=1)
c0 = polygone(point(-3.246, 9.6, visible=faux), point(-3.064, 7.641, visible=faux), point(-2.881, 6.039, visible=faux), point(-2.699, 4.734, visible=faux), point(-2.517, 3.677, visible=faux), point(-2.334, 2.827, visible=faux), point(-2.152, 2.149, visible=faux), point(-1.97, 1.614, visible=faux), point(-1.787, 1.199, visible=faux), point(-1.605, 0.884, visible=faux), point(-1.423, 0.651, visible=faux), point(-1.24, 0.488, visible=faux), point(-1.058, 0.382, visible=faux), point(-0.876, 0.325, visible=faux), point(-0.693, 0.307, visible=faux), point(-0.293, 0.377, visible=faux), point(0.107, 0.556, visible=faux), point(0.507, 0.808, visible=faux), point(0.907, 1.109, visible=faux), point(1.307, 1.442, visible=faux), point(1.707, 1.798, visible=faux), point(2.107, 2.168, visible=faux), point(2.907, 2.934, visible=faux), point(3.907, 3.917, visible=faux), point(11, 11.0, visible=faux), point(11, 12, visible=faux), point(-3.246, 12, visible=faux), couleur="rouge", epaisseur=1.5)
c1 = polygone(point(-2.493, 9.6, visible=faux), point(-2.315, 7.806, visible=faux), point(-2.137, 6.333, visible=faux), point(-1.958, 5.13, visible=faux), point(-1.78, 4.152, visible=faux), point(-1.602, 3.362, visible=faux), point(-1.424, 2.731, visible=faux), point(-1.246, 2.231, visible=faux), point(-1.068, 1.842, visible=faux), point(-0.89, 1.545, visible=faux), point(-0.712, 1.326, visible=faux), point(-0.534, 1.172, visible=faux), point(-0.356, 1.072, visible=faux), point(-0.178, 1.017, visible=faux), point(0.0, 1.0, visible=faux), point(0.4, 1.07, visible=faux), point(0.8, 1.249, visible=faux), point(1.2, 1.501, visible=faux), point(1.6, 1.802, visible=faux), point(2.0, 2.135, visible=faux), point(2.4, 2.491, visible=faux), point(2.8, 2.861, visible=faux), point(3.6, 3.627, visible=faux), point(4.6, 4.61, visible=faux), point(11, 11.0, visible=faux), point(11, 12, visible=faux), point(-2.493, 12, visible=faux), couleur="rouge", epaisseur=1.5)
c2 = polygone(point(-2.05, 9.6, visible=faux), point(-1.874, 7.901, visible=faux), point(-1.699, 6.504, visible=faux), point(-1.524, 5.36, visible=faux), point(-1.348, 4.428, visible=faux), point(-1.173, 3.674, visible=faux), point(-0.998, 3.07, visible=faux), point(-0.822, 2.591, visible=faux), point(-0.647, 2.217, visible=faux), point(-0.471, 1.932, visible=faux), point(-0.296, 1.721, visible=faux), point(-0.121, 1.572, visible=faux), point(0.055, 1.475, visible=faux), point(0.23, 1.422, visible=faux), point(0.405, 1.405, visible=faux), point(0.805, 1.476, visible=faux), point(1.205, 1.655, visible=faux), point(1.605, 1.907, visible=faux), point(2.005, 2.207, visible=faux), point(2.405, 2.541, visible=faux), point(2.805, 2.896, visible=faux), point(3.205, 3.266, visible=faux), point(4.005, 4.033, visible=faux), point(5.005, 5.016, visible=faux), point(11, 11.0, visible=faux), point(11, 12, visible=faux), point(-2.05, 12, visible=faux), couleur="rouge", epaisseur=1.5)
c3 = polygone(point(-1.735, 9.6, visible=faux), point(-1.561, 7.969, visible=faux), point(-1.388, 6.625, visible=faux), point(-1.214, 5.523, visible=faux), point(-1.041, 4.623, visible=faux), point(-0.868, 3.895, visible=faux), point(-0.694, 3.31, visible=faux), point(-0.521, 2.846, visible=faux), point(-0.347, 2.483, visible=faux), point(-0.174, 2.206, visible=faux), point(-0.001, 2.001, visible=faux), point(0.173, 1.855, visible=faux), point(0.346, 1.761, visible=faux), point(0.52, 1.709, visible=faux), point(0.693, 1.693, visible=faux), point(1.093, 1.763, visible=faux), point(1.493, 1.942, visible=faux), point(1.893, 2.194, visible=faux), point(2.293, 2.495, visible=faux), point(2.693, 2.828, visible=faux), point(3.093, 3.184, visible=faux), point(3.493, 3.554, visible=faux), point(4.293, 4.32, visible=faux), point(5.293, 5.303, visible=faux), point(11, 11.0, visible=faux), point(11, 12, visible=faux), point(-1.735, 12, visible=faux), couleur="rouge", epaisseur=1.5)
c4 = polygone(point(-1.49, 9.6, visible=faux), point(-1.318, 8.021, visible=faux), point(-1.146, 6.718, visible=faux), point(-0.974, 5.648, visible=faux), point(-0.802, 4.774, visible=faux), point(-0.63, 4.066, visible=faux), point(-0.459, 3.496, visible=faux), point(-0.287, 3.043, visible=faux), point(-0.115, 2.689, visible=faux), point(0.057, 2.418, visible=faux), point(0.229, 2.217, visible=faux), point(0.401, 2.075, visible=faux), point(0.573, 1.983, visible=faux), point(0.744, 1.932, visible=faux), point(0.916, 1.916, visible=faux), point(1.316, 1.987, visible=faux), point(1.716, 2.166, visible=faux), point(2.116, 2.417, visible=faux), point(2.516, 2.718, visible=faux), point(2.916, 3.052, visible=faux), point(3.316, 3.407, visible=faux), point(3.716, 3.777, visible=faux), point(4.516, 4.544, visible=faux), point(5.516, 5.526, visible=faux), point(11, 11.0, visible=faux), point(11, 12, visible=faux), point(-1.49, 12, visible=faux), couleur="rouge", epaisseur=1.5)
c5 = polygone(point(-1.289, 9.6, visible=faux), point(-1.119, 8.063, visible=faux), point(-0.948, 6.794, visible=faux), point(-0.777, 5.751, visible=faux), point(-0.607, 4.897, visible=faux), point(-0.436, 4.205, visible=faux), point(-0.266, 3.648, visible=faux), point(-0.095, 3.205, visible=faux), point(0.075, 2.858, visible=faux), point(0.246, 2.592, visible=faux), point(0.416, 2.395, visible=faux), point(0.587, 2.255, visible=faux), point(0.758, 2.164, visible=faux), point(0.928, 2.114, visible=faux), point(1.099, 2.099, visible=faux), point(1.499, 2.169, visible=faux), point(1.899, 2.348, visible=faux), point(2.299, 2.6, visible=faux), point(2.699, 2.901, visible=faux), point(3.099, 3.234, visible=faux), point(3.499, 3.589, visible=faux), point(3.899, 3.959, visible=faux), point(4.699, 4.726, visible=faux), point(5.699, 5.709, visible=faux), point(11, 11.0, visible=faux), point(11, 12, visible=faux), point(-1.289, 12, visible=faux), couleur="rouge", epaisseur=1.5)
c6 = polygone(point(-1.119, 9.6, visible=faux), point(-0.95, 8.099, visible=faux), point(-0.78, 6.858, visible=faux), point(-0.611, 5.837, visible=faux), point(-0.442, 5.001, visible=faux), point(-0.272, 4.322, visible=faux), point(-0.103, 3.776, visible=faux), point(0.067, 3.341, visible=faux), point(0.236, 3.0, visible=faux), point(0.406, 2.739, visible=faux), point(0.575, 2.544, visible=faux), point(0.744, 2.407, visible=faux), point(0.914, 2.317, visible=faux), point(1.083, 2.268, visible=faux), point(1.253, 2.253, visible=faux), point(1.653, 2.323, visible=faux), point(2.053, 2.502, visible=faux), point(2.453, 2.754, visible=faux), point(2.853, 3.055, visible=faux), point(3.253, 3.388, visible=faux), point(3.653, 3.743, visible=faux), point(4.053, 4.114, visible=faux), point(4.853, 4.88, visible=faux), point(5.853, 5.863, visible=faux), point(11, 11.0, visible=faux), point(11, 12, visible=faux), point(-1.119, 12, visible=faux), couleur="rouge", epaisseur=1.5)
c7 = polygone(point(-0.972, 9.6, visible=faux), point(-0.803, 8.13, visible=faux), point(-0.635, 6.913, visible=faux), point(-0.467, 5.912, visible=faux), point(-0.298, 5.091, visible=faux), point(-0.13, 4.424, visible=faux), point(0.039, 3.887, visible=faux), point(0.207, 3.459, visible=faux), point(0.376, 3.123, visible=faux), point(0.544, 2.866, visible=faux), point(0.713, 2.674, visible=faux), point(0.881, 2.538, visible=faux), point(1.049, 2.45, visible=faux), point(1.218, 2.401, visible=faux), point(1.386, 2.386, visible=faux), point(1.786, 2.457, visible=faux), point(2.186, 2.636, visible=faux), point(2.586, 2.887, visible=faux), point(2.986, 3.188, visible=faux), point(3.386, 3.522, visible=faux), point(3.786, 3.877, visible=faux), point(4.186, 4.247, visible=faux), point(4.986, 5.014, visible=faux), point(5.986, 5.996, visible=faux), point(11, 11.0, visible=faux), point(11, 12, visible=faux), point(-0.972, 12, visible=faux), couleur="rouge", epaisseur=1.5)
c8 = polygone(point(-0.842, 9.6, visible=faux), point(-0.674, 8.157, visible=faux), point(-0.507, 6.962, visible=faux), point(-0.339, 5.977, visible=faux), point(-0.172, 5.17, visible=faux), point(-0.004, 4.514, visible=faux), point(0.164, 3.984, visible=faux), point(0.331, 3.563, visible=faux), point(0.499, 3.232, visible=faux), point(0.666, 2.978, visible=faux), point(0.834, 2.789, visible=faux), point(1.001, 2.655, visible=faux), point(1.169, 2.567, visible=faux), point(1.337, 2.519, visible=faux), point(1.504, 2.504, visible=faux), point(1.904, 2.574, visible=faux), point(2.304, 2.753, visible=faux), point(2.704, 3.005, visible=faux), point(3.104, 3.306, visible=faux), point(3.504, 3.639, visible=faux), point(3.904, 3.995, visible=faux), point(4.304, 4.365, visible=faux), point(5.104, 5.131, visible=faux), point(6.104, 6.114, visible=faux), point(11, 11.0, visible=faux), point(11, 12, visible=faux), point(-0.842, 12, visible=faux), couleur="rouge", epaisseur=1.5)
c9 = polygone(point(-0.725, 9.6, visible=faux), point(-0.558, 8.181, visible=faux), point(-0.392, 7.005, visible=faux), point(-0.225, 6.036, visible=faux), point(-0.058, 5.241, visible=faux), point(0.109, 4.594, visible=faux), point(0.275, 4.072, visible=faux), point(0.442, 3.655, visible=faux), point(0.609, 3.329, visible=faux), point(0.776, 3.078, visible=faux), point(0.942, 2.891, visible=faux), point(1.109, 2.758, visible=faux), point(1.276, 2.672, visible=faux), point(1.443, 2.624, visible=faux), point(1.609, 2.609, visible=faux), point(2.009, 2.68, visible=faux), point(2.409, 2.859, visible=faux), point(2.809, 3.111, visible=faux), point(3.209, 3.411, visible=faux), point(3.609, 3.745, visible=faux), point(4.009, 4.1, visible=faux), point(4.409, 4.47, visible=faux), point(5.209, 5.237, visible=faux), point(6.209, 6.219, visible=faux), point(11, 11.0, visible=faux), point(11, 12, visible=faux), point(-0.725, 12, visible=faux), couleur="rouge", epaisseur=1.5)
texte(-4, -0.45, "−4")
g0 = segment(point(-4, -0.1, visible=faux), point(-4, 0.1, visible=faux), couleur="noir", epaisseur=1)
texte(-3, -0.45, "−3")
g1 = segment(point(-3, -0.1, visible=faux), point(-3, 0.1, visible=faux), couleur="noir", epaisseur=1)
texte(-2, -0.45, "−2")
g2 = segment(point(-2, -0.1, visible=faux), point(-2, 0.1, visible=faux), couleur="noir", epaisseur=1)
texte(-1, -0.45, "−1")
g3 = segment(point(-1, -0.1, visible=faux), point(-1, 0.1, visible=faux), couleur="noir", epaisseur=1)
texte(0, -0.45, "0")
texte(1, -0.45, "1")
g5 = segment(point(1, -0.1, visible=faux), point(1, 0.1, visible=faux), couleur="noir", epaisseur=1)
texte(2, -0.45, "2")
g6 = segment(point(2, -0.1, visible=faux), point(2, 0.1, visible=faux), couleur="noir", epaisseur=1)
texte(3, -0.45, "3")
g7 = segment(point(3, -0.1, visible=faux), point(3, 0.1, visible=faux), couleur="noir", epaisseur=1)
texte(4, -0.45, "4")
g8 = segment(point(4, -0.1, visible=faux), point(4, 0.1, visible=faux), couleur="noir", epaisseur=1)
texte(5, -0.45, "5")
g9 = segment(point(5, -0.1, visible=faux), point(5, 0.1, visible=faux), couleur="noir", epaisseur=1)
texte(6, -0.45, "6")
g10 = segment(point(6, -0.1, visible=faux), point(6, 0.1, visible=faux), couleur="noir", epaisseur=1)
texte(7, -0.45, "7")
g11 = segment(point(7, -0.1, visible=faux), point(7, 0.1, visible=faux), couleur="noir", epaisseur=1)
texte(8, -0.45, "8")
g12 = segment(point(8, -0.1, visible=faux), point(8, 0.1, visible=faux), couleur="noir", epaisseur=1)
h1 = segment(point(-0.1, 1, visible=faux), point(0.1, 1, visible=faux), couleur="noir", epaisseur=1)
texte(-0.3, 1, "1")
h2 = segment(point(-0.1, 2, visible=faux), point(0.1, 2, visible=faux), couleur="noir", epaisseur=1)
texte(-0.3, 2, "2")
h3 = segment(point(-0.1, 3, visible=faux), point(0.1, 3, visible=faux), couleur="noir", epaisseur=1)
texte(-0.3, 3, "3")
h4 = segment(point(-0.1, 4, visible=faux), point(0.1, 4, visible=faux), couleur="noir", epaisseur=1)
texte(-0.3, 4, "4")
h5 = segment(point(-0.1, 5, visible=faux), point(0.1, 5, visible=faux), couleur="noir", epaisseur=1)
texte(-0.3, 5, "5")
h6 = segment(point(-0.1, 6, visible=faux), point(0.1, 6, visible=faux), couleur="noir", epaisseur=1)
texte(-0.3, 6, "6")
h7 = segment(point(-0.1, 7, visible=faux), point(0.1, 7, visible=faux), couleur="noir", epaisseur=1)
texte(-0.3, 7, "7")
h8 = segment(point(-0.1, 8, visible=faux), point(0.1, 8, visible=faux), couleur="noir", epaisseur=1)
texte(-0.3, 8, "8")
A0 = point(-0.693, 0.307, couleur="noir", etiquette="aucune")
A1 = point(0.000, 1.000, couleur="noir", etiquette="aucune")
A2 = point(0.405, 1.405, couleur="noir", etiquette="aucune")
A3 = point(0.693, 1.693, couleur="noir", etiquette="aucune")
A4 = point(0.916, 1.916, couleur="noir", etiquette="aucune")
A5 = point(1.099, 2.099, couleur="noir", etiquette="aucune")
A6 = point(1.253, 2.253, couleur="noir", etiquette="aucune")
A7 = point(1.386, 2.386, couleur="noir", etiquette="aucune")
A8 = point(1.504, 2.504, couleur="noir", etiquette="aucune")
A9 = point(1.609, 2.609, couleur="noir", etiquette="aucune")
texte(-0.62, 0.8, "A₀,₅")
texte(0.5, 0.85, "A₁")
texte(1.2, 1.25, "A₁,₅")
texte(1.6, 3.1, "A₅")
```

3. Indiquer si l'affirmation suivante est vraie ou fausse. Justifier la réponse. Une réponse non justifiée ne rapporte aucun point.

   **Affirmation**

   Pour tout réel $k$ strictement positif, les points $A_{0{,}5}$, $A_1$ et $A_k$ sont alignés.
