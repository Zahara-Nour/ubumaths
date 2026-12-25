On fabrique une gouttière avec une longue bande de tôle, large de ~30~ cm. On la plie en trois bandes de ~10~ cm : un fond horizontal et deux côtés relevés. Chaque côté fait le même angle ~\theta~, en radians, avec l'horizontale, et $0\leqslant\theta\leqslant\dfrac{\pi}{2}$. Plus l'aire de la section est grande, plus la gouttière transporte d'eau. La figure montre cette section.

```figure
fenetre: -3.1 ; 3.1 ; -0.6 ; 1.7
taille: moyenne
description: Section de la gouttière : un fond horizontal de 10 cm et deux côtés relevés de 10 cm. Chaque côté fait l'angle θ avec l'horizontale, tracée en tirets. Le trait en pointillés, en haut, est l'ouverture.
---
S0 = point(-2.532, 1.286, visible=faux)
S1 = point(-1, 0, visible=faux)
S2 = point(1, 0, visible=faux)
S3 = point(2.532, 1.286, visible=faux)
polygone(S0, S1, S2, S3, couleur="bleu", epaisseur=0, remplissage="bleu", opacite_fond=0.15)
segment(S0, S3, couleur="bleu", trait="pointilles", epaisseur=2)
segment(S0, S1, couleur="noir", epaisseur=3)
segment(S1, S2, couleur="noir", epaisseur=3)
segment(S2, S3, couleur="noir", epaisseur=3)
H1 = point(2.7, 0, visible=faux)
H2 = point(-2.7, 0, visible=faux)
segment(S2, H1, couleur="gris", trait="tirets")
segment(S1, H2, couleur="gris", trait="tirets")
angle(H1, S2, S3, couleur="rouge")
angle(S0, S1, H2, couleur="rouge")
texte(1.752, 0.274, "θ", couleur="rouge")
texte(-1.752, 0.274, "θ", couleur="rouge")
texte(0, -0.25, "10 cm")
texte(1.223, 0.84, "10 cm")
texte(-1.223, 0.84, "10 cm")
```

1. Déterminer l'angle ~\theta~ pour lequel l'aire de la section est maximale. Donner cette aire en cm² : valeur exacte et arrondi au dixième.
2. Faut-il vraiment trois bandes égales ? On plie maintenant deux côtés de même largeur ~x~, en cm, avec ~0<x<15~. L'angle ~\theta~ est dans $\left]0\,;\dfrac{\pi}{2}\right]$.
   a. Exprimer l'aire de la section en fonction de ~x~ et de ~\theta~. On fixe ~\theta~ : pour quelle largeur ~x~ cette aire est-elle maximale ? Exprimer ce maximum en fonction de ~\theta~.
   b. Quel est le meilleur de tous ces pliages ?
3. Peut-on faire mieux en arrondissant la même tôle en demi-cercle ? Donner le gain en pourcentage, à l'unité près.
