On ne suit pas toutes les parties une par une : on regarde seulement ce que change la première. On obtient une équation entre trois termes voisins d'une suite, que l'on résout avec les suites arithmétiques et géométriques.

1.
   a. Avec ~0~ €, le joueur est déjà ruiné et ne joue plus : $u_0=0$. Avec ~N~ euros, il a déjà atteint son but : $u_N=1$.

   b. S'il gagne la première partie, il possède ~k+1~ euros. Les parties suivantes sont indépendantes de la première : tout se passe comme s'il commençait avec ~k+1~ euros, donc $P_G(B)=u_{k+1}$. S'il la perd, il possède ~k-1~ euros, et de même $P_{\overline{G}}(B)=u_{k-1}$.

      ```probtree
      G:p
        B:u_{k+1}
        \overline{B}:1-u_{k+1}
      \overline{G}:q
        B:u_{k-1}
        \overline{B}:1-u_{k-1}
      ```

   c. Les événements ~G~ et $\overline{G}$ forment une partition de l'univers. D'après la formule des probabilités totales :

      $$\begin{align*} P(B) &= P(G)\times P_G(B)+P(\overline{G})\times P_{\overline{G}}(B) \\ u_k &= p\,u_{k+1}+q\,u_{k-1} \end{align*}$$

2. On a $u_0=0$ et $u_4=1$. Les trois équations sont :

   $$\begin{align*} u_1 &= \dfrac{1}{2}u_2+\dfrac{1}{2}\times0=\dfrac{1}{2}u_2 \\ u_2 &= \dfrac{1}{2}u_3+\dfrac{1}{2}u_1 \\ u_3 &= \dfrac{1}{2}\times1+\dfrac{1}{2}u_2 \end{align*}$$

   On remplace $u_1$ et $u_3$ dans la deuxième équation :

   $$\begin{align*} u_2 &= \dfrac{1}{4}+\dfrac{1}{4}u_2+\dfrac{1}{4}u_2 \\ \dfrac{1}{2}u_2 &= \dfrac{1}{4} \\ u_2 &= \dfrac{1}{2} \end{align*}$$

   Donc **$u_1=\dfrac{1}{4}$, $u_2=\dfrac{1}{2}$ et $u_3=\dfrac{3}{4}$**.

3.
   a. Avec $p=q=\dfrac{1}{2}$, on multiplie l'équation de la ruine par ~2~ :

      $$\begin{align*} 2u_k &= u_{k+1}+u_{k-1} \\ u_k-u_{k-1} &= u_{k+1}-u_k \end{align*}$$

      La différence entre deux termes consécutifs est toujours la même : $u_0$, $u_1$, …, $u_N$ sont les termes consécutifs d'une **suite arithmétique**.

   b. On note ~a~ la raison de cette suite. Comme $u_0=0$, on a $u_k=ka$. Or $u_N=1$, donc ~Na=1~ et $a=\dfrac{1}{N}$. Ainsi :

      $$u_k=\dfrac{k}{N}$$

      Pour ~N=4~, on retrouve $\dfrac{1}{4}$, $\dfrac{1}{2}$ et $\dfrac{3}{4}$.

