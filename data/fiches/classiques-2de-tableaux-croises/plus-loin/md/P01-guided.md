On essaie un nouveau traitement. On tire au sort deux groupes de ~100~ personnes malades. Le premier groupe reçoit le traitement. Le second reçoit un **placebo** : un faux médicament, sans substance active. Au bout d'un mois, ~60~ personnes du premier groupe et ~50~ personnes du second sont guéries. Les autres sont encore malades. Ces données sont inventées.

Cet écart est-il dû au traitement, ou seulement au hasard ? Pour en juger, on utilise un outil proposé par Karl Pearson en 1900 : le **test du $\chi^2$**.

1. Les résultats de l'essai.
   a. Recopier et compléter le tableau.

      | | guéries | malades | total |
      | --- | --- | --- | --- |
      | traitement | | | |
      | placebo | | | |
      | total | | | |

   b. Calculer la fréquence des guérisons parmi les personnes traitées, puis parmi celles qui ont reçu le placebo, puis parmi les ~200~ personnes.
   c. Le traitement semble-t-il meilleur que le placebo ? On lance ~100~ fois une pièce équilibrée, puis encore ~100~ fois. Obtient-on forcément le même nombre de « pile » ? Que faut-il en retenir pour l'essai ?

2. Mesurer l'écart.

   **L'outil : l'indicateur $\chi^2$.** On lit « khi-deux ». C'est le nom d'un nombre, et non un carré à calculer. Il mesure l'écart entre le tableau observé et le tableau qu'on attendrait si les deux groupes se comportaient de la même façon.

   *Exemple.* On demande à ~50~ élèves de seconde et à ~50~ élèves de première s'ils font du sport en club. Ces données sont inventées. Voici le tableau **observé**.

   | | sport | pas de sport | total |
   | --- | --- | --- | --- |
   | seconde | $30$ | $20$ | $50$ |
   | première | $20$ | $30$ | $50$ |
   | total | $50$ | $50$ | $100$ |

   *Étape 1 : le tableau attendu.* Parmi tous les élèves, la fréquence de ceux qui font du sport est $\dfrac{50}{100}$, soit ~50~ %. Si le niveau ne changeait rien, on attendrait cette fréquence dans chaque groupe : $0.5\times50=25$ élèves qui font du sport, et ~50-25=25~ qui n'en font pas. Les totaux ne changent pas. Voici le tableau **attendu**.

   | | sport | pas de sport | total |
   | --- | --- | --- | --- |
   | seconde | $25$ | $25$ | $50$ |
   | première | $25$ | $25$ | $50$ |
   | total | $50$ | $50$ | $100$ |

   *Étape 2 : les écarts.* Dans chacune des quatre cases, sans les totaux, on calcule « observé − attendu ». On trouve ~30-25=5~ et ~20-25=-5~ pour la seconde, puis ~20-25=-5~ et ~30-25=5~ pour la première.

   *Étape 3 : l'indicateur.* Dans chaque case, on met l'écart au carré, puis on divise par l'effectif attendu. On ajoute les quatre résultats :

   $$\begin{align*} \chi^2 &= \dfrac{5^2}{25}+\dfrac{(-5)^2}{25}+\dfrac{(-5)^2}{25}+\dfrac{5^2}{25} \\ &= 1+1+1+1 \\ &= 4 \end{align*}$$

   *Pourquoi diviser ?* Un écart de ~5~ compte beaucoup si on attendait ~10~ personnes, et très peu si on en attendait ~1000~. En effet, $\dfrac{5^2}{10}=2.5$ et $\dfrac{5^2}{1000}=0.025$.

   **Plus $\chi^2$ est grand, plus le tableau observé est loin du tableau attendu.**

   a. On revient à l'essai. Dresser le tableau attendu si le traitement ne changeait rien.
   b. Calculer les quatre écarts « observé − attendu », puis leur somme. Pourquoi met-on les écarts au carré avant de les ajouter ?
   c. Calculer $\chi^2$. Arrondir à ~0.01~.
   d. Dans quel cas l'indicateur $\chi^2$ est-il égal à ~0~ ? Que peut-on dire alors des fréquences de guérison dans les deux groupes ?

