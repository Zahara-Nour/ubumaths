On encadre un entier entre deux puissances de ~10~ voisines : son logarithme décimal donne alors son nombre de chiffres, et même son premier chiffre.

1. Le plus petit entier de ~n~ chiffres est $10^{n-1}$ et le plus petit entier de ~n+1~ chiffres est $10^n$. Donc $10^{n-1}\leqslant A<10^n$.

   Pour tout entier ~k~, $\log(10^k)=\dfrac{k\ln(10)}{\ln(10)}=k$. De plus, $\ln$ est strictement croissante sur $]0\,;+\infty[$ et $\ln(10)>0$, donc $\log$ est strictement croissante. On l'applique aux trois membres, strictement positifs : **$n-1\leqslant\log(A)<n$**. Ainsi, ~n-1~ est le plus grand entier inférieur ou égal à $\log(A)$.

   Or $\log\left(2^{100}\right)=\dfrac{100\ln(2)}{\ln(10)}=100\log(2)\approx30.103$, donc ~n-1=30~. **$2^{100}$ a ~31~ chiffres.**

2. Soit ~n~ le nombre de chiffres de ~2^m~ : $10^{n-1}\leqslant2^m<10^n$. Il n'y a pas égalité à gauche. En effet, $2^m\ne1$ car $m\geqslant1$, et les autres puissances de ~10~ sont divisibles par ~5~, ce qui n'est pas le cas de ~2^m~. Donc $10^{n-1}<2^m$. Ce sont des entiers : $10^{n-1}\leqslant2^m-1<10^n$. **Les nombres ~2^m~ et ~2^m-1~ ont le même nombre de chiffres.**

   Le nombre ~N~ a donc autant de chiffres que $2^{136\,279\,841}$, dont le logarithme décimal est :

   $$136\,279\,841\times\log(2)\approx41\,024\,319.945$$

   La valeur donnée de $\log(2)$ est exacte à $10^{-11}$ près : l'erreur sur le produit est inférieure à ~0.002~. **Le nombre ~N~ a $41\,024\,320$ chiffres.**

   Avec ~0.301~, on trouve $41\,020\,232.1$, donc $41\,020\,233$ chiffres : **il en manque $4\,087$**. La petite erreur d'arrondi est multipliée par plus de ~136~ millions.

3. **Le premier chiffre.** On a $\log\left(2^{136\,279\,841}\right)=41\,024\,319+s$, avec $s\approx0.945$. On multiplie par $\ln(10)$, puis on prend l'exponentielle :

   $$2^{136\,279\,841}=10^{41\,024\,319}\times10^s$$

   Or $10^s\approx8.8$ : ce nombre est compris entre $8\times10^{41\,024\,319}$ et $9\times10^{41\,024\,319}$, son premier chiffre est ~8~. Il ne finit pas par ~0~, donc lui retirer ~1~ ne change que son dernier chiffre. **Le premier chiffre de ~N~ est ~8~.**

   **Le dernier chiffre.** Les puissances ~2~, ~4~, ~8~, ~16~, ~32~ finissent par ~2~, ~4~, ~8~, ~6~, ~2~. Le dernier chiffre de $2^{k+1}$ ne dépend que de celui de ~2^k~ : la liste ~2~, ~4~, ~8~, ~6~ se répète tous les ~4~ rangs. Comme $136\,279\,841=4\times34\,069\,960+1$, le nombre $2^{136\,279\,841}$ finit par ~2~. **Le dernier chiffre de ~N~ est ~1~.**

4. D'après la question 2), ~2^m-1~ a autant de chiffres que ~2^m~. Il en a au moins $10^8$ si et seulement si $2^m\geqslant10^{99\,999\,999}$. Comme $\log$ est strictement croissante, cela équivaut à :

   $$m\log(2)\geqslant99\,999\,999$$

   On divise par $\log(2)$, qui est strictement positif : $m\geqslant\dfrac{99\,999\,999}{\log(2)}\approx332\,192\,806.2$. **Il faut $m\geqslant332\,192\,807$.** Il faut encore que ~2^m-1~ soit premier, et c'est là toute la difficulté.