4.
   a. Si ~r~ était égal à ~1~, on aurait ~q=p~, donc ~1-p=p~ et $p=\dfrac{1}{2}$, ce qui est exclu. Donc $r\neq1$.

      Comme ~p+q=1~, on a $u_k=p\,u_k+q\,u_k$. L'équation de la ruine devient :

      $$\begin{align*} p\,u_k+q\,u_k &= p\,u_{k+1}+q\,u_{k-1} \\ q(u_k-u_{k-1}) &= p(u_{k+1}-u_k) \\ q\,d_{k-1} &= p\,d_k \end{align*}$$

      On divise par ~p~, qui n'est pas nul : $d_k=r\,d_{k-1}$. Les nombres $d_0$, $d_1$, …, $d_{N-1}$ sont les termes consécutifs d'une **suite géométrique** de raison ~r~, donc $d_k=d_0\,r^k$.

   b. Dans la somme, chaque terme $u_1$, …, $u_{k-1}$ est ajouté une fois et retranché une fois :

      $$\begin{align*} &d_0+d_1+\ldots+d_{k-1} \\ &=(u_1-u_0)+(u_2-u_1)+\ldots+(u_k-u_{k-1}) \\ &=u_k-u_0=u_k \end{align*}$$

      Cette somme est aussi celle de ~k~ termes consécutifs d'une suite géométrique de raison $r\neq1$ :

      $$\begin{align*} u_k &= d_0\left(1+r+\ldots+r^{k-1}\right) \\ &= d_0\times\dfrac{1-r^k}{1-r} \end{align*}$$

   c. Comme ~r>0~ et $r\neq1$, on a $r^N\neq1$. Pour ~k=N~, la formule précédente donne :

      $$1=d_0\times\dfrac{1-r^N}{1-r}\text{, donc }d_0=\dfrac{1-r}{1-r^N}$$

      On remplace $d_0$ dans l'expression de $u_k$, et le facteur ~1-r~ se simplifie :

      $$u_k=\dfrac{1-r}{1-r^N}\times\dfrac{1-r^k}{1-r}=\dfrac{1-r^k}{1-r^N}$$

      Pour ~k=0~, la formule donne bien $u_0=0$.

5.
   a. On a $q=1-\dfrac{18}{37}=\dfrac{19}{37}$, donc $r=\dfrac{19}{37}\times\dfrac{37}{18}=\dfrac{19}{18}$.

   b. On applique la formule avec ~N=2k~ et $r=\dfrac{19}{18}$. Par exemple, pour ~k=10~ :

      $$u_{10}=\dfrac{1-r^{10}}{1-r^{20}}\approx0.368$$

      Un jeu équitable donnerait $\dfrac{k}{2k}=\dfrac{1}{2}$ dans les trois cas.

      | Départ $k$ | But $N$ | Roulette | Jeu équitable |
      | --- | --- | --- | --- |
      | $10$ | $20$ | $\approx0.368$ | $0.5$ |
      | $50$ | $100$ | $\approx0.063$ | $0.5$ |
      | $100$ | $200$ | $\approx0.0045$ | $0.5$ |

      À la roulette, la probabilité de doubler sa fortune s'effondre quand la somme de départ augmente : il faut en effet jouer de plus en plus de parties.

   c. En misant tout d'un coup, le joueur ne joue qu'une partie : la probabilité de doubler est $\dfrac{18}{37}\approx0.486$. C'est plus que dans les trois cas précédents, mais toujours moins d'une chance sur deux.

      En partant de ~100~ € et en misant euro par euro, le joueur est ruiné avec une probabilité d'environ $1-0.0045=0.9955$. À chaque partie, le désavantage est petit ($\dfrac{18}{37}$ contre $\dfrac{19}{37}$), mais **un petit désavantage, répété un grand nombre de fois, devient une quasi-certitude de ruine**. La seule façon d'éviter ce risque est de ne pas jouer.

6. On continue tant que la fortune est strictement comprise entre ~0~ et ~N~ :

   ```python
   from random import random

   def jeu(k, N, p):
       fortune = k
       while fortune > 0 and fortune < N:
           if random() < p:
               fortune = fortune + 1
           else:
               fortune = fortune - 1
       return fortune

   def frequence(k, N, p, n):
       buts = 0
       for i in range(n):
           if jeu(k, N, p) == N:
               buts = buts + 1
       return buts / n
   ```

   Le résultat change à chaque exécution. Exemple : `frequence(10, 20, 18 / 37, 1000)` a renvoyé ~0.372~, une valeur proche de la probabilité calculée, environ ~0.368~.
