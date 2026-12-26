La méthode gagne presque toujours, mais très peu ; et quand elle perd, elle perd tout. L'espérance permet de comparer les deux.

1.
   a. La mise double à chaque tour : les mises forment une suite géométrique de raison ~2~ et de premier terme ~10~ (tour ~1~). Au tour ~k~, la mise est donc **$10\times2^{k-1}$ euros**.
   b. On additionne les ~n~ premiers termes de cette suite géométrique :

      $$10\times\dfrac{1-2^n}{1-2}=10(2^n-1)$$

   c. Avant le tour ~k~, le joueur a perdu ~k-1~ tours, soit $10(2^{k-1}-1)$ euros. Au tour ~k~, il gagne $10\times2^{k-1}$ euros. Son gain net est :

      $$\begin{align*} &10\times2^{k-1}-10(2^{k-1}-1) \\ &= 10\times2^{k-1}-10\times2^{k-1}+10 \\ &= 10 \end{align*}$$

      Il gagne **toujours ~10~ euros**, que le rouge sorte tôt ou tard.

2.
   a. On cherche ~n~ tel que $10(2^n-1)=1270$, c'est-à-dire ~2^n=128~. Comme ~2^7=128~, il peut perdre **~7~ tours de suite**.
   b. Il perd tout si le rouge ne sort à aucun des ~7~ tours. Les tours sont indépendants, donc cette probabilité est ~q^7~. Dans tous les autres cas, il gagne ~10~ euros.

      | $g$ | $-1270$ | $10$ |
      | --- | --- | --- |
      | $P(G=g)$ | $q^7$ | $1-q^7$ |

      À la calculatrice, **$q^7\approx0.0094$** et **$1-q^7\approx0.9906$**.

   c. On calcule l'espérance avec la valeur exacte de ~q~ :

      $$\begin{align*} E(G) &= -1270q^7+10(1-q^7) \\ &= 10-1280q^7 \\ &\approx -2.05 \end{align*}$$

      Le joueur gagne ~10~ euros plus de ~99~ soirées sur ~100~, et pourtant il **perd en moyenne environ ~2.05~ euros par soirée** : les rares pertes de ~1270~ euros pèsent plus lourd que tous les petits gains.

3.
   a. Le gain net est $-10(2^n-1)$ avec la probabilité ~q^n~, et ~10~ avec la probabilité ~1-q^n~.

      $$\begin{align*} E(G) &= -10(2^n-1)q^n+10(1-q^n) \\ &= -10\times2^nq^n+10q^n+10-10q^n \\ &= 10-10\times2^nq^n \\ &= 10\left(1-(2q)^n\right) \end{align*}$$

   b. $2q=\dfrac{38}{37}>1$. Donc $(2q)^n>1$ pour tout ~n>=1~, et **$E(G)$ est toujours négative**. La suite géométrique de terme $(2q)^n$ est croissante, car sa raison est supérieure à ~1~ et son premier terme est positif. Donc $E(G)$ **diminue quand ~n~ augmente** : avoir plus d'argent aggrave la perte moyenne.
   c. Avec une pièce équilibrée, $q=\dfrac{1}{2}$ et ~2q=1~, donc **$E(G)=0$** : le jeu est équitable. La méthode ne transforme ni un jeu équitable en jeu favorable, ni un jeu défavorable en jeu équitable.

4. Si le rouge sort, le joueur gagne sa mise, dont on retire les pertes précédentes. Sinon, la mise double. Après ~7~ tours perdus, le gain net est l'opposé des pertes.

   ```python
   from random import random

   def soiree():
       mise = 10
       pertes = 0
       for k in range(7):
           if random() < 18/37:
               return mise - pertes
           pertes = pertes + mise
           mise = 2 * mise
       return -pertes
   ```

   La fonction renvoie presque toujours ~10~, et parfois ~-1270~.

5.
   a. À chaque soirée, il ne perd pas tout avec la probabilité ~1-q^7~. Les ~100~ soirées sont indépendantes, donc la probabilité cherchée est :

      $$(1-q^7)^{100}\approx0.388$$

      Il a donc **plus de ~6~ chances sur ~10~ de tout perdre au moins une fois**.
   b. S'il ne perd jamais tout, il gagne ~1000~ euros en ~100~ soirées. Mais une seule mauvaise soirée lui coûte ~1270~ euros. La méthode **échange de petits gains fréquents contre une grosse perte rare**, sans changer le signe de l'espérance : elle n'a rien d'infaillible.
