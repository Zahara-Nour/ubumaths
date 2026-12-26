Une lentille convergente a une **distance focale** $f_0$, en millimètres. Un objet lumineux est placé à la distance ~x~ devant la lentille, avec $x>f_0$. Son image se forme derrière la lentille, à la distance ~y~ : c'est là qu'il faut mettre un écran pour la voir nette. Les points F et F' sont les foyers.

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

1. Pour $x>f_0$, on note ~I(x)~ la distance ~y~ de la lentille à l'image. Exprimer ~I(x)~ en fonction de ~x~ et de $f_0$. Déterminer les limites de ~I(x)~ quand ~x~ tend vers $f_0$ et quand ~x~ tend vers $+\infty$. Interpréter chacune sur la courbe de ~I~, puis pour l'image.
2. Démontrer que la distance entre l'objet et son image est toujours supérieure ou égale à $4f_0$. Pour quelle position de l'objet est-elle égale à $4f_0$ ?
3. Pour $0<x<f_0$, la lentille sert de loupe. On voit une image du même côté que l'objet, à la distance $L(x)=\dfrac{f_0\,x}{f_0-x}$ de la lentille. Elle est $\dfrac{L(x)}{x}$ fois plus grande que l'objet.
   a. Déterminer les limites de ~L(x)~ quand ~x~ tend vers ~0~ et quand ~x~ tend vers $f_0$.
   b. Où placer l'objet pour le voir cinq fois plus grand ? Peut-on obtenir, en théorie, un grossissement aussi grand que l'on veut ?