3. Est-ce un grand écart ?

   **Une simulation : que fait le hasard tout seul ?** On imagine un traitement inutile. Chaque personne guérit alors avec la même probabilité, quel que soit son groupe. Pour cette probabilité, on prend la fréquence des guérisons parmi les ~200~ personnes de l'essai. On simule ~10000~ essais de ce genre, avec deux groupes de ~100~ personnes à chaque fois. Le programme contient trois fonctions.

   La fonction `guerisons(n)` simule un groupe de `n` personnes et renvoie le nombre de personnes guéries. On rappelle que `random()` donne un nombre au hasard entre ~0~ et ~1~ : par exemple, `random() < 0.3` est vrai avec la probabilité ~0.3~.

   La fonction `khi2(a, b)` renvoie la valeur de $\chi^2$ pour deux groupes de ~100~ personnes, avec `a` guérisons dans le premier et `b` dans le second.

   La fonction `frequence(seuil)` simule ~10000~ essais et renvoie la fréquence de ceux où $\chi^2$ dépasse `seuil`.

   ```python
   from random import random

   def guerisons(n):
       total = 0
       for i in range(n):
           if random() < ......... :
               total = total + 1
       return total

   def khi2(a, b):
       # effectifs attendus dans chaque groupe
       g = (a + b) / 2   # personnes guéries
       m = 100 - g       # encore malades
       s = (a - g) ** 2 / g
       s = s + (b - g) ** 2 / .........
       s = s + (100 - a - m) ** 2 / m
       s = s + (100 - b - m) ** 2 / .........
       return s

   def frequence(seuil):
       compteur = 0
       for i in range(10000):
           a = guerisons(100)
           b = guerisons(100)
           if khi2(a, b) > seuil:
               compteur = .........
       return compteur / 10000
   ```

   Voici des résultats obtenus avec ce programme, arrondis à ~0.1~ %. Une autre exécution en donnerait d'autres, un peu différents.

   | seuil | essais où $\chi^2$ dépasse le seuil |
   | --- | --- |
   | $1$ | $30.8$ % |
   | $2$ | $17.0$ % |
   | $3.84$ | $5.5$ % |
   | $6.63$ | $0.9$ % |

   **La règle d'usage.** Pour un tableau à deux lignes et deux colonnes (sans compter les totaux), on compare $\chi^2$ à ~3.84~. Si $\chi^2>3.84$, on juge l'écart trop grand pour être mis sur le compte du hasard : on dit qu'il est **significatif**. Si $\chi^2\leqslant3.84$, on ne conclut pas.

   *Pourquoi ~3.84~ ?* Quand le traitement est inutile, $\chi^2$ dépasse ce nombre environ ~5~ fois sur ~100~. On conclut alors à tort : c'est le risque qu'on accepte. On admet que la règle vaut aussi pour d'autres tailles de groupes, s'ils ne sont pas trop petits.

   a. Compléter les quatre lignes à trous du programme.
   b. Quand le traitement est inutile, est-il rare d'obtenir un $\chi^2$ au moins aussi grand que celui de la question 2) c) ? Utiliser le tableau des résultats.
   c. Appliquer la règle d'usage à l'essai.
   d. Une personne affirme : « Cet essai prouve que le traitement est inutile. » A-t-elle raison ?

4. La taille des groupes compte.
   a. Un autre essai porte sur ~1000~ personnes par groupe. Il y a ~600~ guérisons avec le traitement et ~500~ avec le placebo. Comparer les fréquences à celles du premier essai. Calculer $\chi^2$, arrondi à ~0.1~, et conclure.
   b. Plus généralement, ~k~ est un entier et $k\geqslant1$. Chaque groupe compte ~100k~ personnes. Il y a ~60k~ guérisons avec le traitement et ~50k~ avec le placebo. Écrire les effectifs attendus et les écarts en fonction de ~k~, puis exprimer $\chi^2$ en fonction de ~k~.
   c. Quelle est la plus petite valeur de ~k~ pour laquelle l'écart est significatif ? Combien de personnes y a-t-il alors dans chaque groupe ?
   d. On revient à ~100~ personnes par groupe, avec ~50~ guérisons pour le placebo. Combien faut-il de guérisons, au minimum, avec le traitement pour que l'écart soit significatif en sa faveur ? Utiliser `khi2(a, 50)` ou la calculatrice.

5. Vingt traitements inutiles. On teste ~20~ traitements différents, tous inutiles. Pour chacun, on tire au sort deux nouveaux groupes et on applique la règle d'usage.
   a. Combien d'écarts significatifs peut-on s'attendre à trouver parmi ces ~20~ essais ?
   b. Un journal ne parle que d'un essai dont l'écart est significatif. Pourquoi trompe-t-il ses lecteurs ? Que faire pour contrôler ce résultat ?

6. Ce que le test ne dit pas.
   a. Dans l'essai de la question 4) a), peut-on dire que le traitement est très efficace, parce que $\chi^2$ est très grand ?
   b. Dans un autre essai, on n'a pas tiré les groupes au sort : les personnes les plus jeunes ont toutes reçu le traitement. L'écart est significatif. Peut-on affirmer qu'il est dû au traitement ?
