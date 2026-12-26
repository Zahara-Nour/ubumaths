Un entier qui a ~n~ chiffres est compris entre deux puissances de ~10~ voisines. Le logarithme décimal lit directement l'exposant, donc le nombre de chiffres.

1.
   a. Le plus petit entier de ~n~ chiffres est $10^{n-1}$ (un ~1~ suivi de ~n-1~ zéros). Le plus petit entier de ~n+1~ chiffres est $10^n$. Donc **$10^{n-1}\leqslant A<10^n$**.

      Pour tout entier ~k~, $\log(10^k)=\dfrac{k\ln(10)}{\ln(10)}=k$. De plus, $\ln$ est strictement croissante sur $]0\,;+\infty[$ et $\ln(10)>0$, donc $\log$ est aussi strictement croissante. On l'applique aux trois membres, qui sont strictement positifs : **$n-1\leqslant\log(A)<n$**.

      Le plus grand entier inférieur ou égal à $\log(A)$ est donc ~n-1~. **Ainsi ~n~ est la partie entière de $\log(A)$, plus ~1~.**
   b. On a $\log(2^m)=\dfrac{m\ln(2)}{\ln(10)}$, donc **$\log(2^m)=m\log(2)$**. Pour ~m=100~, $100\log(2)\approx30.103$, de partie entière ~30~. **$2^{100}$ a ~31~ chiffres.**
   c. Tant que ~A~ a au moins deux chiffres, on enlève le dernier et on en compte un de plus :

      ```python
      def nb_chiffres(A):
          n = 1
          while A >= 10:
              A = A // 10
              n = n + 1
          return n
      ```

      `nb_chiffres(2**100)` renvoie ~31~ : **c'est le résultat de la formule**.

2.
   a. Le nombre ~2^m~ n'est pas égal à ~1~, car $m\geqslant1$. Les autres puissances de ~10~ (~10~, ~100~, $1\,000$…) finissent par ~0~ : elles sont divisibles par ~5~. Or ~2^m~ est un produit de ~2~, il n'est pas divisible par ~5~. **Donc ~2^m~ n'est pas une puissance de ~10~.**

      Soit ~n~ le nombre de chiffres de ~2^m~. Alors $10^{n-1}\leqslant2^m$, et il n'y a pas égalité : $10^{n-1}<2^m$. Ce sont des entiers, donc $10^{n-1}\leqslant2^m-1$. De plus, $2^m-1<2^m<10^n$. **Le nombre ~2^m-1~ a donc aussi ~n~ chiffres.**
   b. On calcule :

      $$136\,279\,841\times0.30102999566\approx41\,024\,319.945$$

      La valeur donnée de $\log(2)$ est exacte à $10^{-11}$ près : l'erreur sur le produit est inférieure à ~0.002~, elle ne change pas la partie entière. **Le nombre ~N~ a $41\,024\,320$ chiffres.**

      Ensuite, $\dfrac{41\,024\,320}{3\,000}\approx13\,674.8$ : **il faut $13\,675$ pages**.
   c. $136\,279\,841\times0.301\approx41\,020\,232.1$. **L'élève trouve $41\,020\,233$ chiffres**, soit $4\,087$ de moins. L'erreur sur $\log(2)$ est d'environ ~0.00003~, mais elle est multipliée par plus de ~136~ millions. **Il ne faut pas arrondir avant la fin.**

3.
   a. Soit ~s~ la partie décimale de $\log\left(2^{136\,279\,841}\right)$. On a :

      $$\ln\left(2^{136\,279\,841}\right)=(41\,024\,319+s)\ln(10)$$

      On prend l'exponentielle : **$2^{136\,279\,841}=10^{41\,024\,319}\times10^s$**, où $s\approx0.945$.

      Or $10^s\approx8.8$. Le nombre $2^{136\,279\,841}$ est donc compris entre $8\times10^{41\,024\,319}$ et $9\times10^{41\,024\,319}$ : son premier chiffre est ~8~. Comme il ne finit pas par ~0~, lui retirer ~1~ ne change que son dernier chiffre. **Le premier chiffre de ~N~ est ~8~.**
   b. Les premières puissances de ~2~ sont ~2~, ~4~, ~8~, ~16~, ~32~. Le dernier chiffre de $2^{k+1}$ ne dépend que de celui de ~2^k~ : les derniers chiffres ~2~, ~4~, ~8~, ~6~ se répètent donc tous les ~4~ rangs.

      Or $136\,279\,841=4\times34\,069\,960+1$. Donc $2^{136\,279\,841}$ finit comme ~2^1~, par ~2~. **Le dernier chiffre de ~N~ est ~1~.**

4. D'après la question 2) a), ~2^m-1~ a autant de chiffres que ~2^m~. Il en a au moins $10^8$ si et seulement si la partie entière de $m\log(2)$ est au moins $10^8-1$, c'est-à-dire :

   $$m\log(2)\geqslant99\,999\,999$$

   On divise par $\log(2)$, qui est strictement positif : $m\geqslant\dfrac{99\,999\,999}{\log(2)}\approx332\,192\,806.2$. **Il faut $m\geqslant332\,192\,807$.** Avoir assez de chiffres ne suffit pas : il faut encore que ~2^m-1~ soit premier, et c'est là toute la difficulté.

5. L'exposant est $9^9=387\,420\,489$. Comme pour les puissances de ~2~ :

   $$\begin{align*} \log\left(9^{(9^9)}\right) &= 387\,420\,489\times\log(9) \\ &\approx369\,693\,099.6 \end{align*}$$

   **Ce nombre a $369\,693\,100$ chiffres** : environ neuf fois plus que ~N~.
