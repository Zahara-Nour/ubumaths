Deux trains sont à ~100~ km l'un de l'autre, sur la même voie. Ils partent en même temps et roulent l'un vers l'autre, à ~50~ km/h chacun.

Une mouche imaginaire vole à ~75~ km/h. Elle part en même temps que les trains, depuis le premier train. Elle vole jusqu'au second train, fait aussitôt demi-tour, vole jusqu'au premier, et ainsi de suite jusqu'à la rencontre des trains.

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

1. Trouver la distance totale parcourue par la mouche, sans calculer la longueur de chaque vol.
2. On suit maintenant la mouche vol après vol.
   a. Calculer la longueur du premier vol. Quelle distance sépare les trains à la fin de ce vol ?
   b. On note ~L~ la longueur totale des vols, en km. Après le premier vol, le reste du trajet est le même problème, en plus petit. En déduire une équation dont ~L~ est la solution, puis la résoudre.
3. Les trains sont à ~D~ km l'un de l'autre et roulent à ~a~ km/h et ~b~ km/h. La mouche vole à ~v~ km/h, plus vite que les trains.
   a. Exprimer la distance parcourue par la mouche en fonction de ~D~, ~a~, ~b~ et ~v~.
   b. Les trains sont à ~150~ km l'un de l'autre et roulent à ~60~ km/h et ~40~ km/h. À quelle vitesse la mouche doit-elle voler pour parcourir ~180~ km ?
4. Deux trains sont à ~150~ km l'un de l'autre et roulent l'un vers l'autre. Le premier part à 8 h et roule à ~60~ km/h. Le second part à 8 h 30 et roule à ~40~ km/h. À quelle heure se rencontrent-ils ? À quelle distance du point de départ du premier train ?
