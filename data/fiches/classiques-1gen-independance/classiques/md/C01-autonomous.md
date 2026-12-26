Ce jeu est inspiré de la fable de La Fontaine « Le Lièvre et la Tortue ». Une piste est faite de ~n~ cases. On lance un dé équilibré à six faces. Si le ~6~ sort, le lièvre bondit jusqu'à l'arrivée et gagne. Sinon, la tortue avance d'une case. On relance le dé jusqu'à la victoire : la tortue gagne si elle parcourt les ~n~ cases avant qu'un ~6~ sorte. Les lancers sont indépendants.

On note ~L~ l'évènement « le lièvre gagne » et ~T~ l'évènement « la tortue gagne ».

1. Qui est avantagé ?
   a. La piste a ~2~ cases. Représenter le jeu par un arbre qui s'arrête dès que la partie est finie. Calculer $P(T)$ et $P(L)$.
   b. La piste a ~4~ cases. Calculer $P(T)$ et $P(L)$. Qui est avantagé ?
2. La piste a ~4~ cases, et la tortue a déjà avancé de ~3~ cases. On note ~A~ cet évènement, « pas de ~6~ aux trois premiers lancers ».
   a. Un joueur dit : « Le ~6~ n'est pas sorti depuis trois lancers, donc il va sortir. » A-t-il raison ?
   b. Calculer $P_A(T)$. Les évènements ~A~ et ~T~ sont-ils indépendants ?
3. Un jeu est équitable si les deux animaux ont la même probabilité de gagner.
   a. Existe-t-il une piste, de ~4~ cases ou d'une autre longueur, qui rend ce jeu équitable ?
   b. On change la règle : le lièvre gagne si le dé donne ~5~ ou ~6~. Existe-t-il maintenant une piste équitable ?
   c. On remplace le dé par une pièce équilibrée. Le lièvre gagne si elle tombe sur pile ; sinon, la tortue avance d'une case. Trouver une piste équitable.
4. On revient à la règle de départ. La fonction `course(n)` simule une partie sur une piste de ~n~ cases et renvoie le nom du gagnant. La fonction `frequence(n)` simule $10\,000$ parties et renvoie la fréquence des victoires de la tortue.

   ```python
   from random import randint

   def course(n):
       for i in range(n):
           if randint(1, 6) == ...:
               return "lièvre"
       return ...

   def frequence(n):
       total = 0
       for i in range(10000):
           if course(n) == ...:
               total = total + 1
       return total / ...
   ```

   a. Recopier et compléter le programme.
   b. Exécuter `frequence(4)` plusieurs fois. Comparer les résultats à la probabilité trouvée à la question 1) b).
