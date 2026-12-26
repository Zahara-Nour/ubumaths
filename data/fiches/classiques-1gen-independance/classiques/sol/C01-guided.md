L'idée : la tortue n'a qu'un seul chemin pour gagner, ne jamais voir le ~6~. Comme les lancers sont indépendants, on multiplie les probabilités le long de ce chemin.

1.
   a. Avec ~3~, ~5~, ~1~, ~6~, la tortue avance de trois cases, puis le ~6~ sort. **Le lièvre gagne au quatrième lancer.** Avec ~2~, ~2~, ~4~, ~5~, la tortue avance de quatre cases. **La tortue gagne.**
   b. À chaque lancer, soit le lièvre gagne, soit la tortue avance d'une case. Après ~4~ lancers sans ~6~, elle est arrivée. **La partie se termine en ~4~ lancers au plus.**
   c. La réponse est libre. On peut penser que la tortue est avantagée, car le ~6~ est rare. On peut aussi penser au lièvre, car il a plusieurs occasions de gagner. Seul le calcul permet de trancher.

2.
   a. Le dé est équilibré : le ~6~ sort avec la probabilité $\dfrac{1}{6}$, et il ne sort pas avec la probabilité $\dfrac{5}{6}$. Les lancers sont indépendants : ces probabilités sont les mêmes au second lancer.

      ```probtree
      S:1/6
      \overline{S}:5/6
        S:1/6
        \overline{S}:5/6
      ```

   b. La tortue gagne si le ~6~ ne sort pas aux deux lancers. On multiplie le long du chemin :

      $$P(T)=\dfrac{5}{6}\times\dfrac{5}{6}=\dfrac{25}{36}$$

      Le lièvre gagne par deux chemins. On additionne leurs probabilités :

      $$\begin{align*} P(L) &= \dfrac{1}{6}+\dfrac{5}{6}\times\dfrac{1}{6} \\ &= \dfrac{6}{36}+\dfrac{5}{36} \\ &= \dfrac{11}{36} \end{align*}$$

      **On a $P(T)=\dfrac{25}{36}$ et $P(L)=\dfrac{11}{36}$.** Vérification : la somme est égale à ~1~, car l'un des deux animaux gagne toujours. Sur cette piste courte, la tortue est nettement avantagée.

3.
   a. **La tortue gagne par un seul chemin : pas de ~6~ aux quatre lancers.** Les lancers sont indépendants, donc :

      $$P(T)=\left(\dfrac{5}{6}\right)^4=\dfrac{625}{1296}\approx0.482$$

   b. L'évènement ~L~ est le contraire de ~T~ :

      $$P(L)=1-\dfrac{625}{1296}=\dfrac{671}{1296}\approx0.518$$

      **Le lièvre est un peu avantagé** : il gagne environ ~52~ parties sur ~100~.

   c. Sur une piste de ~3~ cases, la tortue doit éviter le ~6~ trois fois :

      $$P(T)=\left(\dfrac{5}{6}\right)^3=\dfrac{125}{216}\approx0.579$$

      Cette probabilité dépasse ~0.5~. **Cette fois, c'est la tortue qui est avantagée.** Une seule case de plus change le favori.

4.
   a. **Le joueur a tort.** Les lancers sont indépendants : le dé n'a pas de mémoire. La probabilité d'obtenir ~6~ au quatrième lancer est toujours $\dfrac{1}{6}$, quels que soient les trois premiers résultats.
   b. Si la tortue gagne, alors le ~6~ n'est pas sorti aux trois premiers lancers : quand ~T~ est réalisé, ~A~ l'est aussi. L'évènement « ~A~ et ~T~ » est donc le même que ~T~. **D'où $P(A\cap T)=P(T)=\dfrac{625}{1296}$.** De plus, $P(A)=\left(\dfrac{5}{6}\right)^3=\dfrac{125}{216}$. On obtient :

      $$\begin{align*} P_A(T) &= \dfrac{P(A\cap T)}{P(A)} \\ &= \dfrac{625}{1296}\div\dfrac{125}{216} \\ &= \dfrac{625}{1296}\times\dfrac{216}{125} \\ &= \dfrac{5}{6} \end{align*}$$

      **On a $P_A(T)=\dfrac{5}{6}$.** C'est normal : il reste une seule case à franchir, donc un seul ~6~ à éviter.

   c. $P_A(T)\approx0.833$ et $P(T)\approx0.482$ : ces probabilités sont différentes. **Les évènements ~A~ et ~T~ ne sont pas indépendants.** Savoir que la tortue est presque arrivée augmente ses chances de gagner.

      Il ne faut pas confondre : les **lancers** sont indépendants entre eux, mais les évènements ~A~ et ~T~ ne le sont pas, car ils dépendent tous les deux des trois premiers lancers.

5.
   a. La tortue doit éviter le ~6~ pendant ~n~ lancers indépendants. **Donc $p(n)=\left(\dfrac{5}{6}\right)^n$.** On passe d'un terme au suivant en multipliant toujours par $\dfrac{5}{6}$. **La suite ~p~ est géométrique, de raison $\dfrac{5}{6}$.** Ses termes sont strictement positifs et sa raison est plus petite que ~1~ : **elle est décroissante**. Plus la piste est longue, moins la tortue a de chances.
   b. À la calculatrice :

      | $n$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- |
      | $p(n)$ | $0.833$ | $0.694$ | $0.579$ | $0.482$ |

      Le jeu serait équitable si $p(n)=0.5$. Or $p(3)>0.5$ et $p(4)<0.5$. La suite est décroissante : avant ~n=3~, les termes sont encore plus grands ; après ~n=4~, ils sont encore plus petits. **Aucun terme n'est égal à ~0.5~ : il n'existe pas de piste équitable.** Avec ~4~ cases, on en est tout près.

   c. À chaque lancer, la tortue avance avec la probabilité $\dfrac{9}{10}=0.9$. Les ~4~ lancers sont indépendants, donc la tortue gagne avec la probabilité ~0.9^4=0.6561~. **La tortue est avantagée** : elle gagne environ ~66~ parties sur ~100~.
