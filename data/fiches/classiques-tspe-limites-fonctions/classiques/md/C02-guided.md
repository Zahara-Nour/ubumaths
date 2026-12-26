Une lentille convergente a une **distance focale** $f_0$, en millimètres. Un objet lumineux est placé à la distance ~x~ devant la lentille, avec $x>f_0$. Son image se forme derrière la lentille, à la distance ~y~ : c'est là qu'il faut mettre un écran, ou un capteur, pour la voir nette. Les points F et F' sont les foyers.

```figure
fenetre: -5.9 ; 4.4 ; -2.9 ; 2.7
taille: grande
description: Une lentille convergente verticale, avec les foyers F à gauche et F' à droite, à la distance f₀ de la lentille. L'objet est à gauche, au-delà de F, à la distance x. Trois rayons issus du haut de l'objet se croisent à droite, au bas de l'image renversée, à la distance y de la lentille.
---
vecteur(point(-5.7, 0, visible=faux), point(4.2, 0, visible=faux), couleur="gris")
segment(point(0, -1.9, visible=faux), point(0, 1.9, visible=faux), couleur="noir", epaisseur=2)
segment(point(-0.18, 1.7, visible=faux), point(0, 1.9, visible=faux), couleur="noir", epaisseur=2)
segment(point(0.18, 1.7, visible=faux), point(0, 1.9, visible=faux), couleur="noir", epaisseur=2)
segment(point(-0.18, -1.7, visible=faux), point(0, -1.9, visible=faux), couleur="noir", epaisseur=2)
segment(point(0.18, -1.7, visible=faux), point(0, -1.9, visible=faux), couleur="noir", epaisseur=2)
point(-2, 0, etiquette="aucune", couleur="noir")
point(2, 0, etiquette="aucune", couleur="noir")
vecteur(point(-5, 0, visible=faux), point(-5, 1.5, visible=faux), couleur="bleu", epaisseur=2)
vecteur(point(3.3333, 0, visible=faux), point(3.3333, -1, visible=faux), couleur="rouge", epaisseur=2)
segment(point(-5, 1.5, visible=faux), point(0, 1.5, visible=faux), couleur="orange")
segment(point(0, 1.5, visible=faux), point(3.3333, -1, visible=faux), couleur="orange")
segment(point(-5, 1.5, visible=faux), point(3.3333, -1, visible=faux), couleur="orange")
segment(point(-5, 1.5, visible=faux), point(0, -1, visible=faux), couleur="orange")
segment(point(0, -1, visible=faux), point(3.3333, -1, visible=faux), couleur="orange")
vecteur(point(-2.5, -2.2, visible=faux), point(-5, -2.2, visible=faux), couleur="noir")
vecteur(point(-2.5, -2.2, visible=faux), point(0, -2.2, visible=faux), couleur="noir")
vecteur(point(1.6667, -2.2, visible=faux), point(0, -2.2, visible=faux), couleur="noir")
vecteur(point(1.6667, -2.2, visible=faux), point(3.3333, -2.2, visible=faux), couleur="noir")
vecteur(point(1, 2.2, visible=faux), point(0, 2.2, visible=faux), couleur="noir")
vecteur(point(1, 2.2, visible=faux), point(2, 2.2, visible=faux), couleur="noir")
segment(point(-5, 0, visible=faux), point(-5, -2.4, visible=faux), couleur="gris", trait="pointilles")
segment(point(0, -1.9, visible=faux), point(0, -2.4, visible=faux), couleur="gris", trait="pointilles")
segment(point(3.3333, -1, visible=faux), point(3.3333, -2.4, visible=faux), couleur="gris", trait="pointilles")
segment(point(0, 1.9, visible=faux), point(0, 2.4, visible=faux), couleur="gris", trait="pointilles")
segment(point(2, 0, visible=faux), point(2, 2.4, visible=faux), couleur="gris", trait="pointilles")
texte(-5, 1.8, "objet", couleur="bleu")
texte(3.7, 0.42, "image", couleur="rouge")
texte(1.05, -1.6, "lentille", couleur="noir")
texte(-2.3, -0.35, "F", couleur="noir")
texte(2.3, 0.35, "F'", couleur="noir")
texte(-2.5, -2.55, "x", couleur="noir")
texte(1.6667, -2.55, "y", couleur="noir")
texte(1, 2.5, "f₀", couleur="noir")
```

Les distances, en millimètres, vérifient $\dfrac{1}{x}+\dfrac{1}{y}=\dfrac{1}{f_0}$.

1. L'objectif d'un appareil photo est une lentille telle que $f_0=50$. Pour ~x>50~, on note ~I(x)~ la distance ~y~ à laquelle il faut placer le capteur.
   a. Montrer que $I(x)=\dfrac{50x}{x-50}$, puis que $I(x)=50+\dfrac{2500}{x-50}$.
   b. En déduire le sens de variation de la fonction ~I~ sur $]50\,;+\infty[$.
2. Les cas extrêmes.
   a. Déterminer la limite de ~I(x)~ quand ~x~ tend vers $+\infty$. Interpréter graphiquement. Où se forme l'image d'un objet très lointain ?
   b. Déterminer $\lim\limits_{x \to 50,\ x>50} I(x)$. Interpréter graphiquement. Que devient l'image quand l'objet s'approche du foyer ?
3. La mise au point.
   a. Un objet, d'abord à ~450~ mm de la lentille, s'éloigne indéfiniment. De combien le capteur se déplace-t-il au plus ?
   b. À partir de quelle distance ~x~ a-t-on $I(x)-50\leqslant0.1$ ? Donner cette distance en mètres.
4. De l'objet à l'écran. Pour ~x>50~, on note ~D(x)=x+I(x)~ la distance entre l'objet et son image.
   a. Déterminer les limites de ~D(x)~ quand ~x~ tend vers ~50~ (avec ~x>50~) et quand ~x~ tend vers $+\infty$.
   b. Montrer que $D(x)-200=\dfrac{(x-100)^2}{x-50}$. En déduire le minimum de ~D~ et la valeur de ~x~ où il est atteint.
   c. L'image est $\dfrac{I(x)}{x}$ fois plus grande que l'objet. Quelle est sa taille quand la distance ~D(x)~ est minimale ?
   d. Un objet et un écran sont à ~180~ mm l'un de l'autre. Peut-on obtenir une image nette sur l'écran ?
5. La loupe. Pour ~0<x<50~, aucune image ne se forme sur un écran. En regardant à travers la lentille, on voit une image du même côté que l'objet, à la distance $L(x)=\dfrac{50x}{50-x}$ de la lentille. Elle est $\dfrac{L(x)}{x}$ fois plus grande que l'objet.
   a. Déterminer les limites de ~L(x)~ quand ~x~ tend vers ~0~ (avec ~x>0~) et quand ~x~ tend vers ~50~ (avec ~x<50~).
   b. Calculer le grossissement $\dfrac{L(x)}{x}$ pour ~x=25~ et pour ~x=40~, puis sa limite quand ~x~ tend vers ~50~ (avec ~x<50~).
