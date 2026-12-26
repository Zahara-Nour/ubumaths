**Partie A**

Sur le graphique ci-dessous, on a tracé trois courbes $\mathcal{C}_1$, $\mathcal{C}_2$ et $\mathcal{C}_3$.

Les courbes correspondent aux représentations graphiques de trois fonctions définies sur $\mathbb{R}$ : une fonction $f$, sa dérivée $f'$ et sa dérivée seconde $f''$.

```figure
fenetre: -0.75 ; 6.15 ; -2.45 ; 4.7
taille: grande
axes: oui
grille: 1 ; 2
graduations: non
description: Trois courbes. C1, en pointillés rouges, descend, coupe l'axe des abscisses en 1, passe par un minimum vers 1,4, recoupe l'axe en 2, monte jusqu'à un maximum vers 3,6, puis redescend en restant au-dessus de l'axe. C2, en trait plein bleu, descend, coupe l'axe en 2, passe par un minimum vers 2,7, puis remonte et recoupe l'axe en 5. C3, en tirets verts, monte, coupe l'axe vers 1,4, atteint un maximum en 2, puis redescend, recoupe l'axe vers 3,6 et reste ensuite juste en dessous.
---
c1 = polygone(point(0.10, 6.189, visible=faux), point(0.15, 5.414, visible=faux), point(0.20, 4.716, visible=faux), point(0.25, 4.089, visible=faux), point(0.30, 3.526, visible=faux), point(0.35, 3.023, visible=faux), point(0.40, 2.574, visible=faux), point(0.45, 2.174, visible=faux), point(0.50, 1.820, visible=faux), point(0.55, 1.506, visible=faux), point(0.60, 1.229, visible=faux), point(0.65, 0.987, visible=faux), point(0.70, 0.775, visible=faux), point(0.75, 0.590, visible=faux), point(0.80, 0.431, visible=faux), point(0.85, 0.295, visible=faux), point(0.90, 0.179, visible=faux), point(0.95, 0.081, visible=faux), point(1.00, -0.000, visible=faux), point(1.05, -0.066, visible=faux), point(1.10, -0.120, visible=faux), point(1.15, -0.161, visible=faux), point(1.20, -0.193, visible=faux), point(1.25, -0.215, visible=faux), point(1.30, -0.229, visible=faux), point(1.35, -0.236, visible=faux), point(1.40, -0.237, visible=faux), point(1.45, -0.232, visible=faux), point(1.50, -0.223, visible=faux), point(1.60, -0.194, visible=faux), point(1.70, -0.153, visible=faux), point(1.80, -0.106, visible=faux), point(1.90, -0.054, visible=faux), point(2.00, 0.000, visible=faux), point(2.10, 0.054, visible=faux), point(2.20, 0.106, visible=faux), point(2.30, 0.156, visible=faux), point(2.40, 0.203, visible=faux), point(2.50, 0.246, visible=faux), point(2.60, 0.285, visible=faux), point(2.70, 0.320, visible=faux), point(2.80, 0.350, visible=faux), point(2.90, 0.376, visible=faux), point(3.00, 0.398, visible=faux), point(3.10, 0.416, visible=faux), point(3.20, 0.430, visible=faux), point(3.30, 0.441, visible=faux), point(3.40, 0.449, visible=faux), point(3.50, 0.453, visible=faux), point(3.60, 0.455, visible=faux), point(3.70, 0.454, visible=faux), point(3.80, 0.451, visible=faux), point(3.90, 0.446, visible=faux), point(4.00, 0.440, visible=faux), point(4.25, 0.417, visible=faux), point(4.50, 0.389, visible=faux), point(4.75, 0.357, visible=faux), point(5.00, 0.323, visible=faux), point(5.25, 0.290, visible=faux), point(5.50, 0.257, visible=faux), point(5.75, 0.227, visible=faux), point(6.00, 0.198, visible=faux), point(6.25, 0.172, visible=faux), point(6.50, 0.149, visible=faux), point(8.00, 0.149, visible=faux), point(8.00, 6.189, visible=faux), couleur="rouge", trait="pointille", epaisseur=3)
c2 = polygone(point(0.95, 6.578, visible=faux), point(1.00, 5.886, visible=faux), point(1.05, 5.253, visible=faux), point(1.10, 4.674, visible=faux), point(1.15, 4.145, visible=faux), point(1.20, 3.663, visible=faux), point(1.25, 3.223, visible=faux), point(1.30, 2.823, visible=faux), point(1.35, 2.460, visible=faux), point(1.40, 2.131, visible=faux), point(1.45, 1.832, visible=faux), point(1.50, 1.562, visible=faux), point(1.60, 1.098, visible=faux), point(1.70, 0.723, visible=faux), point(1.80, 0.423, visible=faux), point(1.90, 0.185, visible=faux), point(2.00, -0.000, visible=faux), point(2.10, -0.142, visible=faux), point(2.20, -0.248, visible=faux), point(2.30, -0.325, visible=faux), point(2.40, -0.377, visible=faux), point(2.50, -0.410, visible=faux), point(2.60, -0.428, visible=faux), point(2.70, -0.433, visible=faux), point(2.80, -0.428, visible=faux), point(2.90, -0.416, visible=faux), point(3.00, -0.398, visible=faux), point(3.10, -0.377, visible=faux), point(3.20, -0.352, visible=faux), point(3.30, -0.326, visible=faux), point(3.40, -0.299, visible=faux), point(3.50, -0.272, visible=faux), point(3.60, -0.245, visible=faux), point(3.70, -0.219, visible=faux), point(3.80, -0.193, visible=faux), point(3.90, -0.169, visible=faux), point(4.00, -0.147, visible=faux), point(4.25, -0.096, visible=faux), point(4.50, -0.056, visible=faux), point(4.75, -0.024, visible=faux), point(5.00, 0.000, visible=faux), point(5.25, 0.017, visible=faux), point(5.50, 0.029, visible=faux), point(5.75, 0.036, visible=faux), point(6.00, 0.040, visible=faux), point(6.25, 0.041, visible=faux), point(6.50, 0.041, visible=faux), point(8.00, 0.041, visible=faux), point(8.00, 6.578, visible=faux), couleur="bleu", epaisseur=2)
c3 = polygone(point(0.70, -3.953, visible=faux), point(0.75, -3.425, visible=faux), point(0.80, -2.948, visible=faux), point(0.85, -2.517, visible=faux), point(0.90, -2.130, visible=faux), point(0.95, -1.783, visible=faux), point(1.00, -1.472, visible=faux), point(1.05, -1.193, visible=faux), point(1.10, -0.945, visible=faux), point(1.15, -0.725, visible=faux), point(1.20, -0.530, visible=faux), point(1.25, -0.358, visible=faux), point(1.30, -0.207, visible=faux), point(1.35, -0.075, visible=faux), point(1.40, 0.039, visible=faux), point(1.45, 0.138, visible=faux), point(1.50, 0.223, visible=faux), point(1.60, 0.355, visible=faux), point(1.70, 0.446, visible=faux), point(1.80, 0.503, visible=faux), point(1.90, 0.532, visible=faux), point(2.00, 0.541, visible=faux), point(2.10, 0.534, visible=faux), point(2.20, 0.514, visible=faux), point(2.30, 0.485, visible=faux), point(2.40, 0.450, visible=faux), point(2.50, 0.410, visible=faux), point(2.60, 0.368, visible=faux), point(2.70, 0.325, visible=faux), point(2.80, 0.282, visible=faux), point(2.90, 0.240, visible=faux), point(3.00, 0.199, visible=faux), point(3.10, 0.160, visible=faux), point(3.20, 0.124, visible=faux), point(3.30, 0.090, visible=faux), point(3.40, 0.059, visible=faux), point(3.50, 0.030, visible=faux), point(3.60, 0.004, visible=faux), point(3.70, -0.019, visible=faux), point(3.80, -0.039, visible=faux), point(3.90, -0.057, visible=faux), point(4.00, -0.073, visible=faux), point(4.25, -0.103, visible=faux), point(4.50, -0.122, visible=faux), point(4.75, -0.132, visible=faux), point(5.00, -0.135, visible=faux), point(5.25, -0.132, visible=faux), point(5.50, -0.127, visible=faux), point(5.75, -0.119, visible=faux), point(6.00, -0.109, visible=faux), point(6.25, -0.099, visible=faux), point(6.50, -0.089, visible=faux), point(8.00, -0.089, visible=faux), point(8.00, -3.953, visible=faux), couleur="vert", trait="tirets", epaisseur=2)
texte(1, -0.1, "1", ancre="haut")
texte(2, -0.1, "2", ancre="haut")
texte(3, -0.1, "3", ancre="haut")
texte(4, -0.1, "4", ancre="haut")
texte(5, -0.1, "5", ancre="haut")
texte(6, -0.1, "6", ancre="haut")
texte(-0.08, 4, "1", ancre="droite")
texte(-0.08, 2, "0,5", ancre="droite")
texte(-0.08, -2, "−0,5", ancre="droite")
texte(0.62, 3.3, "𝒞₁", couleur="rouge")
texte(1.5, 3.7, "𝒞₂", couleur="bleu")
texte(0.6, -1.8, "𝒞₃", couleur="vert")
```

