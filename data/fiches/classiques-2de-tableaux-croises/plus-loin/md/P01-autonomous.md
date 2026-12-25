On essaie un nouveau traitement. On tire au sort deux groupes de ~100~ personnes malades. Le premier groupe reçoit le traitement. Le second reçoit un **placebo** : un faux médicament, sans substance active. Au bout d'un mois, ~60~ personnes du premier groupe et ~50~ personnes du second sont guéries. Les autres sont encore malades. Ces données sont inventées.

Cet écart est-il dû au traitement, ou seulement au hasard ? Pour en juger, on utilise un outil proposé par Karl Pearson en 1900 : le **test du $\chi^2$**.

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

**Une simulation : que fait le hasard tout seul ?** On imagine un traitement inutile. Chaque personne guérit alors avec la même probabilité, quel que soit son groupe. Pour cette probabilité, on prend la fréquence des guérisons parmi les ~200~ personnes de l'essai. On simule ~10000~ essais de ce genre, avec deux groupes de ~100~ personnes à chaque fois. Le programme contient trois fonctions.

La fonction `guerisons(n)` simule un groupe de `n` personnes et renvoie le nombre de personnes guéries. On rappelle que `random()` donne un nombre au hasard entre ~0~ et ~1~ : par exemple, `random() < 0.3` est vrai avec la probabilité ~0.3~.

La fonction `khi2(a, b)` renvoie la valeur de $\chi^2$ pour deux groupes de ~100~ personnes, avec `a` guérisons dans le premier et `b` dans le second.

La fonction `frequence(seuil)` simule ~10000~ essais et renvoie la fréquence de ceux où $\chi^2$ dépasse `seuil`.

Voici des résultats obtenus avec ce programme, arrondis à ~0.1~ %. Une autre exécution en donnerait d'autres, un peu différents.

| seuil | essais où $\chi^2$ dépasse le seuil |
| --- | --- |
| $1$ | $30.8$ % |
| $2$ | $17.0$ % |
| $3.84$ | $5.5$ % |
| $6.63$ | $0.9$ % |

**La règle d'usage.** Pour un tableau à deux lignes et deux colonnes (sans compter les totaux), on compare $\chi^2$ à ~3.84~. Si $\chi^2>3.84$, on juge l'écart trop grand pour être mis sur le compte du hasard : on dit qu'il est **significatif**. Si $\chi^2\leqslant3.84$, on ne conclut pas.

*Pourquoi ~3.84~ ?* Quand le traitement est inutile, $\chi^2$ dépasse ce nombre environ ~5~ fois sur ~100~. On conclut alors à tort : c'est le risque qu'on accepte. On admet que la règle vaut aussi pour d'autres tailles de groupes, s'ils ne sont pas trop petits.

1. Le $\chi^2$ de l'essai.
   a. Dresser le tableau croisé observé. Calculer la fréquence des guérisons dans chaque groupe, puis parmi les ~200~ personnes. Que semblent-elles indiquer ?
   b. Dresser le tableau attendu si le traitement ne changeait rien, puis calculer $\chi^2$. Arrondir à ~0.01~.
   c. Pourquoi ne se contente-t-on pas d'ajouter les quatre écarts ? Dans quel cas l'indicateur $\chi^2$ est-il égal à ~0~ ?

2. Le hasard suffit-il ?
   a. Écrire les trois fonctions `guerisons(n)`, `khi2(a, b)` et `frequence(seuil)`.
   b. Que peut-on conclure de l'essai ? Peut-on affirmer que le traitement est inutile ?

3. La taille des groupes compte.
   a. Un essai porte sur ~1000~ personnes par groupe, avec ~600~ guérisons pour le traitement et ~500~ pour le placebo. Que peut-on conclure ? Le traitement est-il pour autant très efficace ?
   b. Plus généralement, chaque groupe compte ~100k~ personnes, où ~k~ est un entier et $k\geqslant1$. Il y a ~60k~ guérisons avec le traitement et ~50k~ avec le placebo. Exprimer $\chi^2$ en fonction de ~k~. À partir de quelle taille de groupe, parmi ces essais, l'écart est-il significatif ?
   c. On revient à ~100~ personnes par groupe, avec ~50~ guérisons pour le placebo. Combien faut-il de guérisons, au minimum, avec le traitement pour que l'écart soit significatif en sa faveur ?

4. Vingt traitements inutiles. On teste ~20~ traitements différents, tous inutiles. Pour chacun, on tire au sort deux nouveaux groupes et on applique la règle d'usage.
   a. Combien d'écarts significatifs peut-on s'attendre à trouver parmi ces ~20~ essais ?
   b. Un journal ne parle que d'un essai dont l'écart est significatif. Pourquoi trompe-t-il ses lecteurs ? Que faire pour contrôler ce résultat ?
