Les termes ajoutés sont de plus en plus petits, mais on peut les regrouper en paquets de plus en plus longs qui valent chacun au moins ~1/2~ : la somme dépasse alors tout nombre.

1.
   a. $$\begin{align*} H_1 &= 1 \\ H_2 &= 1+\dfrac{1}{2}=\dfrac{3}{2} \\ H_3 &= \dfrac{3}{2}+\dfrac{1}{3}=\dfrac{11}{6} \\ H_4 &= \dfrac{11}{6}+\dfrac{1}{4}=\dfrac{25}{12} \end{align*}$$

   b. On passe de ~H_n~ à ~H_{n+1}~ en ajoutant un seul terme :

      $$H_{n+1}-H_n=\dfrac{1}{n+1}$$

      Ce nombre est strictement positif : la suite ~(H_n)~ est **strictement croissante**.

2.
   a. On retire de ~H_{2n}~ ses ~n~ premiers termes :

      $$H_{2n}-H_n=\dfrac{1}{n+1}+\dfrac{1}{n+2}+\ldots+\dfrac{1}{2n}$$

      Il reste ~2n-n=n~ termes. Le plus petit est le dernier, $\dfrac{1}{2n}$, car c'est celui qui a le plus grand dénominateur. La somme est donc supérieure ou égale à ~n~ fois ce terme :

      $$H_{2n}-H_n\geqslant n\times\dfrac{1}{2n}=\dfrac{1}{2}$$

   b. Pour ~k=0~ : ~H_1=1~ et ~1+0/2=1~, l'inégalité est vraie.

      Si $H_{2^k}\geqslant1+\dfrac{k}{2}$ à un certain rang ~k~, on applique la question 2) a) à ~n=2^k~. Comme $2\times2^k=2^{k+1}$ :

      $$\begin{align*} H_{2^{k+1}} &\geqslant H_{2^k}+\dfrac{1}{2} \\ H_{2^{k+1}} &\geqslant 1+\dfrac{k}{2}+\dfrac{1}{2} \\ H_{2^{k+1}} &\geqslant 1+\dfrac{k+1}{2} \end{align*}$$

      L'inégalité passe donc au rang suivant. De proche en proche (c'est un raisonnement par récurrence), elle est vraie pour tout entier naturel ~k~.

   c. On cherche ~k~ tel que ~1+k/2>=10~, c'est-à-dire ~k>=18~. Avec ~k=18~, on obtient ~n=2^{18}=262144~ : on est sûr que **$H_{262144}\geqslant10$**.

      Soit ~A~ un nombre quelconque. On choisit un entier naturel ~k~ assez grand pour que ~1+k/2>A~. Alors $H_{2^k}>A$. Comme la suite ~(H_n)~ est croissante, ~H_n>A~ pour tous les entiers $n\geqslant2^k$. Ainsi **~H_n~ finit par dépasser n'importe quel nombre**, bien que les termes ajoutés se rapprochent de ~0~.

3. On continue tant que ~H_n<=A~, et on ajoute à chaque tour l'inverse du nouvel entier ~n~ :

   ```python
   def seuil(A):
       n = 1
       h = 1
       while h <= A:
           n = n + 1
           h = h + 1 / n
       return n
   ```

   `seuil(5)` renvoie ~83~ et `seuil(10)` renvoie ~12367~. L'entier ~262144~ de la question 2) c) convient, mais il est bien plus grand que nécessaire.

4. Le débord dépasse ~1~ lorsque ~H_n/2>1~, c'est-à-dire ~H_n>2~. Or $H_3=\dfrac{11}{6}<2$ et $H_4=\dfrac{25}{12}>2$, et la suite ~(H_n)~ est croissante : il faut au minimum **~4~ livres**. Le débord maximal vaut alors $\dfrac{25}{24}$ : le livre du dessus est entièrement au-delà du bord de la table.

   Le débord dépasse ~5~ lorsque ~H_n>10~. D'après la question 3), il faut au minimum **~12367~ livres**. En théorie, le débord peut être aussi grand qu'on veut ; en pratique, la pile devient vite gigantesque.
