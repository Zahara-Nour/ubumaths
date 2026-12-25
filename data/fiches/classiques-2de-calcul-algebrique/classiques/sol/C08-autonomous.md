L'idée est de faire apparaitre une différence de deux carrés, qui se factorise, là où on ne voyait qu'une somme.

1.
   a. On trouve ~5~, ~20~, ~85~, ~260~ et ~629~. Seul ~5~ est premier : ~20~ et ~260~ sont pairs, ~85=5*17~ et ~629=17*37~.
   b. On développe : ~(n^2+2)^2=n^4+4n^2+4~. Il y a ~4n^2~ de trop, on le retranche :

      $$\begin{align*} n^4+4 &= (n^2+2)^2-4n^2 \\ &= (n^2+2)^2-(2n)^2 \\ &= (n^2-2n+2)(n^2+2n+2) \end{align*}$$

   c. On remarque que ~n^2-2n+2=(n-1)^2+1~ et ~n^2+2n+2=(n+1)^2+1~.

      Si $n\geqslant2$, alors $(n-1)^2+1\geqslant2$ et $(n+1)^2+1\geqslant2$. Le nombre ~n^4+4~ est le produit de deux entiers plus grands que ~1~ : il n'est pas premier.

      Si ~n=1~, on obtient ~5~, qui est premier. Le seul entier qui convient est donc ~n=1~.

2. On développe : ~(a^2+2b^2)^2=a^4+4a^2b^2+4b^4~. Il y a ~4a^2b^2~ de trop, c'est-à-dire ~(2ab)^2~ :

   $$\begin{align*} a^4+4b^4 &= (a^2+2b^2)^2-(2ab)^2 \\ &= (a^2-2ab+2b^2) \\ &\ \ \ \times(a^2+2ab+2b^2) \end{align*}$$

   Comme ~64=4*2^4~, on prend ~a=n~ et ~b=2~ :

   $$n^4+64=(n^2-4n+8)(n^2+4n+8)$$

3.
   a. On a $4^7=4\times4^6$, et $4^6=(2^2)^6=2^{12}=(2^3)^4=8^4$. Donc $4^7=4\times8^4$. On utilise la question 2) avec ~a=7~ et ~b=8~. Les facteurs sont ~49-112+128=65~ et ~49+112+128=289~. Donc $7^4+4^7=65\times289$ n'est pas premier.
   b. **Cas pair.** Si ~n~ est pair, $n^4$ et $4^n$ sont pairs. Leur somme est paire et plus grande que ~2~ : elle n'est pas un nombre premier.

      **Cas impair.** On écrit ~n=2p+1~, avec $p\geqslant1$ puisque $n\geqslant2$. Alors $4^n=4\times4^{2p}=4\times(2^p)^4$, car $4^{2p}=2^{4p}$. On utilise la question 2) avec ~a=n~ et $b=2^p$ : le nombre est le produit de deux entiers.

      Le plus petit facteur est ~a^2-2ab+2b^2=(a-b)^2+b^2~. Il est supérieur ou égal à ~b^2~. Comme $b\geqslant2$, il est plus grand que ~1~. L'autre facteur est encore plus grand. Le nombre $n^4+4^n$ n'est donc jamais premier.

4.
   a. On met les deux fractions au même dénominateur. D'après la question 1), le produit des dénominateurs est ~n^4+4~ :

      $$\begin{align*} &\dfrac{1}{(n-1)^2+1}-\dfrac{1}{(n+1)^2+1} \\ &= \dfrac{(n+1)^2+1-(n-1)^2-1}{n^4+4} \\ &= \dfrac{4n}{n^4+4} \end{align*}$$

      En effet, ~(n+1)^2-(n-1)^2=4n~.

   b. Les trois fractions sont les valeurs de $\dfrac{4n}{n^4+4}$ pour ~n=1~, ~n=2~ et ~n=3~. La somme est donc :

      $$\begin{align*} &\left(1-\dfrac{1}{5}\right)+\left(\dfrac{1}{2}-\dfrac{1}{10}\right) \\ &\ \ \ +\left(\dfrac{1}{5}-\dfrac{1}{17}\right) \\ &= 1+\dfrac{1}{2}-\dfrac{1}{10}-\dfrac{1}{17} \\ &= \dfrac{170+85-17-10}{170} \\ &= \dfrac{228}{170} \\ &= \dfrac{114}{85} \end{align*}$$

      **Calcul direct.** On simplifie $\dfrac{8}{20}=\dfrac{2}{5}$, puis on met tout sur ~85~ :

      $$\begin{align*} \dfrac{4}{5}+\dfrac{2}{5}+\dfrac{12}{85} &= \dfrac{102}{85}+\dfrac{12}{85} \\ &= \dfrac{114}{85} \end{align*}$$

      Les deux calculs donnent $\dfrac{114}{85}$.
