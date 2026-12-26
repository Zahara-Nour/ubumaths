En 1886, le savant anglais Francis Galton publie les tailles de ~928~ enfants devenus adultes et de leurs parents. Pour comparer hommes et femmes, il multiplie les tailles des femmes par ~1.08~. On note ~x~ la taille moyenne des deux parents et ~y~ la taille de l'enfant, en cm.

Le tableau regroupe les familles : pour chaque valeur de ~x~, il donne la taille moyenne des enfants. La calculatrice donne les droites des moindres carrés et les coefficients de corrélation ~r~.

| Parents $x$ (cm) | Enfants, en moyenne (cm) |
| --- | --- |
| $163.8$ | $166.1$ |
| $166.4$ | $169.4$ |
| $168.9$ | $170.3$ |
| $171.5$ | $171.7$ |
| $174.0$ | $172.8$ |
| $176.5$ | $174.5$ |
| $179.1$ | $176.8$ |
| $181.6$ | $178.0$ |
| $184.2$ | $182.6$ |

```nuage
titre: Tailles des parents et des enfants
nom x: parents (cm)
nom y: enfants, en moyenne (cm)
x: 163.8 ; 166.4 ; 168.9 ; 171.5 ; 174.0 ; 176.5 ; 179.1 ; 181.6 ; 184.2
y: 166.1 ; 169.4 ; 170.3 ; 171.7 ; 172.8 ; 174.5 ; 176.8 ; 178.0 ; 182.6
description: Neuf points, un par ligne du tableau.
```

1. Lire le tableau.
   a. Les parents les plus grands ont-ils, en moyenne, les enfants les plus grands ?
   b. Comparer, ligne par ligne, la taille des parents et celle des enfants. Que remarque-t-on ?
2. Deux coefficients pour les mêmes familles.
   a. Pour les neuf points du tableau, calculer les coordonnées du point moyen (au dixième). À la calculatrice, déterminer la droite des moindres carrés (pente au millième, ordonnée à l'origine au dixième) et ~r~ (au centième).
   b. Avec les ~928~ enfants pris un par un, on trouve la droite $y=0.646x+60.8$ et $r\approx0.459$. Parmi les enfants dont les parents mesurent ~171.5~ cm, l'écart type des tailles est de ~5.5~ cm. Pourquoi les deux valeurs de ~r~ sont-elles si différentes ?
3. Le retour à la moyenne. Dans la suite, on utilise la droite $y=0.646x+60.8$ : elle donne la taille prévue de l'enfant.
   a. Pour quelle taille des parents, au dixième, l'enfant prévu a-t-il la même taille qu'eux ?
   b. Montrer que $y-171.8\approx0.646(x-171.8)$. Interpréter le nombre ~0.646~.
   c. Des parents mesurent ~185~ cm. Quelle est la taille prévue pour leur enfant ? Galton nomme ce phénomène « régression » : on dit encore « droite de régression ».
4. Tous pareils dans quelques siècles ? Quelqu'un affirme : « À chaque génération, l'écart à ~171.8~ cm est multiplié par ~0.646~. Bientôt, tout le monde aura presque la même taille. »
   a. Selon ce raisonnement, que devient un écart de ~10~ cm après cinq générations ?
   b. L'écart type des tailles des ~928~ enfants est de ~6.4~ cm, et il ne diminue pas de génération en génération. Où est l'erreur dans le raisonnement ?
5. Le même calcul à l'envers. Pour prévoir la taille des parents à partir de celle de l'enfant, la droite des moindres carrés est $x=0.326y+117.2$.
   a. Un enfant mesure ~185~ cm. Quelle taille prévoit-on pour ses parents ? Existe-t-il une « force » qui ramène les enfants vers la moyenne ?
   b. Pour ~n~ points $(x_1\,;y_1)$, …, $(x_n\,;y_n)$, de point moyen $(\overline{x}\,;\overline{y})$, on pose :

      $$P=(x_1-\overline{x})^2+\ldots+(x_n-\overline{x})^2$$

      $$R=(y_1-\overline{y})^2+\ldots+(y_n-\overline{y})^2$$

      $$\begin{align*} Q &= (x_1-\overline{x})(y_1-\overline{y})+\ldots \\ &\ \ +(x_n-\overline{x})(y_n-\overline{y}) \end{align*}$$

      On rappelle que la pente de la droite de ~y~ en ~x~ est $\dfrac{Q}{P}$, que celle de la droite de ~x~ en ~y~ est $\dfrac{Q}{R}$, et que $r=\dfrac{Q}{\sqrt{P\times R}}$. Démontrer que le produit des deux pentes vaut $r^2$. Le vérifier sur les données de Galton.
6. Un piège courant. Un lycée donne des cours de soutien aux ~20~ élèves les plus faibles à un premier test. Au second test, leur moyenne remonte. Peut-on conclure que le soutien est efficace ? Que faudrait-il faire pour le savoir ?
