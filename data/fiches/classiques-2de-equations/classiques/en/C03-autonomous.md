Two trains are ~100~ km apart, on the same track. They set off at the same time and travel towards each other, at ~50~ km/h each.

An imaginary fly travels at ~75~ km/h. It sets off at the same time as the trains, from the first train. It flies to the second train, turns round at once, flies back to the first one, and so on until the trains meet.

```figure
fenetre: -1.4 ; 11.4 ; -1.3 ; 1.9
taille: moyenne
description: A straight track. The first train is on the left, the second one is on the right. An arrow goes from each train towards the other one. The distance between the two trains is 100 km.
---
polygone(point(-1.2, 0, visible=faux), point(0, 0, visible=faux), point(0, 0.6, visible=faux), point(-1.2, 0.6, visible=faux), couleur="bleu", remplissage="bleu")
polygone(point(10, 0, visible=faux), point(11.2, 0, visible=faux), point(11.2, 0.6, visible=faux), point(10, 0.6, visible=faux), couleur="orange", remplissage="orange")
segment(point(-1.2, 0, visible=faux), point(11.2, 0, visible=faux), couleur="gris", epaisseur=2)
vecteur(point(0.2, 0.3, visible=faux), point(2.2, 0.3, visible=faux), couleur="bleu")
vecteur(point(9.8, 0.3, visible=faux), point(7.8, 0.3, visible=faux), couleur="orange")
vecteur(point(5, -0.5, visible=faux), point(0, -0.5, visible=faux), couleur="noir")
vecteur(point(5, -0.5, visible=faux), point(10, -0.5, visible=faux), couleur="noir")
texte(5, -1.05, "100 km", couleur="noir")
texte(-1.2, 1.1, "first train", couleur="bleu", ancre="gauche")
texte(11.2, 1.1, "second train", couleur="orange", ancre="droite")
```

1. Find the total distance covered by the fly, without working out the length of each flight.
2. Now we follow the fly, one flight after another.
   a. Work out the length of the first flight. How far apart are the trains at the end of this flight?
   b. Let ~L~ be the total length of the flights, in km. After the first flight, the rest of the journey is the same problem, on a smaller scale. Deduce an equation whose solution is ~L~, then solve it.
3. The trains are ~D~ km apart and travel at ~a~ km/h and ~b~ km/h. The fly travels at ~v~ km/h, faster than the trains.
   a. Write the distance covered by the fly in terms of ~D~, ~a~, ~b~ and ~v~.
   b. The trains are ~150~ km apart and travel at ~60~ km/h and ~40~ km/h. How fast must the fly travel to cover ~180~ km?
4. Two trains are ~150~ km apart and travel towards each other. The first one leaves at 8:00 and travels at ~60~ km/h. The second one leaves at 8:30 and travels at ~40~ km/h. At what time do they meet? How far from the starting point of the first train?
