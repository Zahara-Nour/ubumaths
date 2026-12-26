Ce jeu doit son nom à la ville où le mathématicien Daniel Bernoulli en publia l'étude. On lance une pièce équilibrée jusqu'au premier pile, mais ~n~ fois au plus. Les lancers sont indépendants. Si le premier pile sort au lancer ~k~, on reçoit ~2^k~ euros. Si aucun pile ne sort en ~n~ lancers, on ne reçoit rien. On note ~X~ la somme reçue, en euros. Le **prix équitable** du jeu est $E(X)$ : à ce prix, le gain net est nul en moyenne.

Source : D. Bernoulli, « Specimen theoriae novae de mensura sortis », Commentarii de l'Académie de Saint-Pétersbourg, 1738.

1. Un exemple : ~n=3~.
   a. Représenter le jeu par un arbre pondéré.
   b. Donner la loi de ~X~, puis le prix équitable.
2. Le cas général : ~n~ est un entier supérieur ou égal à ~1~.
   a. Montrer que $P(X=2^k)=\dfrac{1}{2^k}$ pour tout entier ~k~ de ~1~ à ~n~. Que vaut $P(X=0)$ ?
   b. En déduire que $E(X)=n$.
3. On joue avec ~n=20~, au prix équitable.
   a. Combien paie-t-on ? Combien peut-on recevoir, au mieux ?
   b. Montrer que $P(X>20)=\dfrac{1}{2^4}-\dfrac{1}{2^{20}}$. Combien de fois sur ~100~, environ, perd-on de l'argent ?
   c. Montrer que, pour tout ~n~, $V(X)=2^{n+1}-2-n^2$. En déduire l'écart type pour ~n=20~, à l'unité près. Commenter.
4. La fonction `jeu(n)` simule une partie et renvoie la somme reçue. L'instruction `random()` renvoie un nombre au hasard entre ~0~ et ~1~. Compléter les pointillés.

   ```python
   from random import random

   def jeu(n):
       for k in range(1, n + 1):
           if random() < 0.5:
               return .........
       return .........
   ```

5. Le paradoxe.
   a. Que devient le prix équitable quand ~n~ augmente ? Quel prix accepterait-on vraiment de payer ?
   b. Gabriel Cramer propose de mesurer la **satisfaction** que donne une somme ~x~ par $\sqrt{x}$ : dix fois plus d'argent ne rend pas dix fois plus heureux. On pose $r=\dfrac{1}{\sqrt{2}}$. Montrer que $E(\sqrt{X})=r+r^2+\ldots+r^n$, puis que $E(\sqrt{X})<\dfrac{r}{1-r}$.

      Source : lettre de Gabriel Cramer à Nicolas Bernoulli, 1728, citée par Daniel Bernoulli.

   c. Vérifier que $\dfrac{r}{1-r}=1+\sqrt{2}$. Une somme sûre ~c~ donne la même satisfaction que le jeu si $\sqrt{c}=E(\sqrt{X})$. Montrer que ~c~ ne dépasse jamais ~6~ euros, quel que soit ~n~.
