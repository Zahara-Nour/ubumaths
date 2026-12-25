« Au moins un » se calcule par l'événement contraire : « aucun ».

1. Le joueur a une chance sur ~6~ d'obtenir un ~6~ à chaque lancer d'un dé, et une chance sur ~36~ d'obtenir un double ~6~ à chaque lancer de deux dés. Il **additionne** ces probabilités : ~4~ fois $\dfrac{1}{6}$, puis ~24~ fois $\dfrac{1}{36}$.

   Pour ~6~ lancers d'un dé, il trouverait $\dfrac{6}{6}=1$ : on serait certain d'obtenir un ~6~. Or on peut lancer ~6~ fois un dé sans obtenir de ~6~. **Le raisonnement est faux.**

2. **Pari 1.** L'événement contraire est « aucun ~6~ en ~4~ lancers ». Les lancers sont indépendants, donc la probabilité de gagner est :

   $$1-\left(\dfrac{5}{6}\right)^4=\dfrac{671}{1296}\approx0.518$$

   **Pari 2.** À chaque lancer de deux dés, la probabilité de ne pas obtenir un double ~6~ est $\dfrac{35}{36}$. La probabilité de gagner est :

   $$1-\left(\dfrac{35}{36}\right)^{24}\approx0.491$$

   **Il faut choisir le pari 1** : c'est le seul que l'on gagne avec plus d'une chance sur deux.

3. Soit ~p~ la probabilité de gagner le pari et ~G~ le gain net, en écus : ~G~ vaut ~1~ avec la probabilité ~p~, et ~-1~ avec la probabilité ~1-p~.

   $$\begin{align*} E(G) &= 1\times p-1\times(1-p) \\ &= 2p-1 \end{align*}$$

   Pour le pari 1 :

   $$2\times\dfrac{671}{1296}-1=\dfrac{23}{648}\approx0.035$$

   Pour le pari 2, l'espérance est d'environ ~-0.017~ écu. Le pari 1 est favorable au joueur, le pari 2 lui est défavorable.

   Par linéarité, l'espérance du gain total pour ~100~ paris 1 est $100\times\dfrac{23}{648}\approx3.5$ : le joueur gagne en moyenne **environ ~3.5~ écus**.

4. La probabilité d'obtenir au moins un double ~6~ en ~n~ lancers est $1-\left(\dfrac{35}{36}\right)^n$. On augmente ~n~ tant qu'elle ne dépasse pas ~0.5~.

   ```python
   def minimum():
       n = 1
       while 1 - (35/36)**n <= 0.5:
           n = n + 1
       return n
   ```

   La fonction renvoie ~25~, et la probabilité est alors d'environ ~0.506~. **Il faut au moins ~25~ lancers** : avec ~24~, il en manquait un seul.
