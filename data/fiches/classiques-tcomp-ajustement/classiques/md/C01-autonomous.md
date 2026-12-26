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

1. Déterminer la droite des moindres carrés de ~y~ en ~x~ (coefficients au dixième) et ~r~ (au millième). Ce modèle convient-il ? Donner deux raisons.
2. On pose $z=\ln(y)$. Calculer les valeurs de ~z~ au centième. Déterminer la droite des moindres carrés de ~z~ en ~x~ et ~r~, au millième. Pourquoi ce modèle est-il préférable ?
3. Dans la suite, on utilise le modèle $z=0.325x+0.664$. Exprimer ~y~ en fonction de ~x~. De quel pourcentage le nombre de transistors augmente-t-il chaque année ? En combien d'années double-t-il ? Comparer avec les deux affirmations de Moore.
4. Calculer les prévisions du modèle pour 2010 et pour 2024. Les comparer avec un processeur d'Intel de 2010 (~1.17~ milliard de transistors) et avec la puce M4 d'Apple de 2024 (~28~ milliards). De combien d'années la puce de 2024 est-elle en retard sur le modèle ?
5. Une puce de ~1~ cm² a une surface de $10^{14}$ nm². Un transistor de moins de ~1~ nm² n'aurait plus que quelques atomes de côté : on admet que c'est impossible. Vers quelle année le modèle atteint-il cette limite ? Conclure.
