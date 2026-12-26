Ce jeu est inspiré de la fable de La Fontaine « Le Lièvre et la Tortue ». Une piste est faite de ~n~ cases. On lance un dé équilibré à six faces. Si le ~6~ sort, le lièvre bondit jusqu'à l'arrivée et gagne. Sinon, la tortue avance d'une case. On relance le dé jusqu'à la victoire : la tortue gagne si elle parcourt les ~n~ cases avant qu'un ~6~ sorte. Les lancers sont indépendants.

On note ~L~ l'évènement « le lièvre gagne » et ~T~ l'évènement « la tortue gagne ».

1. Découvrir le jeu. La piste a ~4~ cases.
   a. Qui gagne si les lancers donnent ~3~, ~5~, ~1~, ~6~ ? Et s'ils donnent ~2~, ~2~, ~4~, ~5~ ?
   b. En combien de lancers, au plus, la partie se termine-t-elle ?
   c. Avant tout calcul, qui semble avantagé ?
2. Une piste de ~2~ cases.
   a. On note ~S~ l'évènement « le ~6~ sort ». Recopier et compléter l'arbre. Il s'arrête dès que la partie est finie.

      ```probtree
      S:...
      \overline{S}:...
        S:...
        \overline{S}:...
      ```

   b. Calculer $P(T)$, puis $P(L)$.
3. La piste de ~4~ cases.
   a. Quel chemin de l'arbre fait gagner la tortue ? En déduire $P(T)$.
   b. Calculer $P(L)$. Qui est avantagé ?
   c. Reprendre la question avec une piste de ~3~ cases.
4. Le dé a-t-il une mémoire ? La piste a ~4~ cases. La tortue a déjà avancé de ~3~ cases : on note ~A~ cet évènement, « pas de ~6~ aux trois premiers lancers ».
   a. Un joueur dit : « Le ~6~ n'est pas sorti depuis trois lancers, donc il va sortir. » Qu'en penser ?
   b. Expliquer pourquoi $P(A\cap T)=P(T)$. Calculer alors $P_A(T)$.
   c. Comparer $P_A(T)$ et $P(T)$. Les évènements ~A~ et ~T~ sont-ils indépendants ?
5. Peut-on rendre le jeu équitable, c'est-à-dire donner la même probabilité de gagner aux deux animaux ? On note $p(n)$ la probabilité que la tortue gagne sur une piste de ~n~ cases.
   a. Exprimer $p(n)$ en fonction de ~n~. Quelle est la nature de la suite ~p~ ? Donner son sens de variation.
   b. Recopier et compléter le tableau, en arrondissant à ~0.001~ près. Existe-t-il une piste équitable ?

      | $n$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- |
      | $p(n)$ | $\ldots$ | $\ldots$ | $\ldots$ | $\ldots$ |

   c. On prend une piste de ~4~ cases et un dé équilibré à dix faces, numérotées de ~1~ à ~10~. Le lièvre gagne si le ~10~ sort. Qui est avantagé ?
