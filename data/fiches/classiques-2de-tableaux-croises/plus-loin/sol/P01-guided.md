L'idée est de comparer le tableau observé à celui qu'on attendrait si le traitement ne changeait rien, puis de demander à une simulation si le hasard seul produit souvent un écart aussi grand.

1.
   a. On place les données de l'énoncé. On complète par différence, puis on additionne.

      | | guéries | malades | total |
      | --- | --- | --- | --- |
      | traitement | $60$ | $40$ | $100$ |
      | placebo | $50$ | $50$ | $100$ |
      | total | $110$ | $90$ | $200$ |

   b. Parmi les personnes traitées, la fréquence des guérisons est $\dfrac{60}{100}$, soit **~60~ %**. Parmi celles qui ont reçu le placebo, elle est de $\dfrac{50}{100}$, soit **~50~ %**. Parmi les ~200~ personnes, elle est de $\dfrac{110}{200}$, soit **~55~ %**.

   c. Oui, il semble meilleur : la fréquence des guérisons est plus grande de ~10~ points de pourcentage, puisque ~60-50=10~.

      Mais deux séries de ~100~ lancers de la même pièce donnent rarement exactement le même nombre de « pile ». De même, deux groupes soignés de la même façon n'auraient pas forcément le même nombre de guérisons. **L'écart observé ne suffit donc pas : il faut savoir si le hasard peut le produire facilement.**

2.
   a. Si le traitement ne changeait rien, on attendrait dans chaque groupe la fréquence calculée sur les ~200~ personnes, ~55~ %. Chaque groupe compte ~100~ personnes : on attend $0.55\times100=55$ personnes guéries et ~100-55=45~ encore malades.

      | | guéries | malades | total |
      | --- | --- | --- | --- |
      | traitement | $55$ | $45$ | $100$ |
      | placebo | $55$ | $45$ | $100$ |
      | total | $110$ | $90$ | $200$ |

   b. Pour le traitement, les écarts sont ~60-55=5~ et ~40-45=-5~. Pour le placebo, ce sont ~50-55=-5~ et ~50-45=5~.

      La somme des quatre écarts est $5-5-5+5=0$. **Les écarts positifs et négatifs se compensent : la somme ne mesure rien.** C'est toujours le cas, car les deux tableaux ont les mêmes totaux. Un carré n'est jamais négatif : les carrés ne se compensent pas.

   c. On divise chaque carré par l'effectif attendu, puis on ajoute :

      $$\begin{align*} \chi^2 &= \dfrac{5^2}{55}+\dfrac{(-5)^2}{45}+\dfrac{(-5)^2}{55}+\dfrac{5^2}{45} \\ &= \dfrac{50}{55}+\dfrac{50}{45} \\ &= \dfrac{10}{11}+\dfrac{10}{9} \\ &= \dfrac{200}{99} \end{align*}$$

      **Donc $\chi^2\approx2.02$.**

   d. On ajoute quatre nombres positifs ou nuls. Leur somme est égale à ~0~ seulement si les quatre sont nuls, donc si les quatre écarts sont nuls. **$\chi^2=0$ quand le tableau observé est exactement le tableau attendu, et seulement dans ce cas.** Les deux groupes ont alors la même fréquence de guérison. Réciproquement, si les deux fréquences sont égales, elles sont égales à la fréquence parmi toutes les personnes : l'observé est égal à l'attendu, et $\chi^2=0$.

3.
   a. La fréquence des guérisons parmi les ~200~ personnes est ~0.55~. Dans `khi2`, les deux groupes ont la même taille. On attend donc `g` guérisons dans chacun, la moitié du total `a + b`.

      ```python
      from random import random

      def guerisons(n):
          total = 0
          for i in range(n):
              if random() < 0.55:
                  total = total + 1
          return total

      def khi2(a, b):
          # effectifs attendus dans chaque groupe
          g = (a + b) / 2   # personnes guéries
          m = 100 - g       # encore malades
          s = (a - g) ** 2 / g
          s = s + (b - g) ** 2 / g
          s = s + (100 - a - m) ** 2 / m
          s = s + (100 - b - m) ** 2 / m
          return s

      def frequence(seuil):
          compteur = 0
          for i in range(10000):
              a = guerisons(100)
              b = guerisons(100)
              if khi2(a, b) > seuil:
                  compteur = compteur + 1
          return compteur / 10000
      ```

   b. On lit que, pour un traitement inutile, $\chi^2$ dépasse ~2~ dans ~17.0~ % des essais. Or $\dfrac{200}{99}$ est à peine plus grand que ~2~. Avec `frequence(2.02)`, on a obtenu ~16.2~ %. **Le hasard seul produit un écart au moins aussi grand environ une fois sur six : ce n'est pas rare.**

   c. On a $2.02\leqslant3.84$. **L'écart n'est pas significatif : on ne peut pas conclure.** Les ~10~ points d'écart peuvent venir du traitement, mais aussi du hasard du tirage au sort.

   d. Peut-on affirmer que le traitement est inutile ? **Non. Ne pas conclure n'est pas prouver que le traitement est inutile.** Le hasard suffit à expliquer l'écart, mais un traitement utile l'expliquerait aussi. L'essai est peut-être trop petit pour trancher.

