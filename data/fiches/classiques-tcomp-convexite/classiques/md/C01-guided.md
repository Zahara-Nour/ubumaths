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

1. Construire la courbe.
   a. Calculer ~y~, arrondi au millième, pour ~x~ égal à ~0.2~, ~0.4~, ~0.5~, ~0.6~, ~0.8~ et ~0.9~. Que vaut ~y~ pour ~x=0~ et pour ~x=1~ ?
   b. Quelle part de la somme la moitié la plus modeste détient-elle ? Et le dixième le plus aisé ?
   c. On donne deux points de plus : $(0.3\,;0.146)$ et $(0.7\,;0.495)$. Placer tous les points, celui de l'exemple compris, dans un repère et relier chaque point au suivant par un segment.
   d. Quelle serait la courbe si tous les habitants avaient le même niveau de vie ?
2. Comprendre sa forme. La ligne tracée a dix segments, un par dixième.
   a. Calculer la moyenne des dix niveaux de vie du tableau. Montrer que la pente du segment d'un dixième est le quotient du niveau de vie moyen de ce dixième par cette moyenne.
   b. Calculer la pente du premier segment, puis celle du dernier, au centième. Que signifient ces deux nombres ?
   c. Expliquer pourquoi les pentes augmentent d'un segment au suivant. Que peut-on en dire pour l'allure de la courbe ?
   d. Quel est le premier dixième dont le segment a une pente supérieure à ~1~ ? Interpréter.
3. Un modèle. On remplace la ligne par la courbe de la fonction ~L~ définie sur $[0\,;1]$ par ~L(x)=x e^(x-1)~.
   a. Calculer ~L(0)~ et ~L(1)~. Pourquoi ces deux valeurs sont-elles nécessaires pour une courbe de Lorenz ?
   b. Calculer $L'(x)$ et $L''(x)$. En déduire que ~L~ est strictement croissante et convexe sur $[0\,;1]$.
   c. On note $O(0\,;0)$ et $A(1\,;1)$. En utilisant le segment $[OA]$, montrer que ~L(x)<=x~ pour tout ~x~ de $[0\,;1]$. Interpréter. Le résultat reste-t-il vrai pour toute fonction convexe qui vaut ~0~ en ~0~ et ~1~ en ~1~ ?
   d. Calculer ~L(0.2)~, ~L(0.5)~, ~L(0.6)~, ~L(0.8)~ et ~L(0.9)~ au millième. Comparer aux données. Pour quelle partie de la population le modèle convient-il mal ?
4. Qui est au-dessus de la moyenne ? Le rang d'une personne est la part de la population plus modeste qu'elle. On prolonge le résultat de la question 2) a) : on admet que $L'(x)$ est le quotient du niveau de vie de la personne de rang ~x~ par le niveau de vie moyen.
   a. Montrer que l'équation $L'(x)=1$ a une unique solution ~c~ dans $[0\,;1]$.
   b. À la calculatrice, donner un encadrement de ~c~ d'amplitude ~0.001~. Interpréter.
   c. Pour ~x~ dans $[0\,;1]$, on note ~d(x)=x-L(x)~ l'écart entre la situation d'égalité et le modèle. Étudier les variations de ~d~. Pour quelle valeur de ~x~ l'écart est-il le plus grand ?
   d. Montrer que $d(c)=\dfrac{c^2}{c+1}$ et en donner la valeur arrondie au centième. Quelle part de la somme des niveaux de vie faudrait-il transférer des plus aisés vers les autres pour que tous aient le même niveau de vie ?
5. Comparer des pays. Une répartition est plus inégalitaire qu'une autre si, pour chaque ~x~, les plus modestes y détiennent une part plus petite ou égale.
   a. Soit ~h~ la fonction définie sur $\mathbb{R}$ par ~h(x)=e^(x-1)~. Déterminer la tangente à la courbe de ~h~ au point d'abscisse ~1~. En déduire que ~e^(x-1)>=x~ pour tout réel ~x~.
   b. Dans un pays B, la courbe de Lorenz est celle de la fonction ~M~ définie sur $[0\,;1]$ par ~M(x)=x^2~. Comparer ~L(x)~ et ~M(x)~. Des répartitions données par ~L~ et par ~M~, laquelle est la plus inégalitaire ?
   c. Dans un pays C, c'est celle de la fonction ~N~ définie sur $[0\,;1]$ par $N(x)=\dfrac{x+x^4}{2}$. Vérifier que ~N(0)=0~, que ~N(1)=1~ et que ~N~ est croissante et convexe. Montrer que $N(x)-M(x)=\dfrac{x}{2}(x-1)(x^2+x-1)$.
   d. Étudier le signe de ~N(x)-M(x)~ sur $[0\,;1]$. Comparer, dans les pays B et C, la part de la moitié la plus modeste, puis celle du dixième le plus aisé. Peut-on dire lequel des deux pays est le plus inégalitaire ?
