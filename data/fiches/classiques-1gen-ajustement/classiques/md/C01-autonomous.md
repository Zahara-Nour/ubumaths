Le 28 janvier 1986, la navette spatiale Challenger se désintègre ~73~ secondes après son lancement. Ses sept astronautes meurent. La cause : un joint en caoutchouc d'une fusée d'appoint, durci par le froid, n'est plus étanche. La veille, on attendait environ ~-1~ °C au niveau des joints. Des ingénieurs avaient demandé de ne pas lancer sous ~12~ °C ; ils n'ont pas été suivis.

Source : rapport de la commission présidentielle sur l'accident de Challenger (commission Rogers), 1986.

Que disaient les ~23~ vols précédents ? Pour chaque vol, on note ~x~ la température des joints au lancement, en °C, et ~y~ le nombre de joints touchés, sur les six. Un joint est **touché** s'il est érodé ou si des gaz chauds sont passés.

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
description: Un point à trois joints touchés à 12 °C, des points à un ou deux joints touchés entre 14 °C et 24 °C, et des points sur la ligne zéro, de 19 °C à 27 °C. Plusieurs vols peuvent être au même point.
```

Plusieurs vols peuvent donner le même point.

Source : S. Dalal, E. Fowlkes et B. Hoadley, « Risk Analysis of the Space Shuttle », Journal of the American Statistical Association, 1989 ; températures converties en °C et arrondies.

1. On garde seulement les sept vols avec au moins un joint touché.
   a. À la calculatrice, déterminer l'équation ~y=ax+b~ de la droite des moindres carrés. Arrondir ~a~ au centième et ~b~ au dixième.
   b. On prend ~y=-0.04x+2.1~. Combien de joints touchés cette droite prévoit-elle à ~-1~ °C ? Que semble-t-elle dire du froid ?
2. On reprend les ~23~ vols. Calculer le pourcentage de vols avec au moins un joint touché sous ~18~ °C, puis à ~19~ °C ou plus. Arrondir à l'unité. Quelle erreur a-t-on faite à la question 1) ?
3. On trace la **droite de Mayer** des ~23~ vols : on coupe le nuage en deux groupes selon les abscisses, et on trace la droite qui passe par les deux points moyens. Le groupe froid contient les vols sous ~18~ °C, le groupe doux tous les autres.
   a. Déterminer l'équation ~y=ax+b~ de cette droite. Arrondir ~a~ au centième et ~b~ au dixième.
   b. On prend ~y=-0.16x+3.8~. Combien de joints touchés cette droite prévoit-elle à ~-1~ °C ? Comparer avec la question 1) b).
4. La veille du lancement, quelqu'un affirme : « Les données ne prouvent pas que le froid est dangereux, on peut lancer. »
   a. Donner deux raisons de se méfier de la prévision de la question 3) b).
   b. Ces raisons permettent-elles de lancer ? Rédiger une réponse argumentée.
