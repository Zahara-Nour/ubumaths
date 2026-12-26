Deux trains sont à ~100~ km l'un de l'autre, sur la même voie. Ils partent en même temps et roulent l'un vers l'autre, à ~50~ km/h chacun.

Une mouche imaginaire vole à ~75~ km/h. Elle part en même temps que les trains, depuis le premier train. Elle vole jusqu'au second train, fait aussitôt demi-tour, vole jusqu'au premier, et ainsi de suite jusqu'à la rencontre des trains. Quelle distance parcourt-elle ?

```figure
fenetre: -1.4 ; 11.4 ; -1.3 ; 1.9
taille: moyenne
description: Une voie droite. Le premier train est à gauche, le second à droite. Une flèche part de chaque train vers l'autre train. La distance entre les deux trains est 100 km.
---
polygone(point(-1.2, 0, visible=faux), point(0, 0, visible=faux), point(0, 0.6, visible=faux), point(-1.2, 0.6, visible=faux), couleur="bleu", remplissage="bleu")
polygone(point(10, 0, visible=faux), point(11.2, 0, visible=faux), point(11.2, 0.6, visible=faux), point(10, 0.6, visible=faux), couleur="orange", remplissage="orange")
segment(point(-1.2, 0, visible=faux), point(11.2, 0, visible=faux), couleur="gris", epaisseur=2)
vecteur(point(0.2, 0.3, visible=faux), point(2.2, 0.3, visible=faux), couleur="bleu")
vecteur(point(9.8, 0.3, visible=faux), point(7.8, 0.3, visible=faux), couleur="orange")
vecteur(point(5, -0.5, visible=faux), point(0, -0.5, visible=faux), couleur="noir")
vecteur(point(5, -0.5, visible=faux), point(10, -0.5, visible=faux), couleur="noir")
texte(5, -1.05, "100 km", couleur="noir")
texte(-1.2, 1.1, "premier train", couleur="bleu", ancre="gauche")
texte(11.2, 1.1, "second train", couleur="orange", ancre="droite")
```

1. Le raccourci. On note ~t~ la durée, en heures, entre le départ et la rencontre des trains.
   a. Exprimer en fonction de ~t~ la distance parcourue par chaque train. Écrire une équation, puis la résoudre.
   b. En déduire la distance totale parcourue par la mouche.
2. Le chemin long : on suit la mouche vol après vol.
   a. Au premier vol, la mouche et le second train vont l'un vers l'autre. Au bout de combien d'heures se rencontrent-ils ? Quelle distance la mouche a-t-elle parcourue ?
   b. Quelle distance sépare alors les deux trains ? Par quel nombre la distance entre les trains a-t-elle été divisée pendant ce vol ?
   c. À partir de là, tout recommence avec cette nouvelle distance. Calculer la longueur du deuxième vol, puis celle du troisième.
3. La longueur totale. La mouche vole pendant une durée finie, donc la longueur totale de ses vols est un nombre. On note ~L~ cette longueur, en km.
   a. Après le premier vol, le reste du trajet est le même problème, en plus petit. Exprimer en fonction de ~L~ la longueur de ce reste.
   b. En déduire une équation dont ~L~ est la solution. La résoudre et comparer avec la question 1).
4. D'autres vitesses.
   a. Les trains sont à ~150~ km l'un de l'autre. Le premier roule à ~60~ km/h, le second à ~40~ km/h, et la mouche vole à ~90~ km/h. Quelle distance parcourt-elle ?
   b. Cas général : les trains sont à ~D~ km l'un de l'autre et roulent à ~a~ km/h et ~b~ km/h. La mouche vole à ~v~ km/h, plus vite que les trains. Exprimer la durée avant la rencontre, puis la distance parcourue par la mouche.
   c. On garde les trains de la question a). À quelle vitesse la mouche doit-elle voler pour parcourir ~180~ km ?
5. Les horaires. On garde les trains de la question 4) a), sans la mouche. On note ~t~ la durée écoulée depuis 8 h, en heures.
   a. Le premier train part à 8 h, et le second à 8 h 30. À quelle heure se rencontrent-ils ? À quelle distance du point de départ du premier train ?
   b. Les deux trains partent maintenant à 8 h. Pendant quelle période, avant la rencontre, sont-ils à ~30~ km ou moins l'un de l'autre ?
6. On revient au premier problème. Ce programme suit la mouche vol après vol. La variable `ecart` est la distance entre les trains, en km, `vols` est le nombre de vols, et `t` est la durée d'un vol, en heures.

   ```python
   ecart = 100
   vols = 0
   total = 0
   while ecart > 0.001:
       t = ecart / ......
       total = total + ......
       ecart = ecart - ......
       vols = vols + 1
   print(vols, total)
   ```

   a. Compléter les pointillés.
   b. Exécuter le programme. Combien de vols compte-t-il ? Que remarque-t-on pour `total` ?
   c. Expliquer pourquoi, dans ce modèle, la distance entre les trains n'est jamais nulle à la fin d'un vol. Que peut-on dire du nombre de demi-tours de la mouche ?
