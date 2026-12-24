*Les parties A et B peuvent être traitées indépendamment.*

**Partie A**

Le plan est ramené à un repère orthogonal. On a représenté ci-dessous la courbe d'une fonction $f$ définie et deux fois dérivable sur $\mathbb{R}$, ainsi que celle de sa dérivée $f'$ et de sa dérivée seconde $f''$.

```figure
fenetre: -0.6 ; 8.2 ; -2.75 ; 3.45
taille: grande
axes: oui
grille: 1 ; 0.7
graduations: non
description: Repère gradué de 1 en 1, de 0 à 7 en abscisse et de −3 à 4 en ordonnée. Trois courbes, toutes proches de l'axe des abscisses avant x = 2. C1, en noir, monte jusqu'à environ 3,5 vers x = 3,6, descend, coupe l'axe en x = 4, atteint environ −3,5 vers x = 4,4, puis remonte vers 0. C2, en bleu et en pointillés, monte toujours, passe par le point (4 ; 2) et se rapproche de 4. C3, en rouge, monte jusqu'à 3 pour x = 4, puis redescend vers 0.
---
a = polygone(point(-0.6, 0.000, visible=faux), point(1, 0.003, visible=faux), point(1.5, 0.014, visible=faux), point(1.8, 0.034, visible=faux), point(2, 0.062, visible=faux), point(2.1, 0.083, visible=faux), point(2.2, 0.112, visible=faux), point(2.3, 0.150, visible=faux), point(2.4, 0.201, visible=faux), point(2.5, 0.268, visible=faux), point(2.6, 0.356, visible=faux), point(2.7, 0.471, visible=faux), point(2.8, 0.618, visible=faux), point(2.9, 0.803, visible=faux), point(3, 1.030, visible=faux), point(3.1, 1.300, visible=faux), point(3.2, 1.602, visible=faux), point(3.25, 1.759, visible=faux), point(3.3, 1.915, visible=faux), point(3.35, 2.063, visible=faux), point(3.4, 2.197, visible=faux), point(3.45, 2.308, visible=faux), point(3.5, 2.387, visible=faux), point(3.55, 2.424, visible=faux), point(3.6, 2.408, visible=faux), point(3.65, 2.330, visible=faux), point(3.7, 2.185, visible=faux), point(3.75, 1.968, visible=faux), point(3.8, 1.680, visible=faux), point(3.85, 1.326, visible=faux), point(3.9, 0.917, visible=faux), point(3.95, 0.469, visible=faux), point(4, 0.000, visible=faux), point(4.05, -0.469, visible=faux), point(4.1, -0.917, visible=faux), point(4.15, -1.326, visible=faux), point(4.2, -1.680, visible=faux), point(4.25, -1.968, visible=faux), point(4.3, -2.185, visible=faux), point(4.35, -2.330, visible=faux), point(4.4, -2.408, visible=faux), point(4.45, -2.424, visible=faux), point(4.5, -2.387, visible=faux), point(4.55, -2.308, visible=faux), point(4.6, -2.197, visible=faux), point(4.65, -2.063, visible=faux), point(4.7, -1.915, visible=faux), point(4.75, -1.759, visible=faux), point(4.8, -1.602, visible=faux), point(4.9, -1.300, visible=faux), point(5, -1.030, visible=faux), point(5.1, -0.803, visible=faux), point(5.2, -0.618, visible=faux), point(5.3, -0.471, visible=faux), point(5.4, -0.356, visible=faux), point(5.5, -0.268, visible=faux), point(5.6, -0.201, visible=faux), point(5.7, -0.150, visible=faux), point(5.8, -0.112, visible=faux), point(5.9, -0.083, visible=faux), point(6, -0.062, visible=faux), point(6.3, -0.025, visible=faux), point(6.7, -0.008, visible=faux), point(7.2, -0.002, visible=faux), point(8, -0.000, visible=faux), point(12, 0, visible=faux), point(12, -6, visible=faux), point(-5, -6, visible=faux), point(-5, 0, visible=faux), couleur="noir", epaisseur=2)
c = polygone(point(-0.6, 0.000, visible=faux), point(1, 0.001, visible=faux), point(1.5, 0.005, visible=faux), point(1.8, 0.011, visible=faux), point(2, 0.021, visible=faux), point(2.1, 0.028, visible=faux), point(2.2, 0.038, visible=faux), point(2.3, 0.051, visible=faux), point(2.4, 0.068, visible=faux), point(2.5, 0.091, visible=faux), point(2.6, 0.122, visible=faux), point(2.7, 0.163, visible=faux), point(2.8, 0.217, visible=faux), point(2.9, 0.288, visible=faux), point(3, 0.379, visible=faux), point(3.1, 0.496, visible=faux), point(3.2, 0.641, visible=faux), point(3.25, 0.725, visible=faux), point(3.3, 0.816, visible=faux), point(3.35, 0.916, visible=faux), point(3.4, 1.023, visible=faux), point(3.45, 1.135, visible=faux), point(3.5, 1.253, visible=faux), point(3.55, 1.373, visible=faux), point(3.6, 1.494, visible=faux), point(3.65, 1.613, visible=faux), point(3.7, 1.726, visible=faux), point(3.75, 1.830, visible=faux), point(3.8, 1.922, visible=faux), point(3.85, 1.997, visible=faux), point(3.9, 2.053, visible=faux), point(3.95, 2.088, visible=faux), point(4, 2.100, visible=faux), point(4.05, 2.088, visible=faux), point(4.1, 2.053, visible=faux), point(4.15, 1.997, visible=faux), point(4.2, 1.922, visible=faux), point(4.25, 1.830, visible=faux), point(4.3, 1.726, visible=faux), point(4.35, 1.613, visible=faux), point(4.4, 1.494, visible=faux), point(4.45, 1.373, visible=faux), point(4.5, 1.253, visible=faux), point(4.55, 1.135, visible=faux), point(4.6, 1.023, visible=faux), point(4.65, 0.916, visible=faux), point(4.7, 0.816, visible=faux), point(4.75, 0.725, visible=faux), point(4.8, 0.641, visible=faux), point(4.9, 0.496, visible=faux), point(5, 0.379, visible=faux), point(5.1, 0.288, visible=faux), point(5.2, 0.217, visible=faux), point(5.3, 0.163, visible=faux), point(5.4, 0.122, visible=faux), point(5.5, 0.091, visible=faux), point(5.6, 0.068, visible=faux), point(5.7, 0.051, visible=faux), point(5.8, 0.038, visible=faux), point(5.9, 0.028, visible=faux), point(6, 0.021, visible=faux), point(6.3, 0.008, visible=faux), point(6.7, 0.003, visible=faux), point(7.2, 0.001, visible=faux), point(8, 0.000, visible=faux), point(12, 0, visible=faux), point(12, -6, visible=faux), point(-5, -6, visible=faux), point(-5, 0, visible=faux), couleur="rouge", epaisseur=2)
d0 = segment(point(-0.60, 0.000, visible=faux), point(-0.49, 0.000, visible=faux), couleur="bleu", epaisseur=2)
d1 = segment(point(-0.41, 0.000, visible=faux), point(-0.30, 0.000, visible=faux), couleur="bleu", epaisseur=2)
d2 = segment(point(-0.22, 0.000, visible=faux), point(-0.11, 0.000, visible=faux), couleur="bleu", epaisseur=2)
d3 = segment(point(-0.03, 0.000, visible=faux), point(0.08, 0.000, visible=faux), couleur="bleu", epaisseur=2)
d4 = segment(point(0.16, 0.000, visible=faux), point(0.27, 0.000, visible=faux), couleur="bleu", epaisseur=2)
d5 = segment(point(0.35, 0.000, visible=faux), point(0.46, 0.000, visible=faux), couleur="bleu", epaisseur=2)
d6 = segment(point(0.54, 0.000, visible=faux), point(0.65, 0.000, visible=faux), couleur="bleu", epaisseur=2)
d7 = segment(point(0.73, 0.000, visible=faux), point(0.84, 0.000, visible=faux), couleur="bleu", epaisseur=2)
d8 = segment(point(0.92, 0.000, visible=faux), point(1.03, 0.000, visible=faux), couleur="bleu", epaisseur=2)
d9 = segment(point(1.11, 0.000, visible=faux), point(1.22, 0.001, visible=faux), couleur="bleu", epaisseur=2)
d10 = segment(point(1.30, 0.001, visible=faux), point(1.41, 0.001, visible=faux), couleur="bleu", epaisseur=2)
d11 = segment(point(1.49, 0.002, visible=faux), point(1.60, 0.002, visible=faux), couleur="bleu", epaisseur=2)
d12 = segment(point(1.68, 0.003, visible=faux), point(1.79, 0.004, visible=faux), couleur="bleu", epaisseur=2)
d13 = segment(point(1.87, 0.005, visible=faux), point(1.98, 0.007, visible=faux), couleur="bleu", epaisseur=2)
d14 = segment(point(2.06, 0.008, visible=faux), point(2.17, 0.012, visible=faux), couleur="bleu", epaisseur=2)
d15 = segment(point(2.25, 0.015, visible=faux), point(2.36, 0.020, visible=faux), couleur="bleu", epaisseur=2)
d16 = segment(point(2.44, 0.026, visible=faux), point(2.55, 0.036, visible=faux), couleur="bleu", epaisseur=2)
d17 = segment(point(2.61, 0.043, visible=faux), point(2.72, 0.059, visible=faux), couleur="bleu", epaisseur=2)
d18 = segment(point(2.78, 0.070, visible=faux), point(2.89, 0.097, visible=faux), couleur="bleu", epaisseur=2)
d19 = segment(point(2.95, 0.115, visible=faux), point(3.06, 0.158, visible=faux), couleur="bleu", epaisseur=2)
d20 = segment(point(3.12, 0.187, visible=faux), point(3.23, 0.253, visible=faux), couleur="bleu", epaisseur=2)
d21 = segment(point(3.29, 0.297, visible=faux), point(3.40, 0.397, visible=faux), couleur="bleu", epaisseur=2)
d22 = segment(point(3.46, 0.463, visible=faux), point(3.57, 0.604, visible=faux), couleur="bleu", epaisseur=2)
d23 = segment(point(3.63, 0.694, visible=faux), point(3.74, 0.880, visible=faux), couleur="bleu", epaisseur=2)
d24 = segment(point(3.80, 0.992, visible=faux), point(3.91, 1.212, visible=faux), couleur="bleu", epaisseur=2)
d25 = segment(point(3.97, 1.337, visible=faux), point(4.08, 1.567, visible=faux), couleur="bleu", epaisseur=2)
d26 = segment(point(4.14, 1.690, visible=faux), point(4.25, 1.902, visible=faux), couleur="bleu", epaisseur=2)
d27 = segment(point(4.31, 2.008, visible=faux), point(4.42, 2.181, visible=faux), couleur="bleu", epaisseur=2)
d28 = segment(point(4.48, 2.264, visible=faux), point(4.59, 2.392, visible=faux), couleur="bleu", epaisseur=2)
d29 = segment(point(4.65, 2.451, visible=faux), point(4.76, 2.540, visible=faux), couleur="bleu", epaisseur=2)
d30 = segment(point(4.82, 2.580, visible=faux), point(4.93, 2.638, visible=faux), couleur="bleu", epaisseur=2)
d31 = segment(point(4.99, 2.663, visible=faux), point(5.10, 2.700, visible=faux), couleur="bleu", epaisseur=2)
d32 = segment(point(5.16, 2.716, visible=faux), point(5.27, 2.739, visible=faux), couleur="bleu", epaisseur=2)
d33 = segment(point(5.33, 2.749, visible=faux), point(5.44, 2.763, visible=faux), couleur="bleu", epaisseur=2)
d34 = segment(point(5.50, 2.769, visible=faux), point(5.61, 2.778, visible=faux), couleur="bleu", epaisseur=2)
d35 = segment(point(5.67, 2.781, visible=faux), point(5.78, 2.787, visible=faux), couleur="bleu", epaisseur=2)
d36 = segment(point(5.86, 2.789, visible=faux), point(5.97, 2.792, visible=faux), couleur="bleu", epaisseur=2)
d37 = segment(point(6.05, 2.794, visible=faux), point(6.16, 2.796, visible=faux), couleur="bleu", epaisseur=2)
d38 = segment(point(6.24, 2.797, visible=faux), point(6.35, 2.798, visible=faux), couleur="bleu", epaisseur=2)
d39 = segment(point(6.43, 2.798, visible=faux), point(6.54, 2.799, visible=faux), couleur="bleu", epaisseur=2)
d40 = segment(point(6.62, 2.799, visible=faux), point(6.73, 2.799, visible=faux), couleur="bleu", epaisseur=2)
d41 = segment(point(6.81, 2.799, visible=faux), point(6.92, 2.800, visible=faux), couleur="bleu", epaisseur=2)
d42 = segment(point(7.00, 2.800, visible=faux), point(7.11, 2.800, visible=faux), couleur="bleu", epaisseur=2)
d43 = segment(point(7.19, 2.800, visible=faux), point(7.30, 2.800, visible=faux), couleur="bleu", epaisseur=2)
d44 = segment(point(7.38, 2.800, visible=faux), point(7.49, 2.800, visible=faux), couleur="bleu", epaisseur=2)
d45 = segment(point(7.57, 2.800, visible=faux), point(7.68, 2.800, visible=faux), couleur="bleu", epaisseur=2)
d46 = segment(point(7.76, 2.800, visible=faux), point(7.87, 2.800, visible=faux), couleur="bleu", epaisseur=2)
d47 = segment(point(7.95, 2.800, visible=faux), point(8.00, 2.800, visible=faux), couleur="bleu", epaisseur=2)
texte(1, -0.05, "1", ancre="haut")
texte(2, -0.05, "2", ancre="haut")
texte(3, -0.05, "3", ancre="haut")
texte(4, -0.05, "4", ancre="haut")
texte(5, -0.05, "5", ancre="haut")
texte(6, -0.05, "6", ancre="haut")
texte(7, -0.05, "7", ancre="haut")
texte(-0.08, -2.1, "−3", ancre="droite")
texte(-0.08, -1.4, "−2", ancre="droite")
texte(-0.08, -0.7, "−1", ancre="droite")
texte(-0.08, 0.7, "1", ancre="droite")
texte(-0.08, 1.4, "2", ancre="droite")
texte(-0.08, 2.1, "3", ancre="droite")
texte(-0.08, 2.8, "4", ancre="droite")
texte(5.15, -1.5, "𝒞", couleur="noir")
texte(5.45, -1.60, "1", couleur="noir")
texte(5.9, 3.15, "𝒞", couleur="bleu")
texte(6.20, 3.05, "2", couleur="bleu")
texte(5, 1.35, "𝒞", couleur="rouge")
texte(5.30, 1.25, "3", couleur="rouge")
```

