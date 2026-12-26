A converging lens has a **focal length** $f_0$, in millimetres. A bright object is placed at distance ~x~ in front of the lens, with $x>f_0$. Its image forms behind the lens, at distance ~y~: this is where a screen must be placed to see it sharply. The points F and F' are the foci.

```figure
fenetre: -5.9 ; 4.4 ; -2.9 ; 2.7
taille: grande
description: A vertical converging lens, with the foci F on the left and F' on the right, at distance f₀ from the lens. The object is on the left, beyond F, at distance x. Three rays from the top of the object meet on the right, at the bottom of the upside-down image, at distance y from the lens.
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
texte(-5, 1.8, "object", couleur="bleu")
texte(3.7, 0.42, "image", couleur="rouge")
texte(1.05, -1.6, "lens", couleur="noir")
texte(-2.3, -0.35, "F", couleur="noir")
texte(2.3, 0.35, "F'", couleur="noir")
texte(-2.5, -2.55, "x", couleur="noir")
texte(1.6667, -2.55, "y", couleur="noir")
texte(1, 2.5, "f₀", couleur="noir")
```

The distances, in millimetres, satisfy $\dfrac{1}{x}+\dfrac{1}{y}=\dfrac{1}{f_0}$.

1. For $x>f_0$, let ~I(x)~ be the distance ~y~ from the lens to the image. Express ~I(x)~ in terms of ~x~ and $f_0$. Determine the limits of ~I(x)~ as ~x~ tends to $f_0$ and as ~x~ tends to $+\infty$. Interpret each of them on the curve of ~I~, then for the image.
2. Prove that the distance between the object and its image is always greater than or equal to $4f_0$. For which position of the object is it equal to $4f_0$?
3. For $0<x<f_0$, the lens is used as a magnifying glass. We see an image on the same side as the object, at distance $L(x)=\dfrac{f_0\,x}{f_0-x}$ from the lens. It is $\dfrac{L(x)}{x}$ times as large as the object.
   a. Determine the limits of ~L(x)~ as ~x~ tends to ~0~ and as ~x~ tends to $f_0$.
   b. Where should the object be placed to look five times as large? Can we obtain, in theory, a magnification as large as we like?
