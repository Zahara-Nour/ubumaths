Au XIXᵉ siècle, Étienne-Jules Marey a fait connaître une façon de dessiner les horaires des trains : le temps en abscisse, la position sur la ligne en ordonnée, et un trait par train.

Voici une ligne imaginaire de ~240~ km, avec cinq gares.

| Gare | A | B | C | D | E |
| --- | --- | --- | --- | --- | --- |
| Position (km) | $0$ | $60$ | $120$ | $180$ | $240$ |

On note ~t~ le temps écoulé depuis 8 h, en heures, et ~y~ la position du train, en km. On suppose que chaque train roule à vitesse constante entre deux arrêts. On néglige sa longueur, les accélérations et les freinages.

1. Voici le trajet d'un omnibus. Il roule un autre jour que les trains des questions suivantes.

   ```courbe
   x: 0 ; 3.2
   y: 0 ; 260
   grille: 0.5 ; 60
   axes: x = t (heures écoulées depuis 8 h) ; y = y (km)
   données: (0 ; 0) ; (1 ; 60) ; (1.5 ; 60) ; (3 ; 240)
   taille: grande
   description: Graphique de l'omnibus : une ligne brisée qui joint les points (0 ; 0), (1 ; 60), (1.5 ; 60) et (3 ; 240).
   ```

   Raconter ce trajet : gares, horaires, vitesses. Calculer la vitesse moyenne de A à E, arrêt compris.
2. Le train 1 part de A à 8 h et roule vers E à ~80~ km/h, sans arrêt. Le train 2 part de E à 8 h 30 et roule vers A à ~120~ km/h, sans arrêt. Déterminer les équations de leurs traits et tracer ces traits. À quelle heure et à quel endroit les deux trains se croisent-ils ?
3. Une voie unique. La ligne n'a qu'une seule voie, sauf dans les gares, qui en ont deux. Deux trains peuvent donc se trouver au même endroit seulement dans une gare. Le train 3, un rapide, roule de A vers E à ~180~ km/h, sans arrêt. Montrer qu'il ne peut pas partir à 9 h.
4. Le train 3 doit partir de A après le train 1. Pour simplifier, on interdit tout dépassement, même en gare. Mais les trains 1 et 3 peuvent arriver en E en même temps. Déterminer l'heure de départ la plus tôt possible du train 3, puis vérifier que l'horaire des trois trains convient.
