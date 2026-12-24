On trace un carré de côté ~10~ cm. On joint les milieux de ses côtés : on obtient un deuxième carré. On recommence avec ce deuxième carré, et ainsi de suite. Les quatre premiers carrés sont représentés ci-dessous.

```figure
fenetre: -0.6 ; 10.6 ; -1.7 ; 10.4
taille: petite
description: Quatre carrés emboîtés : les sommets de chaque carré sont les milieux des côtés du précédent. Le plus grand a pour côté 10 cm.
---
P0 = point(0, 0, visible=faux)
P1 = point(10, 0, visible=faux)
P2 = point(10, 10, visible=faux)
P3 = point(0, 10, visible=faux)
polygone(P0, P1, P2, P3, couleur="bleu", epaisseur=2)
P4 = point(5, 0, visible=faux)
P5 = point(10, 5, visible=faux)
P6 = point(5, 10, visible=faux)
P7 = point(0, 5, visible=faux)
polygone(P4, P5, P6, P7, couleur="orange", epaisseur=2)
P8 = point(7.5, 2.5, visible=faux)
P9 = point(7.5, 7.5, visible=faux)
P10 = point(2.5, 7.5, visible=faux)
P11 = point(2.5, 2.5, visible=faux)
polygone(P8, P9, P10, P11, couleur="bleu", epaisseur=2)
P12 = point(7.5, 5, visible=faux)
P13 = point(5, 7.5, visible=faux)
P14 = point(2.5, 5, visible=faux)
P15 = point(5, 2.5, visible=faux)
polygone(P12, P13, P14, P15, couleur="orange", epaisseur=2)
texte(5, -0.9, "10 cm")
```

On numérote les carrés à partir de ~0~. Pour tout entier naturel ~n~, on note ~c_n~ le côté du carré numéro ~n~, en centimètres. Ainsi ~c_0=10~.

1. Le côté.
   a. À l'aide du théorème de Pythagore, montrer que ~c_1=5sqrt(2)~.
   b. Montrer que, pour tout entier naturel ~n~, $c_{n+1}=\dfrac{c_n}{\sqrt{2}}$.
   c. Quelle est la nature de la suite ~(c_n)~ ? Exprimer ~c_n~ en fonction de ~n~.
2. L'aire. On note ~a_n~ l'aire du carré numéro ~n~, en $\text{cm}^2$.
   a. Montrer que $a_n=\dfrac{100}{2^n}$.
   b. Quel est le premier carré dont l'aire est inférieure à ~0.1~ $\text{cm}^2$ ? Combien de carrés a-t-on alors tracés ?
3. Les périmètres. On pose $q=\dfrac{1}{\sqrt{2}}$ et on note ~L_n~ la somme des périmètres des ~n~ premiers carrés, avec ~n>=1~.
   a. Montrer que $L_n=40\times\dfrac{1-q^n}{1-q}$.
   b. Montrer que $\dfrac{1}{1-q}=2+\sqrt{2}$.
   c. En déduire que, pour tout entier ~n>=1~ :

      $$L_n<40(2+\sqrt{2})$$

4. On dispose d'une ficelle de ~1.40~ m. Peut-on en recouvrir le contour de tous les carrés tracés, quel que soit leur nombre ?
