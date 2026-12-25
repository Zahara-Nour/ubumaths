L'idée est de vérifier si les cas comptés ont tous la même probabilité. S'ils ne l'ont pas, compter ne suffit pas.

1.
   a. Les quatre issues sont **PP, PF, FP et FF**. La pièce est supposée équilibrée : à chaque lancer, aucun côté n'est favorisé. Aucune des quatre issues n'a donc de raison d'être plus probable qu'une autre. **On les suppose équiprobables : c'est l'hypothèse du modèle.** Chacune a la probabilité $\dfrac{1}{4}$.
   b. Trois issues sur quatre contiennent au moins un pile : PP, PF et FP. **La probabilité est $\dfrac{3}{4}$.**

2.
   a. Après face au premier lancer, on lance une seconde fois.

      ```probtree
      Pile:1/2
      Face:1/2
        Pile:1/2
        Face:1/2
      ```

   b. On multiplie les probabilités le long de chaque chemin.

      - Cas P : $\dfrac{1}{2}$.
      - Cas FP : $\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{1}{4}$.
      - Cas FF : $\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{1}{4}$.

      **Les trois cas ne sont pas équiprobables** : P est deux fois plus probable que chacun des deux autres.

   c. Les chemins favorables sont P et FP :

      $$\dfrac{1}{2}+\dfrac{1}{4}=\dfrac{3}{4}$$

      On retrouve $\dfrac{3}{4}$. D'Alembert a bien trouvé les trois cas, mais **il a fait comme s'ils étaient équiprobables**. En réalité, le cas P regroupe deux issues de la question 1) : PP et PF.

3.
   a. Pile sort au moins une fois si la somme `a + b` vaut ~1~ ou ~2~. On ajoute ensuite le résultat de chaque partie, puis on divise par le nombre de parties.

      ```python
      from random import randint

      def partie():
          a = randint(0, 1)
          b = randint(0, 1)
          if a + b >= 1:
              return 1
          return 0

      def frequence(n):
          total = 0
          for k in range(n):
              total = total + partie()
          return total / n
      ```

      On peut aussi écrire la condition `a == 1 or b == 1`.

   b. Quand ~n~ est grand, la fréquence est en général proche de la probabilité. Ici, ~0.7545~ est à moins de ~0.01~ de ~0.75~, mais à plus de ~0.08~ de $\dfrac{2}{3}\approx0.667$. **On écarte la réponse $\dfrac{2}{3}$.**
   c. Non. Avec ~10~ parties, les fréquences varient beaucoup d'un appel à l'autre. La valeur ~0.7~ est même plus proche de $\dfrac{2}{3}$ que de ~0.75~. **Avec ~n=10~, on ne peut pas trancher.**
   d. **Non.** Une fréquence change à chaque appel, et elle est seulement proche de la probabilité : la simulation ne distingue pas ~0.75~ de ~0.751~, par exemple. Elle permet d'écarter une réponse trop éloignée. **C'est le calcul de la question 1) qui démontre le résultat.**

4.
   a. Les trois valeurs ne sont pas équiprobables. On revient aux quatre issues équiprobables PP, PF, FP et FF.

      | Nombre de piles | $0$ | $1$ | $2$ |
      | --- | --- | --- | --- |
      | Issues | FF | PF, FP | PP |
      | Probabilité | $\dfrac{1}{4}$ | $\dfrac{1}{2}$ | $\dfrac{1}{4}$ |

      **Obtenir un seul pile est deux fois plus probable qu'en obtenir ~0~, ou qu'en obtenir ~2~.**

   b. Les ~11~ sommes ne sont pas équiprobables : ~2~ s'obtient seulement avec ~1+1~, alors que ~7~ s'obtient de plusieurs façons. On distingue les deux dés, par exemple un rouge et un bleu. Il y a ~6*6=36~ couples, équiprobables car les dés sont équilibrés.

      Les couples de somme ~7~ sont $(1\,;6)$, $(2\,;5)$, $(3\,;4)$, $(4\,;3)$, $(5\,;2)$ et $(6\,;1)$ : il y en a ~6~. **La probabilité d'obtenir ~7~ est $\dfrac{6}{36}=\dfrac{1}{6}$.**

5.
   a. Les quatre cas sont **P, FP, FFP et FFF**. Trois cas sur quatre sont favorables : d'Alembert donnerait **$\dfrac{3}{4}$**.
   b. L'évènement contraire est « ne jamais obtenir pile », c'est-à-dire FFF. En suivant le chemin, sa probabilité est $\dfrac{1}{2}\times\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{1}{8}$. Donc la probabilité d'obtenir pile est :

      $$1-\dfrac{1}{8}=\dfrac{7}{8}$$

      **La vraie probabilité est $\dfrac{7}{8}$, et non $\dfrac{3}{4}$.**

   c. **Il faut que les cas comptés soient équiprobables.** Sinon, on additionne les probabilités des cas favorables, qui ne sont pas toutes égales.
