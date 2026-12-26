Les gros gains sont si rares qu'on ne les voit presque jamais, mais ils sont si gros qu'ils font monter l'espérance.

1.
   a. On s'arrête au premier pile, ou après trois lancers.

      ```probtree
      Pile:1/2
      Face:1/2
        Pile:1/2
        Face:1/2
          Pile:1/2
          Face:1/2
      ```

   b. On multiplie les probabilités le long de chaque chemin.

      | $x$ | $0$ | $2$ | $4$ | $8$ |
      | --- | --- | --- | --- | --- |
      | $P(X=x)$ | $\dfrac{1}{8}$ | $\dfrac{1}{2}$ | $\dfrac{1}{4}$ | $\dfrac{1}{8}$ |

      $$\begin{align*} E(X) &= 0\times\dfrac{1}{8}+2\times\dfrac{1}{2}+4\times\dfrac{1}{4}+8\times\dfrac{1}{8} \\ &= 0+1+1+1 \\ &= 3 \end{align*}$$

      Le prix équitable est de **~3~ euros**.

2.
   a. On reçoit ~2^k~ euros si les ~k-1~ premiers lancers donnent face et si le lancer ~k~ donne pile. Ce chemin compte ~k~ lancers indépendants, chacun de probabilité $\dfrac{1}{2}$ :

      $$P(X=2^k)=\left(\dfrac{1}{2}\right)^k=\dfrac{1}{2^k}$$

      On ne reçoit rien si les ~n~ lancers donnent face : **$P(X=0)=\dfrac{1}{2^n}$**.

   b. Chaque valeur ~2^k~ apporte $2^k\times\dfrac{1}{2^k}=1$ à l'espérance, et la valeur ~0~ n'apporte rien. Il y a ~n~ valeurs ~2^k~, donc **$E(X)=n$**.

3.
   a. On paie **~20~ euros**. Au mieux, le premier pile sort au vingtième lancer : on reçoit $2^{20}=1048576$ euros.
   b. ~2^4=16~ et ~2^5=32~, donc on reçoit plus de ~20~ euros quand le premier pile sort au cinquième lancer ou après. Cela veut dire que les ~4~ premiers lancers donnent face (probabilité $\dfrac{1}{2^4}$), mais pas les ~20~ lancers (probabilité $\dfrac{1}{2^{20}}$). Donc :

      $$P(X>20)=\dfrac{1}{2^4}-\dfrac{1}{2^{20}}\approx0.0625$$

      ~X~ ne vaut jamais ~20~, donc on perd de l'argent avec une probabilité d'environ ~0.9375~ : **près de ~94~ fois sur ~100~**.

   c. On utilise $V(X)=E(X^2)-E(X)^2$. Si $X=2^k$, alors $X^2=2^k\times2^k$. Chaque valeur apporte donc $2^k\times2^k\times\dfrac{1}{2^k}=2^k$ à $E(X^2)$. On reconnaît la somme des termes d'une suite géométrique de raison ~2~ :

      $$\begin{align*} E(X^2) &= 2+2^2+\ldots+2^n \\ &= 2\times\dfrac{1-2^n}{1-2} \\ &= 2^{n+1}-2 \end{align*}$$

      Comme $E(X)=n$, on obtient **$V(X)=2^{n+1}-2-n^2$**.

      Pour ~n=20~ :

      $$\begin{align*} V(X) &= 2097152-2-400 \\ &= 2096750 \end{align*}$$

      L'écart type est $\sqrt{2096750}\approx1448$ euros. Il est **plus de ~70~ fois plus grand que l'espérance** : la somme reçue est extrêmement dispersée, et le prix de ~20~ euros ne ressemble pas à ce que l'on reçoit d'habitude.

4. Si le lancer ~k~ donne pile, on reçoit ~2^k~ euros et la partie s'arrête. Si la boucle se termine, aucun pile n'est sorti.

   ```python
   from random import random

   def jeu(n):
       for k in range(1, n + 1):
           if random() < 0.5:
               return 2**k
       return 0
   ```

5.
   a. Le prix équitable est ~n~ : il **dépasse tout nombre** quand ~n~ augmente. Avec ~n=1000~, il faudrait payer ~1000~ euros pour un jeu qui, une fois sur deux, rapporte ~2~ euros. Presque personne n'accepterait : c'est là le paradoxe.
   b. Si ~X=2^k~, alors $\sqrt{X}=(\sqrt{2})^k$. Comme $\dfrac{\sqrt{2}}{2}=\dfrac{1}{\sqrt{2}}=r$, cette valeur apporte à l'espérance :

      $$(\sqrt{2})^k\times\dfrac{1}{2^k}=\left(\dfrac{\sqrt{2}}{2}\right)^k=r^k$$

      La valeur ~0~ n'apporte rien, donc $E(\sqrt{X})=r+r^2+\ldots+r^n$. C'est la somme des termes d'une suite géométrique de raison ~r~ :

      $$E(\sqrt{X})=r\times\dfrac{1-r^n}{1-r}$$

      Or ~0<r<1~, donc ~1-r^n<1~ et ~1-r>0~. On en déduit **$E(\sqrt{X})<\dfrac{r}{1-r}$**.

   c. On multiplie le numérateur et le dénominateur par $\sqrt{2}$, puis par $\sqrt{2}+1$ :

      $$\begin{align*} \dfrac{r}{1-r} &= \dfrac{1}{\sqrt{2}-1} \\ &= \dfrac{\sqrt{2}+1}{(\sqrt{2}-1)(\sqrt{2}+1)} \\ &= 1+\sqrt{2} \end{align*}$$

      Donc $\sqrt{c}<1+\sqrt{2}$. Les deux membres sont positifs, donc :

      $$c<(1+\sqrt{2})^2=3+2\sqrt{2}$$

      Or $3+2\sqrt{2}\approx5.83$. Quel que soit ~n~, le jeu ne vaut **pas plus de ~5.83~ euros** pour ce joueur, donc ~c~ ne dépasse jamais ~6~ euros. L'espérance de la somme reçue grandit sans fin, mais pas celle de la satisfaction.