4.
   a. Les fréquences sont les mêmes que dans le premier essai : $\dfrac{600}{1000}$, soit ~60~ %, et $\dfrac{500}{1000}$, soit ~50~ %. Parmi toutes les personnes, c'est $\dfrac{1100}{2000}$, soit ~55~ %. On attend donc ~550~ personnes guéries et ~450~ encore malades dans chaque groupe. Les quatre écarts sont ~50~, ~-50~, ~-50~ et ~50~.

      $$\begin{align*} \chi^2 &= 2\times\dfrac{50^2}{550}+2\times\dfrac{50^2}{450} \\ &= \dfrac{100}{11}+\dfrac{100}{9} \\ &= \dfrac{2000}{99} \end{align*}$$

      **Donc $\chi^2\approx20.2$, bien plus que ~3.84~ : l'écart est significatif.** On juge qu'il n'est pas dû au hasard. Avec les mêmes fréquences, des groupes plus grands permettent de conclure.

   b. La fréquence des guérisons parmi toutes les personnes est encore ~55~ %. Dans chaque groupe, on attend $0.55\times100k=55k$ personnes guéries et ~100k-55k=45k~ encore malades. Les écarts sont ~60k-55k=5k~ et ~40k-45k=-5k~ pour le traitement, ~-5k~ et ~5k~ pour le placebo.

      Le carré de ~5k~ est ~25k^2~, et celui de ~-5k~ aussi. On simplifie par ~k~, qui n'est pas nul :

      $$\begin{align*} \chi^2 &= 2\times\dfrac{25k^2}{55k}+2\times\dfrac{25k^2}{45k} \\ &= \dfrac{10k}{11}+\dfrac{10k}{9} \\ &= \dfrac{90k+110k}{99} \end{align*}$$

      **Donc $\chi^2=\dfrac{200k}{99}$.** Contrôle : pour ~k=1~ et ~k=10~, on retrouve les deux essais. Quand les groupes sont ~k~ fois plus grands, $\chi^2$ est ~k~ fois plus grand.

   c. On cherche ~k~ tel que $\dfrac{200k}{99}>3.84$. On multiplie par ~99~, puis on divise par ~200~ ; ces nombres sont positifs :

      $$\begin{align*} 200k &> 380.16 \\ k &> 1.9008 \end{align*}$$

      Le plus petit entier qui convient est ~2~, et on a alors $\chi^2=\dfrac{400}{99}\approx4.04$. **Avec ~200~ personnes par groupe, l'écart devient significatif.**

   d. On calcule $\chi^2$ pour ~a~ guérisons avec le traitement et ~50~ avec le placebo. Par exemple, pour ~a=64~, on attend $\dfrac{64+50}{2}=57$ personnes guéries et ~43~ encore malades dans chaque groupe. Les écarts sont ~7~, ~-7~, ~-7~ et ~7~ :

      $$\begin{align*} \chi^2 &= 2\times\dfrac{7^2}{57}+2\times\dfrac{7^2}{43} \\ &\approx 3.998 \end{align*}$$

      Voici les valeurs voisines, arrondies à ~0.01~.

      | ~a~ | $60$ | $61$ | $62$ | $63$ | $64$ |
      | --- | --- | --- | --- | --- | --- |
      | $\chi^2$ | $2.02$ | $2.45$ | $2.92$ | $3.44$ | $4.00$ |

      Pour ne rien oublier, on ajoute ces lignes au programme. Elles essaient toutes les valeurs à partir de ~50~ et affichent la première qui convient, ~64~.

      ```python
      a = 50
      while khi2(a, 50) <= 3.84:
          a = a + 1
      print(a)
      ```

      **Il faut au moins ~64~ guérisons sur ~100~ avec le traitement.**

5.
   a. Avec un traitement inutile, l'écart est significatif environ ~5~ fois sur ~100~. Pour ~20~ essais, on a $20\times0.05=1$. **On peut s'attendre à environ un écart significatif, donc à une fausse découverte.** Ce n'est pas une certitude : il peut n'y en avoir aucune, ou y en avoir plusieurs.

   b. **Le journal cache les ~19~ autres essais.** Ses lecteurs croient à une découverte. Pourtant, à force de faire des essais, on finit presque toujours par obtenir un écart significatif, même si aucun traitement ne marche.

      **Pour contrôler, on recommence l'essai de ce traitement avec d'autres personnes.** S'il est inutile, un nouvel écart significatif est peu probable : environ ~5~ fois sur ~100~.

6.
   a. Le traitement est-il pour autant très efficace ? **Non. Un $\chi^2$ très grand dit que l'écart n'est sans doute pas dû au hasard, pas que l'écart est grand.** Ici, le traitement fait passer la fréquence des guérisons de ~50~ % à ~60~ % : l'écart est de ~10~ points de pourcentage, comme dans le premier essai. C'est la taille des groupes qui a fait grandir $\chi^2$. Pour juger l'efficacité, on regarde les fréquences.

   b. **Non.** Les personnes jeunes guérissent peut-être plus facilement, même sans traitement. Les deux groupes diffèrent alors par le traitement **et** par l'âge, et on ne peut pas savoir laquelle des deux causes a joué. Le test dit seulement que le hasard n'explique sans doute pas l'écart. **C'est le tirage au sort qui permet d'écarter les autres causes** : il tend à répartir les personnes jeunes entre les deux groupes.
