A converging lens has a **focal length** $f_0$, in millimetres. A bright object is placed at distance ~x~ in front of the lens, with $x>f_0$. Its image forms behind the lens, at distance ~y~: this is where a screen, or a sensor, must be placed to see it sharply. The points F and F' are the foci.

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

1. A camera's lens is such that $f_0=50$. For ~x>50~, let ~I(x)~ be the distance ~y~ at which the sensor must be placed.
   a. Show that $I(x)=\dfrac{50x}{x-50}$, then that $I(x)=50+\dfrac{2500}{x-50}$.
   b. Deduce whether the function ~I~ is increasing or decreasing on $]50\,;+\infty[$.
2. The extreme cases.
   a. Determine the limit of ~I(x)~ as ~x~ tends to $+\infty$. Interpret this graphically. Where does the image of a very distant object form?
   b. Determine $\lim\limits_{x \to 50,\ x>50} I(x)$. Interpret this graphically. What happens to the image as the object approaches the focus?
3. Focusing.
   a. An object, initially ~450~ mm from the lens, moves away indefinitely. How far does the sensor move, at most?
   b. From which distance ~x~ onwards do we have $I(x)-50\leqslant0.1$? Give this distance in metres.
4. From the object to the screen. For ~x>50~, let ~D(x)=x+I(x)~ be the distance between the object and its image.
   a. Determine the limits of ~D(x)~ as ~x~ tends to ~50~ (with ~x>50~) and as ~x~ tends to $+\infty$.
   b. Show that $D(x)-200=\dfrac{(x-100)^2}{x-50}$. Deduce the minimum of ~D~ and the value of ~x~ where it is reached.
   c. The image is $\dfrac{I(x)}{x}$ times as large as the object. What is its size when the distance ~D(x)~ is at its minimum?
   d. An object and a screen are ~180~ mm apart. Can we obtain a sharp image on the screen?
5. The magnifying glass. For ~0<x<50~, no image forms on a screen. Looking through the lens, we see an image on the same side as the object, at distance $L(x)=\dfrac{50x}{50-x}$ from the lens. It is $\dfrac{L(x)}{x}$ times as large as the object.
   a. Determine the limits of ~L(x)~ as ~x~ tends to ~0~ (with ~x>0~) and as ~x~ tends to ~50~ (with ~x<50~).
   b. Calculate the magnification $\dfrac{L(x)}{x}$ for ~x=25~ and for ~x=40~, then its limit as ~x~ tends to ~50~ (with ~x<50~).
