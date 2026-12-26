En 1754, dans l'article « Croix ou pile » de l'*Encyclopédie*, le mathématicien d'Alembert pose cette question : on lance une pièce deux fois ; quelle est la probabilité d'obtenir au moins une fois pile ?

Il défend la réponse $\dfrac{2}{3}$. Voici son raisonnement. Si pile sort au premier lancer, la partie est finie. Il reste donc trois cas : P (pile tout de suite), FP (face, puis pile) et FF (deux fois face). Deux cas sur trois sont favorables.

La pièce est supposée équilibrée : à chaque lancer, pile et face ont la même probabilité.

1. On effectue toujours les deux lancers.
   a. Écrire les quatre issues possibles. Pourquoi peut-on les supposer équiprobables ?
   b. Calculer la probabilité d'obtenir au moins une fois pile.
2. La partie de d'Alembert : on s'arrête dès que pile sort, et au plus tard après deux lancers.
   a. Représenter cette partie par un arbre pondéré.
   b. Calculer la probabilité de chacun des trois cas P, FP et FF. Sont-ils équiprobables ?
   c. Chaque chemin de l'arbre est une issue : on additionne les probabilités des chemins favorables. Retrouver le résultat de la question 1) b). Quelle est l'erreur de d'Alembert ?
3. Départager par l'expérience. L'instruction `randint(0, 1)` renvoie ~0~ ou ~1~ au hasard ; ici, ~1~ représente pile.
   a. La fonction `partie()` effectue deux lancers. Elle renvoie ~1~ si pile sort au moins une fois, et ~0~ sinon. La fonction `frequence(n)` simule ~n~ parties et renvoie la fréquence des parties où pile est sorti. Compléter les pointillés.

      ```python
      from random import randint

      def partie():
          a = randint(0, 1)
          b = randint(0, 1)
          if .........:
              return 1
          return 0

      def frequence(n):
          total = 0
          for k in range(n):
              total = total + .........
          return .........
      ```

   b. Un appel de `frequence(10000)` a renvoyé ~0.7545~. Laquelle des deux réponses faut-il écarter : celle de la question 1) b) ou $\dfrac{2}{3}$ ?
   c. Trois appels de `frequence(10)` ont renvoyé ~0.8~, ~0.7~ et ~1~. Peut-on trancher avec ces résultats ?
   d. La simulation démontre-t-elle le résultat de la question 1) b) ?
4. La même erreur ailleurs. Pour chaque phrase, expliquer l'erreur, puis donner la bonne probabilité.
   a. « En deux lancers, le nombre de piles est ~0~, ~1~ ou ~2~. Chacune de ces valeurs a donc la probabilité $\dfrac{1}{3}$. »
   b. « On lance deux dés équilibrés. La somme va de ~2~ à ~12~ : il y a ~11~ valeurs. La probabilité d'obtenir ~7~ est donc $\dfrac{1}{11}$. »
5. Trois lancers. On lance la pièce au plus trois fois, et on s'arrête dès que pile sort.
   a. Écrire les quatre cas possibles. Quelle probabilité d'obtenir pile le raisonnement de d'Alembert donnerait-il ?
   b. Calculer la vraie probabilité. On pourra utiliser l'évènement contraire.
   c. À quelle condition peut-on calculer une probabilité en comptant les cas ?
