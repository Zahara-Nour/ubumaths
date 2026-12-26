On découpe la collection en étapes : chaque nouveau modèle demande une attente, qui suit une loi géométrique.

1. Supposons qu'il a déjà ~i~ modèles différents, avec ~i~ entier entre ~0~ et ~5~. Ouvrir un paquet est une épreuve à deux issues : le modèle est nouveau (succès) ou il l'a déjà. Il manque ~6-i~ modèles, donc la probabilité du succès est $\dfrac{6-i}{6}$. L'épreuve est répétée de façon identique et indépendante : le rang du premier succès suit la loi géométrique de paramètre $\dfrac{6-i}{6}$. Son espérance est l'inverse du paramètre, $\dfrac{6}{6-i}$.

   On note ~N~ le nombre total de paquets. C'est la somme des six attentes, donc son espérance est la somme des espérances :

   $$\begin{align*} E(N) &= \dfrac{6}{6}+\dfrac{6}{5}+\dfrac{6}{4}+\dfrac{6}{3}+\dfrac{6}{2}+\dfrac{6}{1} \\ &= 1+1.2+1.5+2+3+6 \\ &= 14.7 \end{align*}$$

   **Il doit ouvrir en moyenne ~14.7~ paquets.** Les trois premiers modèles en demandent $1+1.2+1.5=3.7$, et les trois derniers $2+3+6=11$ : **la seconde moitié de la collection coûte environ trois fois plus que la première.**

2. On note ~Y~ le nombre de paquets à ouvrir, à partir du moment où il ne lui manque qu'un modèle, jusqu'à le trouver. D'après la question 1) avec ~i=5~, ~Y~ suit la loi géométrique de paramètre $\dfrac{1}{6}$. On sait que ~Y>10~, et on cherche la probabilité que ~Y~ dépasse ~10+6=16~. Une loi géométrique est sans mémoire :

   $$\begin{align*} P_{Y>10}(Y>16) &= P(Y>6) \\ &= \left(\dfrac{5}{6}\right)^6 \\ &\approx 0.3349 \end{align*}$$

   Il a donc environ une chance sur trois d'avoir encore besoin de plus de ~6~ paquets. Le nombre de paquets encore à ouvrir suit la même loi que ~Y~ : **il en faut encore ~6~ en moyenne, comme avant les ~10~ échecs. Sa phrase est fausse** : le modèle manquant n'est pas plus probable qu'au début.

3. On reprend le raisonnement de la question 1) avec ~660~ vignettes. Quand il en manque ~k~, il faut en moyenne $\dfrac{660}{k}$ achats pour en trouver une nouvelle. Le nombre moyen d'achats pour les ~m~ dernières vignettes est donc :

   $$660\left(1+\dfrac{1}{2}+\ldots+\dfrac{1}{m}\right)$$

   Pour ~m=660~, on obtient l'album entier.

   ```python
   def achats(m):
       s = 0
       for k in range(1, m + 1):
           s = s + 1 / k
       return 660 * s

   print(round(achats(660)))
   print(round(achats(50)))
   part = achats(50) / achats(660)
   print(round(part, 3))
   ```

   Le programme affiche `4666`, `2969`, puis `0.636`. **Il faut en moyenne environ ~4666~ achats, dont ~2969~ pour les ~50~ dernières vignettes, soit environ ~63.6~ % du total.** Mieux vaut donc ne pas finir seul : échanger ses doubles avec des amis, ou commander les dernières vignettes à l'unité si c'est possible.

4. On garde la liste des modèles obtenus, et on ouvre des paquets tant qu'elle n'est pas complète.

   ```python
   from random import randint

   def collection():
       obtenus = []
       paquets = 0
       while len(obtenus) < 6:
           paquets = paquets + 1
           v = randint(1, 6)
           if v not in obtenus:
               obtenus.append(v)
       return paquets

   total = 0
   for k in range(10000):
       total = total + collection()
   print(total / 10000)
   ```

   Le résultat change à chaque exécution, mais il est presque toujours compris entre ~14.4~ et ~15~. **La simulation est en accord avec l'espérance calculée, ~14.7~.**
