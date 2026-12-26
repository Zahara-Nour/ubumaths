Two trains are ~100~ km apart, on the same track. They set off at the same time and travel towards each other, at ~50~ km/h each.

An imaginary fly travels at ~75~ km/h. It sets off at the same time as the trains, from the first train. It flies to the second train, turns round at once, flies back to the first one, and so on until the trains meet. What distance does it cover?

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

1. The short cut. Let ~t~ be the time, in hours, between the start and the moment when the trains meet.
   a. Write in terms of ~t~ the distance covered by each train. Write an equation, then solve it.
   b. Deduce the total distance covered by the fly.
2. The long way: we follow the fly, one flight after another.
   a. During the first flight, the fly and the second train move towards each other. After how many hours do they meet? What distance has the fly covered?
   b. How far apart are the two trains at that moment? By what number has the distance between the trains been divided during this flight?
   c. From then on, everything starts again with this new distance. Work out the length of the second flight, then the length of the third one.
3. The total length. The fly travels for a finite time, so the total length of its flights is a number. Let ~L~ be this length, in km.
   a. After the first flight, the rest of the journey is the same problem, on a smaller scale. Write in terms of ~L~ the length of this rest.
   b. Deduce an equation whose solution is ~L~. Solve it and compare with question 1).
4. Other speeds.
   a. The trains are ~150~ km apart. The first one travels at ~60~ km/h, the second one at ~40~ km/h, and the fly at ~90~ km/h. What distance does the fly cover?
   b. General case: the trains are ~D~ km apart and travel at ~a~ km/h and ~b~ km/h. The fly travels at ~v~ km/h, faster than the trains. Write an expression for the time before the trains meet, then for the distance covered by the fly.
   c. Keep the trains of question a). How fast must the fly travel to cover ~180~ km?
5. The timetable. Keep the trains of question 4) a), without the fly. Let ~t~ be the time passed since 8:00, in hours.
   a. The first train leaves at 8:00, and the second one at 8:30. At what time do they meet? How far from the starting point of the first train?
   b. Now both trains leave at 8:00. During which period, before they meet, are they ~30~ km apart or less?
6. Back to the first problem. This program follows the fly, one flight after another. The variable `ecart` is the distance between the trains, in km, `vols` is the number of flights, and `t` is the duration of a flight, in hours.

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

   a. Fill in the dots.
   b. Run the program. How many flights does it count? What do you notice about `total`?
   c. Explain why, in this model, the distance between the trains is never zero at the end of a flight. What can we say about the number of times the fly turns round?
