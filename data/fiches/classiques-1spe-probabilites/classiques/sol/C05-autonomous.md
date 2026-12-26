La méthode gagne presque toujours, mais très peu ; et quand elle perd, elle perd tout. L'espérance permet de comparer les deux.

1. Les mises forment une suite géométrique de raison ~2~ et de premier terme ~10~ : la mise au tour ~k~ est $10\times2^{k-1}$ euros. Après ~n~ tours perdus, le joueur a perdu en tout :

   $$10\times\dfrac{1-2^n}{1-2}=10(2^n-1)$$

   Si le rouge sort pour la première fois au tour ~k~, il a perdu ~k-1~ tours, puis il gagne $10\times2^{k-1}$ euros. Son gain net est :

   $$10\times2^{k-1}-10(2^{k-1}-1)=10$$

   Il gagne donc **toujours ~10~ euros**, quel que soit ~k~.

2. On résout $10(2^n-1)=1270$, c'est-à-dire ~2^n=128=2^7~ : il peut perdre **~7~ tours de suite**.

   À chaque tour, le rouge ne sort pas avec la probabilité $q=\dfrac{19}{37}$. Les tours sont indépendants, donc le joueur perd tout avec la probabilité ~q^7~.

   | $g$ | $-1270$ | $10$ |
   | --- | --- | --- |
   | $P(G=g)$ | $q^7\approx0.0094$ | $1-q^7\approx0.9906$ |

   $$\begin{align*} E(G) &= -1270q^7+10(1-q^7) \\ &= 10-1280q^7 \\ &\approx -2.05 \end{align*}$$

   Il **perd en moyenne environ ~2.05~ euros par soirée**.

3. Le gain net est $-10(2^n-1)$ avec la probabilité ~q^n~, et ~10~ avec la probabilité ~1-q^n~.

   $$\begin{align*} E(G) &= -10(2^n-1)q^n+10(1-q^n) \\ &= 10-10\times2^nq^n \\ &= 10\left(1-(2q)^n\right) \\ &= 10\left(1-\left(\dfrac{38}{37}\right)^n\right) \end{align*}$$

   Comme $\dfrac{38}{37}>1$, la suite de terme $\left(\dfrac{38}{37}\right)^n$ est croissante et dépasse ~1~ pour ~n>=1~. L'espérance est donc toujours négative, et elle diminue quand ~n~ augmente : **venir avec plus d'argent aggrave la perte moyenne**.

   Avec une pièce équilibrée, $q=\dfrac{1}{2}$, donc ~2q=1~ et **$E(G)=0$** : le jeu serait équitable, mais toujours pas favorable.

4. On garde en mémoire la mise et le total des pertes.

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

   À chaque soirée, il ne perd pas tout avec la probabilité ~1-q^7~. Les soirées sont indépendantes, donc la probabilité qu'il ne perde jamais tout en ~100~ soirées est :

   $$(1-q^7)^{100}\approx0.388$$

   Il a plus de ~6~ chances sur ~10~ de tout perdre au moins une fois. La méthode **échange de petits gains fréquents contre une grosse perte rare**, sans changer le signe de l'espérance : elle n'a rien d'infaillible.
