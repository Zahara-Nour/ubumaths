Quand les lettres sont toutes différentes, une anagramme est une permutation. Quand une lettre se répète, plusieurs permutations donnent le même mot : il faut diviser.

1.
   a. Les ~9~ lettres peintes sont distinctes : elles forment $9!=362\,880$ mots, qui sont les permutations de ces lettres. Partons d'une anagramme sans couleurs, et peignons-la : il y a $3!$ façons de répartir les couleurs sur les A et $2!$ façons de les répartir sur les M. Chaque anagramme est donc obtenue à partir de $3!\times2!=12$ mots peints. Le nombre d'anagrammes est :

      $$\dfrac{9!}{3!\times2!}=\dfrac{362\,880}{12}=30\,240$$

   b. Les places des A forment une combinaison de ~3~ places parmi ~9~, celles des M une combinaison de ~2~ places parmi les ~6~ restantes. Les ~4~ lettres N, G, R, E se rangent dans les ~4~ dernières places de $4!$ façons. D'après le principe multiplicatif :

      $$\dbinom{9}{3}\times\dbinom{6}{2}\times4!=84\times15\times24=30\,240$$

      **Les deux méthodes donnent $30\,240$ anagrammes.**

2. On écrit d'abord les ~6~ autres lettres, M, M, N, G, R, E. Le M se répète deux fois, donc il y a $\dfrac{6!}{2!}=360$ façons de le faire.

   Ces ~6~ lettres laissent ~7~ emplacements : avant la première, entre deux lettres, après la dernière. Deux A ne sont jamais voisins quand chaque emplacement reçoit au plus un A. On choisit donc ~3~ emplacements parmi ~7~ : $\dbinom{7}{3}=35$ choix, quel que soit le rangement des autres lettres. D'après le principe multiplicatif, il y a $360\times35=12\,600$ anagrammes de ce type.

   Les $30\,240$ anagrammes sont équiprobables, donc la probabilité cherchée est :

   $$\dfrac{12\,600}{30\,240}=\dfrac{5}{12}\approx0.417$$

3.
   a. On peint les lettres répétées de couleurs différentes : les ~n~ lettres sont alors distinctes, et il y a $n!$ mots peints. Pour peindre une anagramme donnée, on répartit les couleurs de la première lettre ($a!$ façons), puis celles de la deuxième ($b!$ façons), et ainsi de suite. D'après le principe multiplicatif, chaque anagramme est obtenue à partir de $a!\times b!\times c!\times\ldots$ mots peints. **Le nombre d'anagrammes est donc :**

      $$\dfrac{n!}{a!\times b!\times c!\times\ldots}$$

      Le mot MISSISSIPPI a ~11~ lettres : quatre I, quatre S, deux P et un M.

      $$\dfrac{11!}{4!\times4!\times2!\times1!}=\dfrac{39\,916\,800}{1\,152}=34\,650$$

      **Il a $34\,650$ anagrammes.**
   b. La formule donne $\dfrac{n!}{k!\,(n-k)!}=\dbinom{n}{k}$ : **on retrouve le nombre de combinaisons**. En effet, une anagramme est fixée dès que l'on connaît les places des ~k~ lettres D. C'est une combinaison de ~k~ places parmi ~n~.
