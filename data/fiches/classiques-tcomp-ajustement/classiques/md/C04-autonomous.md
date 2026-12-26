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

1. Pour les neuf points du tableau, déterminer la droite des moindres carrés (pente au millième, ordonnée à l'origine au dixième) et ~r~ (au centième). Avec les ~928~ enfants pris un par un, on trouve $y=0.646x+60.8$ et $r\approx0.459$. Pourquoi les deux valeurs de ~r~ sont-elles si différentes ?
2. Dans la suite, on utilise la droite $y=0.646x+60.8$ : elle donne la taille prévue de l'enfant.
   a. Interpréter le signe et la valeur de la pente. Pour quelle taille des parents, au dixième, l'enfant prévu a-t-il la même taille qu'eux ?
   b. Montrer que, d'après cette droite, l'écart à cette taille est multiplié par ~0.646~ environ quand on passe des parents à l'enfant.
3. Quelqu'un en déduit : « Dans quelques siècles, tout le monde aura presque la même taille. » Selon ce raisonnement, que devient un écart de ~10~ cm après cinq générations ? Or l'écart type des tailles des ~928~ enfants est de ~6.4~ cm, et il ne diminue pas de génération en génération. Où est l'erreur ?
4. Pour prévoir la taille des parents à partir de celle de l'enfant, la droite des moindres carrés est $x=0.326y+117.2$. Quelle taille prévoit-on pour les parents d'un enfant de ~185~ cm ? Comparer avec la taille prévue pour l'enfant de parents de ~185~ cm. Existe-t-il une « force » qui ramène les enfants vers la moyenne ?
5. Un lycée donne des cours de soutien aux ~20~ élèves les plus faibles à un premier test. Au second test, leur moyenne remonte. Peut-on conclure que le soutien est efficace ? Que faudrait-il faire pour le savoir ?
