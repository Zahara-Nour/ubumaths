L'idée est de vérifier si les cas comptés ont tous la même probabilité. S'ils ne l'ont pas, compter ne suffit pas.

1. **Avec deux lancers.** Les issues sont PP, PF, FP et FF. La pièce est équilibrée : on suppose ces quatre issues équiprobables. Trois d'entre elles contiennent au moins un pile. **La probabilité est $\dfrac{3}{4}$.**

   **Avec l'arbre de la partie arrêtée.** Après face au premier lancer, on lance une seconde fois.

   ```probtree
   Pile:1/2
   Face:1/2
     Pile:1/2
     Face:1/2
   ```

   Le cas P a la probabilité $\dfrac{1}{2}$. Les cas FP et FF ont chacun la probabilité $\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{1}{4}$. Les chemins favorables sont P et FP :

   $$\dfrac{1}{2}+\dfrac{1}{4}=\dfrac{3}{4}$$

   On retrouve le même résultat. **D'Alembert a fait comme si ses trois cas étaient équiprobables**, alors que P est deux fois plus probable que FP ou FF.

2. On représente pile par ~1~ et face par ~0~. Pile sort au moins une fois si la somme des deux lancers vaut au moins ~1~.

   ```python
   from random import randint

   def frequence(n):
       total = 0
       for k in range(n):
           a = randint(0, 1)
           b = randint(0, 1)
           if a + b >= 1:
               total = total + 1
       return total / n
   ```

   Par exemple, trois appels de `frequence(10)` ont renvoyé ~0.8~, ~0.7~ et ~1~ : les fréquences varient trop. **Avec ~n=10~, on ne peut pas trancher.**

   Un appel de `frequence(10000)` a renvoyé ~0.7545~. C'est à moins de ~0.01~ de ~0.75~, mais à plus de ~0.08~ de $\dfrac{2}{3}\approx0.667$. **Avec ~n=10000~, on peut écarter $\dfrac{2}{3}$.**

   **Ce n'est pas une démonstration** : une fréquence change à chaque appel, et elle est seulement proche de la probabilité. C'est le calcul de la question 1) qui démontre le résultat.

3.
   a. Les trois valeurs ne sont pas équiprobables. On revient aux quatre issues équiprobables PP, PF, FP et FF.

      | Nombre de piles | $0$ | $1$ | $2$ |
      | --- | --- | --- | --- |
      | Issues | FF | PF, FP | PP |
      | Probabilité | $\dfrac{1}{4}$ | $\dfrac{1}{2}$ | $\dfrac{1}{4}$ |

      **Les bonnes probabilités sont $\dfrac{1}{4}$, $\dfrac{1}{2}$ et $\dfrac{1}{4}$.**

   b. Les ~11~ sommes ne sont pas équiprobables : ~2~ s'obtient seulement avec ~1+1~, alors que ~7~ s'obtient de plusieurs façons. On distingue les deux dés. Il y a ~6*6=36~ couples, équiprobables car les dés sont équilibrés.

      Les couples de somme ~7~ sont $(1\,;6)$, $(2\,;5)$, $(3\,;4)$, $(4\,;3)$, $(5\,;2)$ et $(6\,;1)$ : il y en a ~6~. **La probabilité d'obtenir ~7~ est $\dfrac{6}{36}=\dfrac{1}{6}$.**

4. Les cas sont P, FP, FFP et FFF. Trois cas sur quatre sont favorables : **d'Alembert donnerait $\dfrac{3}{4}$**.

   Mais ces cas ne sont pas équiprobables. L'évènement contraire est « ne jamais obtenir pile », c'est-à-dire FFF, de probabilité $\dfrac{1}{2}\times\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{1}{8}$. Donc la probabilité d'obtenir pile est :

   $$1-\dfrac{1}{8}=\dfrac{7}{8}$$

   **La vraie probabilité est $\dfrac{7}{8}$.** Compter les cas ne suffit pas : il faut des cas équiprobables.
