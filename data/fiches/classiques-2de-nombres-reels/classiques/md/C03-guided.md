Quand on coupe une feuille A4 en deux moitiés, en partageant sa longueur en deux, on obtient deux feuilles A5. Elles ont la **même forme** que la feuille A4 : le quotient de la longueur par la largeur est le même. Toutes les feuilles de format A ont cette propriété : la moitié d'une feuille A0 est une feuille A1, la moitié d'une feuille A1 est une feuille A2, et ainsi de suite.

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

On note ~L~ la longueur et $\ell$ la largeur d'une feuille de format A.

1. Le quotient. On admet que $\dfrac{L}{2}<\ell$.
   a. Donner la longueur et la largeur de la moitié de la feuille. En déduire que $\left(\dfrac{L}{\ell}\right)^2=2$, puis la valeur de $\dfrac{L}{\ell}$.
   b. On rappelle que $\sqrt{2}$ n'est pas le quotient de deux entiers. Une feuille dont les dimensions en millimètres sont des nombres entiers peut-elle avoir exactement cette forme ?
2. De A0 à A4. Une feuille A0 a une aire de ~1~ m².
   a. Montrer que l'aire d'une feuille A4 est ~625~ cm².
   b. Calculer la largeur, puis la longueur d'une feuille A4, en centimètres. Arrondir au dixième.
3. La norme fixe les dimensions d'une feuille A4 : ~210~ mm sur ~297~ mm. Écrire $\dfrac{297}{210}$ sous la forme d'une fraction irréductible. Vérifier que l'écart entre cette fraction et $\sqrt{2}$ est inférieur à ~10^{-4}~.
4. Un papier courant pèse ~80~ grammes par mètre carré. Quelle est la masse d'une feuille A4 ? Une lettre ne doit pas dépasser ~20~ g et l'enveloppe pèse ~5~ g. Combien de feuilles A4 peut-on y mettre au maximum ?
5. Un photocopieur affiche en pourcentage le nombre par lequel il multiplie les longueurs.
   a. Quel pourcentage faut-il choisir pour passer d'une feuille A4 à une feuille A3 ? Arrondir à l'unité. Par combien l'aire est-elle multipliée ?
   b. Mêmes questions pour passer d'une feuille A4 à une feuille A5.
6. Deux vérifications.
   a. On plie une feuille A4 pour amener un bord de longueur $\ell$ sur un bord de longueur ~L~. Le pli est la diagonale d'un carré. Calculer la longueur du pli en fonction de $\ell$. Que remarque-t-on ?
   b. Le format américain « Letter » mesure ~8.5~ pouces sur ~11~ pouces. Comparer la forme de cette feuille et celle de sa moitié.