Associer chacune des fonctions $f$, $f'$ et $f''$ à sa courbe représentative. *Aucune justification n'est attendue.*

**Partie B**

On considère l'équation différentielle $(E)$ définie par $y'+y=(2x-3)\,\mathrm{e}^{-x}$ où $y$ est une fonction de la variable réelle $x$.

1. On considère la fonction $g$ définie sur $\mathbb{R}$ par $g(x)=\left(x^2-3x\right)\mathrm{e}^{-x}$.

   Démontrer que la fonction $g$ est une solution particulière de l'équation différentielle $(E)$.
2. Déterminer l'ensemble des solutions de l'équation différentielle $y'+y=0$.
3. En déduire l'ensemble des solutions de l'équation différentielle $(E)$.
4. Déterminer la solution $f$ de l'équation différentielle $(E)$ telle que $f(0)=2$.

**Partie C**

On considère la fonction $f$ définie sur $\mathbb{R}$ par $f(x)=\mathrm{e}^{-x}\left(x^2-3x+2\right)$ et on note $\mathcal{C}_f$ sa courbe représentative dans un repère orthogonal.

1. Étudier le signe de la fonction $f$ sur $\mathbb{R}$.
2.
   1. Déterminer la limite de la fonction $f$ en $-\infty$.
   2. Déterminer la limite de la fonction $f$ en $+\infty$.
3. On note $I$ l'intégrale définie par :

   $$I=\displaystyle\int_0^1f(x)\,\mathrm{d}x$$

   1. À l'aide de deux intégrations par parties successives, démontrer que $I=1-\dfrac{1}{\mathrm{e}}$.
   2. Interpréter graphiquement ce résultat.

**Partie D**

On considère un réel $a$.

On note $(T_a)$ la tangente à la courbe $\mathcal{C}_f$ au point d'abscisse $a$.

1. Démontrer que le point d'intersection de la tangente $(T_a)$ et de l'axe des ordonnées a pour ordonnée $\left(a^3-4a^2+2a+2\right)\mathrm{e}^{-a}$.
2. Déterminer le nombre de tangentes à la courbe $\mathcal{C}_f$ passant par l'origine du repère.

   *Le candidat explicitera les étapes de la démarche utilisée.*
