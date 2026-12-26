L'idée : la tortue n'a qu'un seul chemin pour gagner, ne jamais voir le ~6~. Comme les lancers sont indépendants, on multiplie les probabilités le long de ce chemin.

1.
   a. On note ~S~ l'évènement « le ~6~ sort ». À chaque lancer, le ~6~ sort avec la probabilité $\dfrac{1}{6}$ et ne sort pas avec la probabilité $\dfrac{5}{6}$.

      ```probtree
      S:1/6
      \overline{S}:5/6
        S:1/6
        \overline{S}:5/6
      ```

      La tortue gagne si le ~6~ ne sort pas aux deux lancers. Le lièvre gagne sinon :

      $$\begin{align*} P(T) &= \dfrac{5}{6}\times\dfrac{5}{6}=\dfrac{25}{36} \\ P(L) &= 1-\dfrac{25}{36}=\dfrac{11}{36} \end{align*}$$

      **On a $P(T)=\dfrac{25}{36}$ et $P(L)=\dfrac{11}{36}$ : la tortue est nettement avantagée.**

   b. La tortue gagne si le ~6~ ne sort à aucun des ~4~ lancers. Ils sont indépendants, donc :

      $$\begin{align*} P(T) &= \left(\dfrac{5}{6}\right)^4=\dfrac{625}{1296}\approx0.482 \\ P(L) &= 1-\dfrac{625}{1296}=\dfrac{671}{1296}\approx0.518 \end{align*}$$

      **Le lièvre est un peu avantagé** : il gagne environ ~52~ parties sur ~100~.

2.
   a. **Non.** Les lancers sont indépendants : le dé n'a pas de mémoire. La probabilité d'obtenir ~6~ au quatrième lancer est toujours $\dfrac{1}{6}$.
   b. Si la tortue gagne, alors le ~6~ n'est pas sorti aux trois premiers lancers : quand ~T~ est réalisé, ~A~ l'est aussi. Donc $P(A\cap T)=P(T)=\dfrac{625}{1296}$. De plus, $P(A)=\left(\dfrac{5}{6}\right)^3=\dfrac{125}{216}$. On obtient :

      $$\begin{align*} P_A(T) &= \dfrac{P(A\cap T)}{P(A)} \\ &= \dfrac{625}{1296}\times\dfrac{216}{125} \\ &= \dfrac{5}{6} \end{align*}$$

      On pouvait le prévoir : il reste un seul ~6~ à éviter. Or $P_A(T)\approx0.833$ et $P(T)\approx0.482$ : ces probabilités sont différentes. **Les évènements ~A~ et ~T~ ne sont pas indépendants** : la tortue est presque arrivée, ses chances ont augmenté.

      Il ne faut pas confondre : les **lancers** sont indépendants entre eux, mais les évènements ~A~ et ~T~ dépendent tous les deux des trois premiers lancers.

3.
   a. Sur une piste de ~n~ cases, la tortue doit éviter le ~6~ pendant ~n~ lancers indépendants. Elle gagne avec la probabilité $\left(\dfrac{5}{6}\right)^n$. On reconnaît une suite géométrique de raison $\dfrac{5}{6}$ : ses termes sont strictement positifs et sa raison est plus petite que ~1~, donc elle est décroissante.

      | $n$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- |
      | $\left(\dfrac{5}{6}\right)^n$ | $0.833$ | $0.694$ | $0.579$ | $0.482$ |

      On passe de ~0.579~ à ~0.482~ sans prendre la valeur ~0.5~. Ensuite, les termes sont encore plus petits. **Il n'existe pas de piste équitable.** Avec ~4~ cases, on en est tout près.

   b. Maintenant, la tortue avance avec la probabilité $\dfrac{4}{6}=\dfrac{2}{3}$. Elle gagne avec la probabilité $\left(\dfrac{2}{3}\right)^n$. Cette suite est aussi géométrique et décroissante. Pour ~n=1~, on trouve $\dfrac{2}{3}\approx0.667$ ; pour ~n=2~, on trouve $\dfrac{4}{9}\approx0.444$. On passe encore par-dessus ~0.5~. **Il n'existe toujours pas de piste équitable.**
   c. Avec une pièce équilibrée et **une piste d'une seule case**, un seul lancer décide de tout. Le lièvre gagne sur pile, la tortue gagne sur face : chacun a la probabilité $\dfrac{1}{2}$. **Le jeu est équitable.**

4.
   a. Le lièvre gagne si le dé donne ~6~. Si la boucle se termine sans aucun ~6~, la tortue a parcouru toutes les cases.

      ```python
      from random import randint

      def course(n):
          for i in range(n):
              if randint(1, 6) == 6:
                  return "lièvre"
          return "tortue"

      def frequence(n):
          total = 0
          for i in range(10000):
              if course(n) == "tortue":
                  total = total + 1
          return total / 10000
      ```

   b. Le résultat change à chaque exécution. Par exemple, on a obtenu ~0.4837~, puis ~0.4806~, puis ~0.4797~. **Les fréquences sont proches de la probabilité $\dfrac{625}{1296}\approx0.482$**, et s'en écartent rarement de plus de ~0.01~. La simulation confirme le calcul : le lièvre est un peu avantagé sur une piste de ~4~ cases.
