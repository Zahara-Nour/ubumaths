En 1965, Gordon Moore, futur cofondateur d'Intel, remarque que le nombre de composants d'une puce double à peu près tous les ans. En 1975, il corrige : un doublement tous les deux ans. Que disent les données ?

Le tableau donne le nombre ~y~ de transistors, en **milliers**, de neuf processeurs d'Intel (source : Wikipédia, « Transistor count »). On note ~x~ le nombre d'années écoulées depuis 1970. La calculatrice donne les droites des moindres carrés et les coefficients de corrélation ~r~.

| Année | $x$ | $y$ (milliers) |
| --- | --- | --- |
| 1971 | $1$ | $2.25$ |
| 1974 | $4$ | $6$ |
| 1978 | $8$ | $29$ |
| 1982 | $12$ | $134$ |
| 1985 | $15$ | $275$ |
| 1989 | $19$ | $1\,180$ |
| 1993 | $23$ | $3\,100$ |
| 1997 | $27$ | $7\,500$ |
| 2000 | $30$ | $42\,000$ |

```nuage
titre: Transistors des processeurs d'Intel
nom x: années depuis 1970
nom y: milliers de transistors
x: 1 ; 4 ; 8 ; 12 ; 15 ; 19 ; 23 ; 27 ; 30
y: 2.25 ; 6 ; 29 ; 134 ; 275 ; 1180 ; 3100 ; 7500 ; 42000
description: Neuf points. Les huit premiers restent près de l'axe horizontal, le dernier est très haut.
```

1. La prévision de 1965. Moore prévoit $65\,000$ composants en 1975. Retrouver cet ordre de grandeur : partir de ~64~ composants en 1965 et doubler ce nombre chaque année.
2. Une droite ?
   a. À la calculatrice, déterminer l'équation de la droite des moindres carrés de ~y~ en ~x~ (coefficients au dixième), puis ~r~ au millième.
   b. Combien de transistors cette droite donne-t-elle pour 1971 ? Ce modèle convient-il ? S'appuyer aussi sur la forme du nuage.
3. Un changement de variable. On pose $z=\ln(y)$.
   a. Calculer les neuf valeurs de ~z~, arrondies au centième.
   b. Avec ces valeurs, calculer les coordonnées du point moyen du nuage $(x\,;z)$, au centième.
   c. Déterminer l'équation de la droite des moindres carrés de ~z~ en ~x~, puis ~r~ (valeurs au millième). Représenter le nuage $(x\,;z)$ et cette droite. Commenter.
4. Retour aux transistors. Dans la suite, on utilise le modèle $z=0.325x+0.664$.
   a. Montrer que $y\approx1.94\,e^{0.325x}$.
   b. Par combien ce modèle multiplie-t-il le nombre de transistors chaque année ? Traduire par un pourcentage.
   c. Au bout de combien d'années le nombre de transistors double-t-il ? Comparer avec les deux affirmations de Moore.
5. Prolonger. Pour chaque année, calculer d'abord ~z~, sans l'arrondir.
   a. Combien de transistors le modèle prévoit-il en 2010 ? Un processeur d'Intel de 2010 en a ~1.17~ milliard. Comparer.
   b. Combien en prévoit-il en 2024 ? La puce M4 d'Apple (2024) en a ~28~ milliards. En quelle année le modèle atteignait-il ce nombre ? Conclure avec prudence.
6. Jusqu'où ? Une puce de ~1~ cm² a une surface de $10^{14}$ nm². Un transistor de moins de ~1~ nm² n'aurait plus que quelques atomes de côté : on admet que c'est impossible.
   a. Combien de transistors, au plus, peut-on placer sur cette puce ? Exprimer ce nombre en milliers.
   b. Vers quelle année le modèle atteint-il cette limite ? La « loi » de Moore est-elle une loi de la nature ?
