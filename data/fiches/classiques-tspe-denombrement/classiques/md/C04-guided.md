Une **anagramme** d'un mot est un mot formé avec les mêmes lettres, chacune utilisée autant de fois, dans n'importe quel ordre. Ici, le mot obtenu peut n'avoir aucun sens, et le mot de départ compte parmi ses anagrammes : TASHM et MATHS sont deux anagrammes de MATHS.

1. Des lettres toutes différentes.
   a. Combien le mot MATHS a-t-il d'anagrammes ?
   b. On range toutes ces anagrammes par ordre alphabétique, comme dans un dictionnaire. Combien commencent par A ou par H ? Quel est le rang du mot MATHS ?
2. Des lettres répétées. Le mot ANAGRAMME a ~9~ lettres : trois A, deux M, un N, un G, un R et un E.
   a. Première méthode. On peint les trois A et les deux M de couleurs toutes différentes : les ~9~ lettres sont alors distinctes. Combien de mots peut-on former avec ces lettres peintes ? Combien de mots peints donnent la même anagramme quand on efface les couleurs ? En déduire le nombre d'anagrammes.
   b. Seconde méthode. On choisit d'abord les places des trois A parmi les ~9~ places, puis celles des deux M, puis on place les autres lettres. Retrouver le résultat.
3. Avec des contraintes. Combien d'anagrammes de ANAGRAMME :
   a. commencent et finissent par A ?
   b. ont leurs trois A côte à côte ?
   c. ont leurs deux M côte à côte ?
4. Jamais deux A voisins.
   a. On écrit d'abord les ~6~ autres lettres. Combien y a-t-il de façons de le faire ?
   b. Ces ~6~ lettres laissent ~7~ emplacements : avant la première, entre deux lettres, après la dernière. En déduire le nombre d'anagrammes de ANAGRAMME où deux A ne sont jamais voisins.
   c. On choisit au hasard une anagramme de ANAGRAMME, toutes étant équiprobables. Quelle est la probabilité que deux A n'y soient jamais voisins ?
5. Le cas général. Un mot de ~n~ lettres contient ~a~ fois une première lettre, ~b~ fois une deuxième, ~c~ fois une troisième, et ainsi de suite.
   a. Montrer que le nombre de ses anagrammes est $\dfrac{n!}{a!\times b!\times c!\times\ldots}$. Combien le mot MISSISSIPPI a-t-il d'anagrammes ?
   b. Un mot de ~n~ lettres est formé de ~k~ lettres D et de ~n-k~ lettres H. Quel est le nombre de ses anagrammes ? L'expliquer directement, avec des combinaisons.
6. Vérifier avec Python. L'instruction `permutations(mot)` passe en revue toutes les façons de ranger les lettres du mot, comme si elles étaient toutes distinctes. L'instruction `set` ne garde qu'un exemplaire de chaque résultat.

   ```python
   from itertools import permutations

   mots = set(permutations("ANAGRAMME"))
   print(len(mots))
   ```

   a. Combien de rangements ce programme passe-t-il en revue ? Qu'affiche-t-il ?
   b. Pourquoi vaut-il mieux ne pas l'essayer tel quel avec MISSISSIPPI ?
