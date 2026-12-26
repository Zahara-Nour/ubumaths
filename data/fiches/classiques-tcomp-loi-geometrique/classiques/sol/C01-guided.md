On découpe la collection en étapes : chaque nouveau modèle demande une attente, qui suit une loi géométrique.

1.
   a. Ouvrir un paquet est une épreuve à deux issues : le modèle est nouveau (succès) ou il l'a déjà. Il manque ~2~ modèles sur ~6~, donc la probabilité du succès est $\dfrac{2}{6}=\dfrac{1}{3}$. Cette épreuve est répétée de façon identique et indépendante, et ~X~ est le rang du premier succès. **~X~ suit donc la loi géométrique de paramètre $\dfrac{1}{3}$**, notée $\mathcal{G}\left(\dfrac{1}{3}\right)$.
   b. L'évènement $\{X=2\}$ signifie : un échec, puis un succès.

      $$P(X=2)=\dfrac{2}{3}\times\dfrac{1}{3}=\dfrac{2}{9}\approx 0.2222$$

      L'évènement $\{X>5\}$ signifie : les ~5~ premiers paquets sont des échecs.

      $$P(X>5)=\left(\dfrac{2}{3}\right)^5=\dfrac{32}{243}\approx 0.1317$$

   c. L'espérance d'une loi géométrique est l'inverse de son paramètre, donc $E(X)=3$. **Quand il a déjà ~4~ modèles, il doit ouvrir en moyenne ~3~ paquets pour en obtenir un nouveau.**

2.
   a. Il lui manque ~6-i~ modèles : chaque paquet est un succès avec la probabilité $\dfrac{6-i}{6}$. Comme à la question 1) a), l'attente suit une loi géométrique, de paramètre $\dfrac{6-i}{6}$. **Le nombre moyen de paquets est l'inverse : $\dfrac{6}{6-i}$.** Pour ~i=0~, il vaut ~1~ : le premier paquet donne toujours un modèle nouveau.
   b. ~N~ est la somme des six attentes, pour ~i~ allant de ~0~ à ~5~. L'espérance de cette somme est la somme des espérances :

      $$\begin{align*} E(N) &= \dfrac{6}{6}+\dfrac{6}{5}+\dfrac{6}{4}+\dfrac{6}{3}+\dfrac{6}{2}+\dfrac{6}{1} \\ &= 1+1.2+1.5+2+3+6 \\ &= 14.7 \end{align*}$$

      **Il doit ouvrir en moyenne ~14.7~ paquets pour avoir les ~6~ modèles.**

   c. Les trois premiers modèles demandent en moyenne $1+1.2+1.5=3.7$ paquets, et les trois derniers $2+3+6=11$ paquets. **La seconde moitié de la collection coûte environ trois fois plus que la première**, et le dernier modèle demande à lui seul ~6~ paquets en moyenne.

3.
   a. D'après la question 2) a) avec ~i=5~, ~Y~ suit la loi géométrique de paramètre $\dfrac{1}{6}$. On sait que ~Y>10~, et on cherche la probabilité que ~Y~ dépasse ~10+6=16~. Une loi géométrique est sans mémoire :

      $$\begin{align*} P_{Y>10}(Y>16) &= P(Y>6) \\ &= \left(\dfrac{5}{6}\right)^6 \\ &\approx 0.3349 \end{align*}$$

      **Il lui faudra encore plus de ~6~ paquets avec une probabilité d'environ ~0.3349~**, soit environ une chance sur trois.

   b. Les ~10~ échecs passés ne changent rien : le nombre de paquets encore à ouvrir suit la même loi géométrique de paramètre $\dfrac{1}{6}$. **Il doit encore en ouvrir ~6~ en moyenne, exactement comme avant ses ~10~ échecs.** Sa phrase est fausse : le modèle manquant n'est pas « en retard », il n'est pas plus probable qu'au début.

4.
   a. Quand on a déjà ~i~ vignettes différentes, il en manque ~n-i~ : chaque achat est un succès avec la probabilité $\dfrac{n-i}{n}$, et il faut en moyenne $\dfrac{n}{n-i}$ achats. On additionne, pour ~i~ allant de ~0~ à ~n-1~ :

      $$\dfrac{n}{n}+\dfrac{n}{n-1}+\ldots+\dfrac{n}{2}+\dfrac{n}{1}$$

      **Le nombre moyen d'achats est donc :**

      $$n\left(1+\dfrac{1}{2}+\dfrac{1}{3}+\ldots+\dfrac{1}{n}\right)$$

   b. On calcule la somme des inverses, puis on la multiplie par ~n~.

      ```python
      def moyenne(n):
          s = 0
          for k in range(1, n + 1):
              s = s + 1 / k
          return n * s

      for n in [6, 50, 100, 660]:
          print(n, round(moyenne(n), 1))
      ```

      Pour ~n=6~, on retrouve ~14.7~. **Il faut en moyenne environ ~225~ achats pour ~n=50~, ~518.7~ pour ~n=100~ et ~4666~ pour ~n=660~.**

   c. Quand il manque ~50~ vignettes, puis ~49~, et ainsi de suite jusqu'à la dernière, il faut en moyenne :

      $$\dfrac{660}{50}+\dfrac{660}{49}+\ldots+\dfrac{660}{1}$$

      On met ~660~ en facteur :

      $$660\left(1+\dfrac{1}{2}+\ldots+\dfrac{1}{50}\right)\approx 2969$$

      On obtient ce nombre avec `660 / 50 * moyenne(50)`. Il représente $\dfrac{2969}{4666}\approx 63.6$ % du total.

      Pour la seconde moitié, le même calcul avec ~330~ vignettes manquantes donne `660 / 330 * moyenne(330)`, soit environ ~4209~ achats. Il reste pour la première moitié $4666-4209=457$ achats environ.

      **La première moitié de l'album demande environ ~457~ achats, les ~50~ dernières vignettes environ ~2969~.** Mieux vaut donc ne pas finir seul : échanger ses doubles avec des amis, ou commander les dernières vignettes à l'unité si c'est possible.

5.
   a. On garde la liste des modèles obtenus, et on ouvre des paquets tant qu'elle n'est pas complète.

      ```python
      from random import randint

      def collection(n):
          obtenus = []
          paquets = 0
          while len(obtenus) < n:
              paquets = paquets + 1
              v = randint(1, n)
              if v not in obtenus:
                  obtenus.append(v)
          return paquets
      ```

   b. On additionne les résultats de ~10000~ collections, puis on divise.

      ```python
      total = 0
      for k in range(10000):
          total = total + collection(6)
      print(total / 10000)
      ```

      Le résultat change à chaque exécution, mais il est presque toujours compris entre ~14.4~ et ~15~. **La simulation est en accord avec l'espérance calculée, ~14.7~.**
