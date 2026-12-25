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

1. Montrer qu'il existe une seule valeur de ~x~ pour laquelle le rectangle est d'or. On la note $\phi$ : donner sa valeur exacte, puis sa valeur arrondie au millième.
2. Sans calculatrice, écrire $\dfrac{1}{\phi}$, $\phi^3$ et $\phi^4$ sous la forme $a\phi+b$, où ~a~ et ~b~ sont des entiers.
3. Soit ~ABCD~ un carré de côté ~1~ et ~M~ le milieu de $[AB]$. Le cercle de centre ~M~ passant par ~C~ coupe la demi-droite $[MB)$ en ~E~. Montrer que cette figure permet de construire un rectangle d'or.
4. Une feuille A4 pliée en deux dans la longueur donne une feuille de même forme. Est-elle un rectangle d'or ?
