Le 28 janvier 1986, la navette spatiale Challenger se désintègre ~73~ secondes après son lancement. Ses sept astronautes meurent. La cause : un joint en caoutchouc d'une fusée d'appoint, durci par le froid, n'est plus étanche. La veille, on attendait environ ~-1~ °C au niveau des joints. Des ingénieurs avaient demandé de ne pas lancer sous ~12~ °C ; ils n'ont pas été suivis.

Source : rapport de la commission présidentielle sur l'accident de Challenger (commission Rogers), 1986.

Que disaient les ~23~ vols précédents ? Pour chaque vol, on note ~x~ la température des joints au lancement, en °C, et ~y~ le nombre de joints touchés, sur les six. Un joint est **touché** s'il est érodé ou si des gaz chauds sont passés.

1. Une partie des données. On regarde d'abord les sept vols avec au moins un joint touché.

   | $x$ (°C) | $y$ (joints touchés) |
   | --- | --- |
   | $12$ | $3$ |
   | $14$ | $1$ |
   | $14$ | $1$ |
   | $17$ | $1$ |
   | $21$ | $1$ |
   | $21$ | $1$ |
   | $24$ | $2$ |

   ```nuage
   titre: Les sept vols avec un joint touché
   nom x: température (°C)
   nom y: joints touchés
   x: 12 ; 14 ; 14 ; 17 ; 21 ; 21 ; 24
   y: 3 ; 1 ; 1 ; 1 ; 1 ; 1 ; 2
   description: Cinq points visibles pour sept vols, car deux points sont doubles. Le vol à 12 °C a trois joints touchés, le vol à 24 °C en a deux, les autres en ont un.
   ```

   Deux vols qui ont les mêmes valeurs donnent le même point.

   Source : S. Dalal, E. Fowlkes et B. Hoadley, « Risk Analysis of the Space Shuttle », Journal of the American Statistical Association, 1989 ; températures converties en °C et arrondies.

   a. Calculer les coordonnées du point moyen du nuage. Arrondir au dixième.
   b. À la calculatrice, déterminer l'équation ~y=ax+b~ de la droite des moindres carrés. Arrondir ~a~ au centième et ~b~ au dixième.
   c. On prend ~y=-0.04x+2.1~. Combien de joints touchés cette droite prévoit-elle à ~-1~ °C ? D'après ce résultat, le froid semble-t-il dangereux ?
2. Toutes les données. Voici maintenant les ~23~ vols.

   | Température (°C) | Vols | Joints touchés par vol |
   | --- | --- | --- |
   | $12$ | $1$ | $3$ |
   | $14$ | $2$ | $1$ |
   | $17$ | $1$ | $1$ |
   | $19$ | $4$ | $0$ |
   | $20$ | $1$ | $0$ |
   | $21$ | $5$ | $1$ pour deux vols, $0$ pour trois |
   | $22$ | $1$ | $0$ |
   | $23$ | $1$ | $0$ |
   | $24$ | $4$ | $2$ pour un vol, $0$ pour trois |
   | $26$ | $2$ | $0$ |
   | $27$ | $1$ | $0$ |

   ```nuage
   titre: Les 23 vols
   nom x: température (°C)
   nom y: joints touchés
   x: 12 ; 14 ; 14 ; 17 ; 21 ; 21 ; 24 ; 19 ; 19 ; 19 ; 19 ; 20 ; 21 ; 21 ; 21 ; 22 ; 23 ; 24 ; 24 ; 24 ; 26 ; 26 ; 27
   y: 3 ; 1 ; 1 ; 1 ; 1 ; 1 ; 2 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0
   description: Aux points des sept vols avec un joint touché s'ajoutent des points sur la ligne zéro, de 19 °C à 27 °C. Plusieurs vols peuvent être au même point.
   ```

   Même source qu'à la question 1).

   a. Seize vols n'ont eu aucun joint touché. À quelles températures ont-ils eu lieu ?
   b. Calculer le pourcentage de vols avec au moins un joint touché : d'abord sous ~18~ °C, puis à ~19~ °C ou plus. Arrondir à l'unité.
   c. Pourquoi est-il trompeur d'oublier les vols sans joint touché ?
3. Une droite avec tous les vols. On utilise la **droite de Mayer** : on coupe le nuage en deux groupes selon les abscisses, et on trace la droite qui passe par les deux points moyens. Ici, le groupe froid contient les ~4~ vols sous ~18~ °C, et le groupe doux les ~19~ autres.
   a. Calculer les coordonnées exactes du point moyen $G_1$ du groupe froid. Calculer ensuite celles du point moyen $G_2$ du groupe doux, arrondies au dixième : la somme de ses ~19~ températures est ~421~.
   b. Déterminer l'équation ~y=ax+b~ de la droite $(G_1G_2)$. Arrondir ~a~ au centième et ~b~ au dixième.
   c. On prend ~y=-0.16x+3.8~. Combien de joints touchés cette droite prévoit-elle à ~-1~ °C ? Comparer avec la question 1) c).
4. Jusqu'où croire cette droite ?
   a. Quelles valeurs la droite de la question 3) c) donne-t-elle à ~12~ °C et à ~27~ °C ? Comparer avec le tableau.
   b. La prévision à ~-1~ °C est-elle une interpolation ou une extrapolation ? Pourquoi faut-il s'en méfier ?
   c. La veille du lancement, quelqu'un affirme : « Les données ne prouvent pas que le froid est dangereux, on peut lancer. » Que lui répondre ?
