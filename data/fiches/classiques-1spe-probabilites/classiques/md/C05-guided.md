Une roulette a ~37~ cases équiprobables : ~18~ rouges, ~18~ noires et une verte. Quand on mise sur le rouge et que le rouge sort, on récupère sa mise et on reçoit autant ; sinon, on perd sa mise.

Un joueur pense avoir trouvé une méthode infaillible. Il mise ~10~ euros sur le rouge. Tant qu'il perd, il double sa mise et recommence. Dès que le rouge sort, il s'arrête. Les tours sont indépendants. On note $q=\dfrac{19}{37}$ la probabilité que le rouge ne sorte pas à un tour.

1. Les mises.
   a. Montrer que la mise au tour ~k~ est $10\times2^{k-1}$ euros.
   b. Montrer que, après ~n~ tours perdus, le joueur a perdu $10(2^n-1)$ euros en tout.
   c. Le rouge sort pour la première fois au tour ~k~. Montrer que le gain net du joueur est de ~10~ euros, quel que soit ~k~.
2. Une soirée. Le joueur arrive avec ~1270~ euros.
   a. Combien de tours de suite peut-il perdre, au maximum, avant de ne plus rien avoir ?
   b. On note ~G~ son gain net, en euros, à la fin de la soirée. Donner la loi de ~G~ en fonction de ~q~, puis une valeur approchée des probabilités à ~0.0001~ près.
   c. Calculer $E(G)$, à ~0.01~ près. Interpréter.
3. Et avec plus d'argent ? Le joueur peut maintenant perdre au plus ~n~ tours.
   a. Montrer que $E(G)=10\left(1-(2q)^n\right)$.
   b. Calculer ~2q~. Quel est le signe de $E(G)$ ? Comment évolue $E(G)$ quand ~n~ augmente ?
   c. On remplace la roulette par une pièce équilibrée. Que devient $E(G)$ ?
4. La fonction `soiree()` simule une soirée avec ~1270~ euros et renvoie le gain net du joueur. L'instruction `random()` renvoie un nombre au hasard entre ~0~ et ~1~. Compléter les pointillés.

   ```python
   from random import random

   def soiree():
       mise = 10
       pertes = 0
       for k in range(7):
           if random() < 18/37:
               return .........
           pertes = pertes + mise
           mise = .........
       return .........
   ```

5. Le joueur passe ~100~ soirées indépendantes, avec ~1270~ euros à chaque fois.
   a. Quelle est la probabilité qu'il ne perde jamais tout son argent ?
   b. Que penser de sa méthode « infaillible » ?
