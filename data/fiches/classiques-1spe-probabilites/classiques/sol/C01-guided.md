« Au moins un » se calcule presque toujours par l'événement contraire : « aucun ». C'est ce passage qui montre que les deux paris ne se valent pas.

1.
   a. $\dfrac{24}{36}=\dfrac{4}{6}=\dfrac{2}{3}$ : selon lui, **les deux paris se valent**.
   b. Pour ~6~ lancers, il trouverait $\dfrac{6}{6}=1$ : on serait certain d'obtenir un ~6~. C'est faux, car on peut très bien lancer ~6~ fois un dé sans obtenir de ~6~. **On ne peut pas additionner les probabilités d'un lancer à l'autre** : le raisonnement compte plusieurs fois les cas où le ~6~ sort plusieurs fois.

2.
   a. L'événement contraire est « n'obtenir aucun ~6~ en ~4~ lancers ». À chaque lancer, la probabilité de ne pas obtenir ~6~ est $\dfrac{5}{6}$. Les lancers sont indépendants, donc on multiplie :

      $$\left(\dfrac{5}{6}\right)^4=\dfrac{625}{1296}$$

   b. On en déduit :

      $$p_1=1-\dfrac{625}{1296}=\dfrac{671}{1296}$$

      Donc **$p_1\approx0.518$**, et non $\dfrac{2}{3}$.

   c. La probabilité de ce chemin est :

      $$\dfrac{1}{6}\times\left(\dfrac{5}{6}\right)^3=\dfrac{125}{1296}$$

      Le ~6~ peut sortir au premier, au deuxième, au troisième ou au quatrième lancer : il y a ~4~ chemins, et chacun a cette même probabilité. La probabilité d'obtenir exactement un ~6~ est donc :

      $$4\times\dfrac{125}{1296}=\dfrac{125}{324}\approx0.386$$

3.
   a. Les ~36~ issues du lancer de deux dés sont équiprobables, et une seule est le double ~6~. La probabilité de ne pas l'obtenir est $1-\dfrac{1}{36}=\dfrac{35}{36}$.
   b. L'événement contraire du pari 2 est « aucun double ~6~ en ~24~ lancers indépendants ». Donc :

      $$p_2=1-\left(\dfrac{35}{36}\right)^{24}\approx0.491$$

   c. $p_1>0.5$ et $p_2<0.5$. **On a plus d'une chance sur deux de gagner le pari 1, mais pas le pari 2.**

4.
   a. Si le joueur gagne le pari, son gain net est ~1~ ; sinon, il est ~-1~.

      | $g$ | $-1$ | $1$ |
      | --- | --- | --- |
      | $P(G=g)$ | $1-p$ | $p$ |

      $$\begin{align*} E(G) &= -1\times(1-p)+1\times p \\ &= -1+p+p \\ &= 2p-1 \end{align*}$$

   b. Pour le pari 1 :

      $$2\times\dfrac{671}{1296}-1=\dfrac{23}{648}\approx0.035$$

      Pour le pari 2, $2p_2-1\approx-0.017$. L'espérance est positive pour le pari 1 : il est **favorable au joueur**. Elle est négative pour le pari 2 : il lui est **défavorable**.

   c. Le gain total est la somme des ~100~ gains. Par linéarité de l'espérance, son espérance est :

      $$100\times\dfrac{23}{648}\approx3.5$$

      Sur ~100~ paris, le joueur gagne en moyenne **environ ~3.5~ écus** : l'avantage est réel, mais petit.

5. La probabilité d'obtenir au moins un double ~6~ en ~n~ lancers est $1-\left(\dfrac{35}{36}\right)^n$. On continue tant qu'elle ne dépasse pas ~0.5~.

   ```python
   def minimum():
       n = 1
       while 1 - (35/36)**n <= 0.5:
           n = n + 1
       return n
   ```

   La fonction renvoie ~25~, et $1-\left(\dfrac{35}{36}\right)^{25}\approx0.506$. **Il faut au moins ~25~ lancers** : avec ~24~, il en manquait un seul.
