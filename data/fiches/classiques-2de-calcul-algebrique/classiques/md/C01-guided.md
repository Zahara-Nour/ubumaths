On imagine que la Terre est une boule parfaite, de rayon $6\,371$ km. Une corde en fait le tour en suivant l'équateur, bien tendue sur le sol. On ajoute **un mètre** de corde, et on soulève la corde partout de la même hauteur.

```figure
fenetre: -2.6 ; 2.6 ; -2.6 ; 2.6
taille: petite
description: Deux cercles de même centre. Le cercle intérieur, bleu, a pour rayon R. Le cercle extérieur, orange, est partout à la distance h du premier. La figure n'est pas à l'échelle.
---
O = point(0, 0, etiquette="aucune")
cercle(O, rayon=1.7, couleur="bleu", remplissage="bleu", opacite_fond=0.15, epaisseur=2)
cercle(O, rayon=2.3, couleur="orange", epaisseur=2)
segment(point(0, 0, visible=faux), point(1.7, 0, visible=faux), couleur="bleu", epaisseur=2)
segment(point(1.7, 0, visible=faux), point(2.3, 0, visible=faux), couleur="noir", epaisseur=2)
texte(0.85, 0.22, "R")
texte(2, 0.22, "h")
```

Une souris haute de ~4~ cm peut-elle passer dessous ? Et un chat haut de ~15~ cm ?

1. Avant de calculer.
   a. Faire un pari pour la souris et pour le chat, et l'écrire.
   b. Calculer la longueur de l'équateur, arrondie à la dizaine de kilomètres.
2. La Terre. On note ~R~ le rayon de la Terre et ~h~ la hauteur de la corde au-dessus du sol, en **mètres**.
   a. Exprimer de deux façons la longueur de la nouvelle corde. En déduire que $2\pi\times(R+h)=2\pi R+1$.
   b. Développer, puis montrer que $h=\dfrac{1}{2\pi}$. Donner la valeur de ~h~ arrondie au centimètre.
   c. Qui a gagné son pari ?
3. Un ballon. On fait la même chose avec un ballon de rayon ~11~ cm : une corde en fait le tour, et on ajoute un mètre.
   a. À quelle hauteur la corde se trouve-t-elle ? Pourquoi ?
   b. Calculer le quotient $\dfrac{h}{R}$ pour le ballon, puis pour la Terre. Pourquoi le résultat de la question 2) est-il surprenant ?
4. D'autres longueurs. On ajoute maintenant ~L~ mètres de corde.
   a. Exprimer ~h~ en fonction de ~L~, puis ~L~ en fonction de ~h~.
   b. Quelle longueur faut-il ajouter pour qu'une personne puisse passer debout, avec $h=1.8$ m ?
   c. Une piste d'athlétisme est formée de deux lignes droites et de deux demi-cercles. Deux coureurs en font le tour. Chacun suit sa ligne, et les deux lignes sont partout à ~1.2~ m l'une de l'autre. Combien de mètres le coureur extérieur parcourt-il en plus ? A-t-on besoin de connaitre la piste ?
5. Un carré. On entoure un carré de côté ~c~ avec une corde qui reste partout à la distance ~h~ du bord.

   ```figure
   fenetre: -1.2 ; 3.8 ; -1.2 ; 3.8
   taille: petite
   description: Un carré bleu de côté c. La corde orange l'entoure à la distance h : elle suit chaque côté, puis tourne autour de chaque sommet en restant à la distance h.
   ---
   polygone(point(0, 0, visible=faux), point(2.6, 0, visible=faux), point(2.6, 2.6, visible=faux), point(0, 2.6, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.15, epaisseur=2)
   segment(point(0, -0.8, visible=faux), point(2.6, -0.8, visible=faux), couleur="orange", epaisseur=2)
   segment(point(3.4, 0, visible=faux), point(3.4, 2.6, visible=faux), couleur="orange", epaisseur=2)
   segment(point(2.6, 3.4, visible=faux), point(0, 3.4, visible=faux), couleur="orange", epaisseur=2)
   segment(point(-0.8, 2.6, visible=faux), point(-0.8, 0, visible=faux), couleur="orange", epaisseur=2)
   Q0 = point(2.6, 0, visible=faux)
   arc(Q0, rayon=0.8, debut=270, fin=360, couleur="orange", epaisseur=2)
   Q1 = point(2.6, 2.6, visible=faux)
   arc(Q1, rayon=0.8, debut=0, fin=90, couleur="orange", epaisseur=2)
   Q2 = point(0, 2.6, visible=faux)
   arc(Q2, rayon=0.8, debut=90, fin=180, couleur="orange", epaisseur=2)
   Q3 = point(0, 0, visible=faux)
   arc(Q3, rayon=0.8, debut=180, fin=270, couleur="orange", epaisseur=2)
   segment(point(2.6, 0, visible=faux), point(3.4, 0, visible=faux), couleur="gris", epaisseur=1, trait="tirets")
   segment(point(2.6, 0, visible=faux), point(2.6, -0.8, visible=faux), couleur="gris", epaisseur=1, trait="tirets")
   segment(point(2.6, 2.6, visible=faux), point(3.4, 2.6, visible=faux), couleur="gris", epaisseur=1, trait="tirets")
   segment(point(2.6, 2.6, visible=faux), point(2.6, 3.4, visible=faux), couleur="gris", epaisseur=1, trait="tirets")
   segment(point(0, 2.6, visible=faux), point(0, 3.4, visible=faux), couleur="gris", epaisseur=1, trait="tirets")
   segment(point(0, 2.6, visible=faux), point(-0.8, 2.6, visible=faux), couleur="gris", epaisseur=1, trait="tirets")
   segment(point(0, 0, visible=faux), point(-0.8, 0, visible=faux), couleur="gris", epaisseur=1, trait="tirets")
   segment(point(0, 0, visible=faux), point(0, -0.8, visible=faux), couleur="gris", epaisseur=1, trait="tirets")
   texte(1.3, 0.34, "c")
   texte(2.3, 1.3, "c")
   texte(3, 2.36, "h")
   texte(-0.24, -0.4, "h")
   ```

   a. Cette corde est formée de quatre segments et de quatre quarts de cercle. Montrer que sa longueur est $4c+2\pi h$.
   b. La corde mesure un mètre de plus que le tour du carré. Calculer ~h~.
   c. On dispose autrement ce mètre en plus : la corde forme un grand carré de côté ~c+2h~, avec le petit carré au centre. Calculer ~h~, en centimètres.
6. L'aire entre la corde et le sol. On revient à la corde ronde, avec ~h~ et ~R~ en mètres.
   a. Montrer que l'aire de l'anneau entre les deux cercles est $2\pi Rh+\pi h^2$.
   b. Avec $h=\dfrac{1}{2\pi}$, montrer que cette aire est $R+\dfrac{1}{4\pi}$, en m².
   c. La calculer pour le ballon, puis pour la Terre. Dépend-elle de ~R~ ?
