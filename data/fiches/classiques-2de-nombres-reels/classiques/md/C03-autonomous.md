Quand on coupe une feuille de papier de format A en deux moitiés, en partageant sa longueur en deux, chaque moitié a la **même forme** que la feuille entière : le quotient de la longueur par la largeur est le même. La moitié d'une feuille A0 est une feuille A1, la moitié d'une feuille A1 est une feuille A2, et ainsi de suite. Une feuille A0 a une aire de ~1~ m².

```figure
fenetre: -0.8 ; 4.8 ; -0.8 ; 3.4
taille: moyenne
description: Une feuille rectangulaire de longueur L et de largeur ℓ, coupée en deux moitiés par un trait en pointillé.
---
P = point(0, 0, visible=faux)
Q = point(4.243, 0, visible=faux)
R = point(4.243, 3, visible=faux)
S = point(0, 3, visible=faux)
polygone(P, Q, R, S, couleur="bleu", epaisseur=2)
segment(point(2.121, 0, visible=faux), point(2.121, 3, visible=faux), couleur="orange", epaisseur=2, trait="tirets")
texte(2.121, -0.4, "L")
texte(-0.4, 1.5, "ℓ")
```

On note ~L~ la longueur et $\ell$ la largeur d'une feuille. On admet que $\dfrac{L}{2}<\ell$.

1. Déterminer la valeur exacte du quotient $\dfrac{L}{\ell}$.
2. Retrouver les dimensions d'une feuille A4, au millimètre près.
3. Dans la vie courante.
   a. Un photocopieur affiche en pourcentage le nombre par lequel il multiplie les longueurs. Quel pourcentage faut-il choisir pour passer d'une feuille A4 à une feuille A3 ? d'une feuille A4 à une feuille A5 ? Arrondir à l'unité.
   b. Un papier pèse ~80~ grammes par mètre carré. Quelle est la masse d'une feuille A4 ?
4. Les affiches de format B ont la même forme que les feuilles de format A, et on passe de même de B0 à B1, de B1 à B2, etc. en coupant en deux. Une affiche B0 a une largeur de ~1~ m. Calculer sa longueur, puis les dimensions d'une feuille B4.
