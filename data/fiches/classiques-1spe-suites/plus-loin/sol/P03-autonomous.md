Les termes ajoutés sont de plus en plus petits, mais on peut les regrouper en paquets de plus en plus longs qui valent chacun au moins ~1/2~.

1. On retire de ~H_{2n}~ ses ~n~ premiers termes :

   $$H_{2n}-H_n=\dfrac{1}{n+1}+\dfrac{1}{n+2}+\ldots+\dfrac{1}{2n}$$

   Il reste ~n~ termes, et le plus petit est le dernier, $\dfrac{1}{2n}$. La somme est donc supérieure ou égale à ~n~ fois ce terme :

   $$H_{2n}-H_n\geqslant n\times\dfrac{1}{2n}=\dfrac{1}{2}$$

2. On démontre que, pour tout entier naturel ~k~, $H_{2^k}\geqslant1+\dfrac{k}{2}$.

   Pour ~k=0~ : ~H_1=1~ et ~1+0/2=1~, l'inégalité est vraie. Si elle est vraie à un rang ~k~, on applique la question 1) à ~n=2^k~ :

   $$\begin{align*} H_{2^{k+1}} &\geqslant H_{2^k}+\dfrac{1}{2} \\ H_{2^{k+1}} &\geqslant 1+\dfrac{k}{2}+\dfrac{1}{2} \\ H_{2^{k+1}} &\geqslant 1+\dfrac{k+1}{2} \end{align*}$$

   Elle passe donc au rang suivant. De proche en proche (c'est un raisonnement par récurrence), elle est vraie pour tout entier naturel ~k~.

   Soit ~A~ un nombre quelconque. On choisit un entier naturel ~k~ assez grand pour que ~1+k/2>A~ : alors $H_{2^k}>A$. De plus, $H_{n+1}-H_n=\dfrac{1}{n+1}>0$, donc la suite ~(H_n)~ est croissante, et ~H_n>A~ pour tous les entiers $n\geqslant2^k$. Ainsi **~H_n~ finit par dépasser n'importe quel nombre**.

   Pour ~H_n>=10~, il suffit que ~1+k/2>=10~, c'est-à-dire ~k>=18~ : l'entier ~n=2^{18}=262144~ convient.

3. On ajoute les inverses un à un tant que la somme ne dépasse pas ~A~ :

   ```python
   def seuil(A):
       n = 1
       h = 1
       while h <= A:
           n = n + 1
           h = h + 1 / n
       return n
   ```

   `seuil(5)` renvoie ~83~ et `seuil(10)` renvoie ~12367~.

4. La distance dépasse ~1~ lorsque ~H_n>2~. Or :

   $$\begin{align*} H_3 &= 1+\dfrac{1}{2}+\dfrac{1}{3}=\dfrac{11}{6} \\ H_4 &= \dfrac{11}{6}+\dfrac{1}{4}=\dfrac{25}{12} \end{align*}$$

   Donc ~H_3<2~ et ~H_4>2~. Comme la suite est croissante, il faut au minimum **~4~ livres**.

   La distance dépasse ~5~ lorsque ~H_n>10~ : d'après la question 3), il faut au minimum **~12367~ livres**.
