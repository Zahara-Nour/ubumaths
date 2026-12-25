On découpe un carré de côté ~1~ dans un rectangle de longueur ~x~ et de largeur ~1~, avec ~x>1~. Le rectangle est appelé **rectangle d'or** si le rectangle restant a la même forme que lui, c'est-à-dire le même rapport longueur sur largeur.

```figure
fenetre: -0.25 ; 1.85 ; -0.25 ; 1.2
taille: petite
description: Un rectangle de longueur x et de largeur 1, partagé en un carré de côté 1 et un rectangle plus petit.
---
A = point(0, 0, visible=faux)
B = point(1, 0, visible=faux)
C = point(1, 1, visible=faux)
D = point(0, 1, visible=faux)
E = point(1.618, 0, visible=faux)
F = point(1.618, 1, visible=faux)
polygone(A, B, C, D, couleur="bleu", remplissage="bleu", opacite_fond=0.3)
polygone(B, E, F, C, couleur="orange", remplissage="orange", opacite_fond=0.3)
texte(0.809, -0.12, "x")
texte(-0.1, 0.5, "1")
texte(0.5, 1.1, "1")
```

1. Le nombre d'or.
   a. On suppose ~x<2~. Donner la longueur et la largeur du rectangle restant, puis justifier que le rectangle de départ est d'or si et seulement si $\dfrac{x}{1}=\dfrac{1}{x-1}$.
   b. Montrer que cette égalité équivaut à ~x^2-x-1=0~.
   c. Résoudre cette équation. En déduire la seule valeur possible de ~x~, puis vérifier que ~x<2~.
   d. Que se passe-t-il si ~x>=2~ ?
2. On note $\phi$ la valeur trouvée à la question 1) c) : c'est le **nombre d'or**. Répondre sans calculatrice, en utilisant seulement l'égalité $\phi^2-\phi-1=0$.
   a. Montrer que $\phi^2=\phi+1$ et que $\dfrac{1}{\phi}=\phi-1$.
   b. Écrire $\phi^3$, puis $\phi^4$, sous la forme $a\phi+b$, où ~a~ et ~b~ sont des entiers.
3. Une construction. Soit ~ABCD~ un carré de côté ~1~ et ~M~ le milieu de $[AB]$. Le cercle de centre ~M~ passant par ~C~ coupe la demi-droite $[MB)$ en ~E~.
   a. Faire une figure.
   b. Calculer ~MC~.
   c. Montrer que $AE=\phi$. Comment terminer la construction d'un rectangle d'or ?
4. Une feuille A4 pliée en deux dans la longueur donne une feuille de même forme. On prend sa largeur pour unité et on note ~x~ sa longueur.
   a. Justifier que $\dfrac{x}{1}=\dfrac{1}{\frac{x}{2}}$.
   b. En déduire ~x~. Une feuille A4 est-elle un rectangle d'or ?
