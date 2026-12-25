Les gros gains sont si rares qu'on ne les voit presque jamais, mais ils sont si gros qu'ils font monter l'espérance.

1. **Pour ~n=3~**, on s'arrête au premier pile, ou après trois lancers.

   ```probtree
   Pile:1/2
   Face:1/2
     Pile:1/2
     Face:1/2
       Pile:1/2
       Face:1/2
   ```

   | $x$ | $0$ | $2$ | $4$ | $8$ |
   | --- | --- | --- | --- | --- |
   | $P(X=x)$ | $\dfrac{1}{8}$ | $\dfrac{1}{2}$ | $\dfrac{1}{4}$ | $\dfrac{1}{8}$ |

   $$\begin{align*} E(X) &= 2\times\dfrac{1}{2}+4\times\dfrac{1}{4}+8\times\dfrac{1}{8} \\ &= 3 \end{align*}$$

   Le prix équitable est de **~3~ euros**.

   **Pour ~n~ quelconque**, on reçoit ~2^k~ euros si les ~k-1~ premiers lancers donnent face et si le lancer ~k~ donne pile. Ces ~k~ lancers sont indépendants, donc $P(X=2^k)=\dfrac{1}{2^k}$. Chaque valeur ~2^k~ apporte $2^k\times\dfrac{1}{2^k}=1$ à l'espérance, et la valeur ~0~ n'apporte rien. Il y a ~n~ valeurs ~2^k~, donc **$E(X)=n$**.

2. On paie ~20~ euros. Comme ~2^4=16~ et ~2^5=32~, on reçoit davantage quand le premier pile sort au cinquième lancer ou après : les ~4~ premiers lancers donnent face, mais pas les ~20~ lancers.

   $$P(X>20)=\dfrac{1}{2^4}-\dfrac{1}{2^{20}}\approx0.0625$$

   C'est surprenant : le prix est équitable, et pourtant **on perd de l'argent près de ~94~ fois sur ~100~** (~X~ ne vaut jamais ~20~). Les pertes fréquentes sont compensées par quelques gains énormes, jusqu'à $2^{20}=1048576$ euros.

3. Si $X=2^k$, alors $X^2=2^k\times2^k$ : cette valeur apporte $2^k\times2^k\times\dfrac{1}{2^k}=2^k$ à $E(X^2)$. On reconnaît la somme des termes d'une suite géométrique de raison ~2~ :

   $$\begin{align*} E(X^2) &= 2+2^2+\ldots+2^n \\ &= 2\times\dfrac{1-2^n}{1-2} \\ &= 2^{n+1}-2 \end{align*}$$

   Donc $V(X)=E(X^2)-E(X)^2=2^{n+1}-2-n^2$.

   Pour ~n=20~ :

   $$\begin{align*} V(X) &= 2097152-2-400 \\ &= 2096750 \end{align*}$$

   L'écart type est $\sqrt{2096750}\approx1448$ euros : **plus de ~70~ fois l'espérance**. La somme reçue est extrêmement dispersée.

4. Le prix équitable est ~n~ : il **dépasse tout nombre** quand ~n~ augmente, alors que presque personne ne paierait ~1000~ euros pour ce jeu.

   On pose $r=\dfrac{1}{\sqrt{2}}$. Si ~X=2^k~, alors $\sqrt{X}=(\sqrt{2})^k$. Cette valeur apporte à l'espérance :

   $$(\sqrt{2})^k\times\dfrac{1}{2^k}=\left(\dfrac{\sqrt{2}}{2}\right)^k=r^k$$

   La valeur ~0~ n'apporte rien. Donc :

   $$\begin{align*} E(\sqrt{X}) &= r+r^2+\ldots+r^n \\ &= r\times\dfrac{1-r^n}{1-r} \end{align*}$$

   Comme ~0<r<1~, on a ~1-r^n<1~ et ~1-r>0~, donc :

   $$E(\sqrt{X})<\dfrac{r}{1-r}$$

   On multiplie le numérateur et le dénominateur par $\sqrt{2}$, puis par $\sqrt{2}+1$ :

   $$\begin{align*} \dfrac{r}{1-r} &= \dfrac{1}{\sqrt{2}-1} \\ &= \dfrac{\sqrt{2}+1}{(\sqrt{2}-1)(\sqrt{2}+1)} \\ &= 1+\sqrt{2} \end{align*}$$

   Ainsi $\sqrt{c}<1+\sqrt{2}$ et, comme les deux membres sont positifs, $c<(1+\sqrt{2})^2$. Or $(1+\sqrt{2})^2=3+2\sqrt{2}\approx5.83$. **La somme ~c~ ne dépasse jamais ~6~ euros**, quel que soit ~n~ : l'espérance de la somme reçue grandit sans fin, mais pas celle de la satisfaction.