1. Déterminer, en justifiant votre choix, quelle courbe correspond à quelle fonction.
2. Déterminer, avec la précision permise par le graphique, le coefficient directeur de la tangente à la courbe $\mathcal{C}_2$ au point d'abscisse $4$.
3. Donner, avec la précision permise par le graphique, l'abscisse de chaque point d'inflexion de la courbe $\mathcal{C}_1$.

**Partie B**

Soit un réel $k$ strictement positif. On considère la fonction $g$ définie sur $\mathbb{R}$ par :

$$g(x)=\dfrac{4}{1+\mathrm{e}^{-kx}}.$$

1. Déterminer les limites de $g$ en $+\infty$ et en $-\infty$.
2. Prouver que $g'(0)=k$.
3. En admettant le résultat ci-dessous obtenu avec un logiciel de calcul formel, prouver que la courbe de $g$ admet un point d'inflexion au point d'abscisse $0$.

   | Calcul formel |
   | :--- |
   | `1 : g(x)=4/(1+e^(-k x))` |
   | $\to\ g(x)=\dfrac{4}{\mathrm{e}^{-kx}+1}$ |
   | `2 : Simplifier(g''(x))` |
   | $\to\ g''(x)=-4\,\mathrm{e}^{kx}\left(\mathrm{e}^{kx}-1\right)\dfrac{k^2}{\left(\mathrm{e}^{kx}+1\right)^3}$ |
