Quand les lettres sont toutes différentes, une anagramme est une permutation. Quand une lettre se répète, plusieurs permutations donnent le même mot : il faut diviser.

1.
   a. Les ~5~ lettres de MATHS sont toutes différentes : une anagramme est une permutation de ces ~5~ lettres. **Il y en a $5!=120$.**
   b. Dans l'ordre alphabétique, les lettres sont A, H, M, S, T. Si la première lettre est fixée, il reste à ranger les ~4~ autres : $4!=24$ mots. **Il y a donc $2\times24=48$ mots qui commencent par A ou par H.** Ils sont tous rangés avant MATHS.

      Viennent ensuite les mots qui commencent par MA. La troisième lettre est H, S ou T. Il y a $2!=2$ mots en MAH et ~2~ mots en MAS, tous avant MATHS. Puis viennent les mots en MAT : MATHS, puis MATSH. Le rang de MATHS est $48+2+2+1$, c'est-à-dire ~53~. **MATHS est le mot numéro ~53~.**

2.
   a. Les ~9~ lettres peintes sont distinctes : il y a $9!=362\,880$ mots peints. Partons d'une anagramme sans couleurs, et peignons-la. Il y a $3!=6$ façons de répartir les trois couleurs sur les A et $2!=2$ façons de répartir les deux couleurs sur les M. Chaque anagramme est donc obtenue à partir de $3!\times2!=12$ mots peints. Si ~x~ est le nombre d'anagrammes, on a $9!=3!\times2!\times x$ :

      $$x=\dfrac{9!}{3!\times2!}=\dfrac{362\,880}{12}=30\,240$$

      **Il y a $30\,240$ anagrammes.**
   b. Les places des A forment une combinaison de ~3~ places parmi ~9~ : $\dbinom{9}{3}=84$ choix. Celles des M forment une combinaison de ~2~ places parmi les ~6~ restantes : $\dbinom{6}{2}=15$ choix. Les ~4~ lettres N, G, R, E se rangent dans les ~4~ dernières places de $4!=24$ façons. D'après le principe multiplicatif, il y a **$84\times15\times24=30\,240$ anagrammes**. On retrouve le résultat.

3.
   a. Un A est au début, un autre à la fin. Il reste à ranger au milieu ~7~ lettres : A, M, M, N, G, R, E, où seul M se répète, deux fois. **Il y a $\dfrac{7!}{2!}=2\,520$ anagrammes.**
   b. On colle les trois A en un seul bloc. On range alors ~7~ objets : le bloc, M, M, N, G, R, E. **Il y a encore $\dfrac{7!}{2!}=2\,520$ anagrammes.**
   c. On colle les deux M en un bloc. On range ~8~ objets : le bloc, A, A, A, N, G, R, E, où A se répète trois fois. **Il y a $\dfrac{8!}{3!}=6\,720$ anagrammes.**

4.
   a. Les ~6~ autres lettres sont M, M, N, G, R, E : **il y a $\dfrac{6!}{2!}=360$ façons de les ranger**.
   b. Deux A ne sont jamais voisins quand chaque emplacement reçoit au plus un A. On choisit donc ~3~ emplacements parmi ~7~ : c'est une combinaison, et il y a $\dbinom{7}{3}=35$ choix, quel que soit le rangement des autres lettres. D'après le principe multiplicatif, **il y a $360\times35=12\,600$ anagrammes**.
   c. Les $30\,240$ anagrammes sont équiprobables. La probabilité est :

      $$\dfrac{12\,600}{30\,240}=\dfrac{5}{12}\approx0.417$$

5.
   a. On peint les lettres répétées de couleurs différentes : il y a $n!$ mots peints. Chaque anagramme est obtenue à partir de $a!\times b!\times c!\times\ldots$ mots peints, car on répartit séparément les couleurs de chaque lettre (principe multiplicatif). **Le nombre d'anagrammes est donc le quotient de $n!$ par ce produit.**

      Le mot MISSISSIPPI a ~11~ lettres : quatre I, quatre S, deux P et un M.

      $$\dfrac{11!}{4!\times4!\times2!\times1!}=\dfrac{39\,916\,800}{1\,152}=34\,650$$

      **Il a $34\,650$ anagrammes.**
   b. D'après la formule, il y en a $\dfrac{n!}{k!\,(n-k)!}=\dbinom{n}{k}$. **Explication directe :** une anagramme est fixée dès que l'on connaît les places des ~k~ lettres D. C'est une combinaison de ~k~ places parmi ~n~.

6.
   a. Il passe en revue les **$9!=362\,880$ rangements** des ~9~ lettres. Il garde un seul exemplaire de chaque mot : **il affiche `30240`**, comme à la question 2).
   b. MISSISSIPPI a ~11~ lettres : le programme passerait en revue $11!=39\,916\,800$ rangements pour ne garder que $34\,650$ mots. Chaque mot serait retrouvé $1\,152$ fois. **Le calcul serait très long pour rien** : la formule donne le résultat tout de suite.
