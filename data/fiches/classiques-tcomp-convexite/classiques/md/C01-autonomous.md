On range les habitants de la France métropolitaine du plus modeste au plus aisé, puis on les partage en dix groupes de même effectif, les dixièmes. Le 1er dixième réunit donc les ~10~ % les plus modestes. Le tableau donne le niveau de vie annuel moyen de chaque dixième en 2024. Le niveau de vie d'une personne dépend du revenu de son ménage et du nombre de personnes qui y vivent.

| Dixième | Niveau de vie moyen (en €) |
| --- | --- |
| 1er | $9\,960$ |
| 2e | $15\,890$ |
| 3e | $19\,400$ |
| 4e | $22\,430$ |
| 5e | $25\,310$ |
| 6e | $28\,290$ |
| 7e | $31\,670$ |
| 8e | $36\,040$ |
| 9e | $43\,010$ |
| 10e | $76\,970$ |

Source : Insee, « Niveau de vie moyen par décile », enquête Revenus fiscaux et sociaux.

La **courbe de Lorenz** montre comment la somme des niveaux de vie est partagée. À une part ~x~ de la population, formée des plus modestes, elle associe la part ~y~ de cette somme que ces personnes détiennent. Les nombres ~x~ et ~y~ sont dans $[0\,;1]$.

Exemple : la somme des dix nombres du tableau est $308\,970$. Les dixièmes ont le même effectif, donc le 1er dixième détient la part $\dfrac{9\,960}{308\,970}\approx0.032$. Le point $(0.1\,;0.032)$ est sur la courbe.

1. Construire la courbe de Lorenz : calculer ~y~, au millième, pour ~x~ égal à ~0.2~, ~0.4~, ~0.5~, ~0.6~, ~0.8~ et ~0.9~, placer les points dans un repère, sans oublier celui de l'exemple ni ceux d'abscisses ~0~ et ~1~, et relier chaque point au suivant par un segment. Comparer la part de la moitié la plus modeste à celle du dixième le plus aisé. Quelle serait la courbe si tous les habitants avaient le même niveau de vie ?
2. On imagine la ligne complète, avec un segment par dixième. Exprimer la pente d'un segment à l'aide du niveau de vie moyen du dixième et de la moyenne des dix niveaux de vie. En déduire l'allure de la ligne. Quel est le premier dixième dont le segment a une pente supérieure à ~1~ ? Interpréter.
3. On remplace la ligne par la courbe de la fonction ~L~ définie sur $[0\,;1]$ par ~L(x)=x e^(x-1)~. Montrer que ~L~ est croissante et convexe et que sa courbe est au-dessous de la droite d'équation ~y=x~. Interpréter cette position. Comparer le modèle aux valeurs de la question 1) : pour quelle partie de la population convient-il mal ?
4. Le rang d'une personne est la part de la population plus modeste qu'elle. On admet que $L'(x)$ est le quotient du niveau de vie de la personne de rang ~x~ par le niveau de vie moyen. Montrer que l'équation $L'(x)=1$ a une unique solution ~c~ dans $[0\,;1]$, en donner un encadrement d'amplitude ~0.001~ et interpréter. Montrer que l'écart ~x-L(x)~ est maximal pour ~x=c~. Donner cet écart au centième et expliquer ce qu'il représente pour les personnes dont le niveau de vie dépasse la moyenne.
5. Une répartition est plus inégalitaire qu'une autre si, pour chaque ~x~, les plus modestes y détiennent une part plus petite ou égale. Dans un pays B, la courbe de Lorenz est celle de la fonction ~M~ définie sur $[0\,;1]$ par ~M(x)=x^2~ ; dans un pays C, celle de la fonction ~N~ définie sur $[0\,;1]$ par $N(x)=\dfrac{x+x^4}{2}$. Montrer que $N(x)-M(x)=\dfrac{x}{2}(x-1)(x^2+x-1)$, puis étudier la position relative des deux courbes. Comparer les parts de la moitié la plus modeste, puis celles du dixième le plus aisé. Peut-on dire lequel des deux pays est le plus inégalitaire ?
