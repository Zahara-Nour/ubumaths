On imagine que la Terre est une boule parfaite, de rayon $6\,371$ km. Une corde en fait le tour en suivant l'équateur, bien tendue sur le sol. On ajoute **un mètre** de corde, et on soulève la corde partout de la même hauteur ~h~.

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

1. La Terre et le ballon.
   a. Une souris haute de ~4~ cm peut-elle passer dessous ? Et un chat haut de ~15~ cm ? Faire d'abord un pari et l'écrire, puis calculer ~h~.
   b. On fait la même chose avec un ballon de rayon ~11~ cm. À quelle hauteur la corde se trouve-t-elle ? Expliquer pourquoi le résultat obtenu pour la Terre est surprenant.
2. On ajoute maintenant ~L~ mètres de corde autour de la Terre. Exprimer ~h~ en fonction de ~L~. Combien de mètres faut-il ajouter pour avoir $h=1.8$ m ?
3. On entoure un carré de côté ~c~ avec une corde qui reste partout à la distance ~h~ du bord. Elle mesure un mètre de plus que le tour du carré. Calculer ~h~.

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

4. On revient à la corde ronde, avec un mètre de plus que le tour. On note ~R~ le rayon de la boule, en mètres.
   a. Exprimer en fonction de ~R~ l'aire de l'anneau compris entre les deux cercles.
   b. Calculer cette aire pour le ballon, puis pour la Terre. Commenter.
