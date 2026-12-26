La proportion observée est la moyenne d'un échantillon : on connaît son espérance, on majore sa variance, puis on applique l'inégalité de Bienaymé-Tchebychev.

1. On note $X_i$ la variable aléatoire qui vaut ~1~ si la personne numéro ~i~ est favorable, et ~0~ sinon. Alors $E(X_i)=p$ et $V(X_i)=p-p^2=p(1-p)$. De plus, $F_n=\dfrac{X_1+X_2+\ldots+X_n}{n}$. Par linéarité de l'espérance, $E(F_n)=p$. Les épreuves sont indépendantes, donc les variances s'additionnent :

   $$V(F_n)=\dfrac{1}{n^2}\times np(1-p)=\dfrac{p(1-p)}{n}$$

   On ne connaît pas ~p~, mais :

   $$\dfrac{1}{4}-p(1-p)=\left(p-\dfrac{1}{2}\right)^2\geqslant 0$$

   Donc $p(1-p)\leqslant\dfrac{1}{4}$ et $V(F_n)\leqslant\dfrac{1}{4n}$. On applique l'inégalité de Bienaymé-Tchebychev à $F_n$ :

   $$P(|F_n-p|\geqslant\delta)\leqslant\dfrac{V(F_n)}{\delta^2}\leqslant\dfrac{1}{4n\delta^2}$$

   Il suffit donc que $\dfrac{1}{4n\delta^2}\leqslant\alpha$, c'est-à-dire que $n\geqslant\dfrac{1}{4\alpha\delta^2}$. Pour $\delta=0.03$ et $\alpha=0.05$ :

   $$\dfrac{1}{4\times0.05\times0.03^2}\approx 5\,555.6$$

   **Il suffit d'interroger $5\,556$ personnes.**

2. D'après la formule $\dfrac{1}{4\alpha\delta^2}$ :

   **Pour une précision deux fois meilleure**, on divise $\delta$ par ~2~, donc $\delta^2$ par ~4~ : **il faut quatre fois plus de personnes**, soit $22\,223$.

   **Pour un risque deux fois plus petit**, on divise $\alpha$ par ~2~ : **il faut deux fois plus de personnes**, soit $11\,112$.

   **La taille de la population n'intervient pas**, tant qu'elle est très grande devant ~n~ : il suffit d'interroger autant de monde pour une grande ville que pour un pays entier.

3. On note ~S~ le nombre de personnes favorables. On répète ~n~ fois la même épreuve de façon indépendante et ~S~ compte les succès, de probabilité ~0.5~ : ~S~ suit la loi $\mathcal{B}(n\,;0.5)$, et $F_n=\dfrac{S}{n}$. Pour chaque ~k~, $P(S=k)=\dfrac{\binom{n}{k}}{2^n}$.

   La condition $\left|\dfrac{k}{n}-0.5\right|\geqslant 0.03$ s'écrit, en multipliant par ~200n~, $100\times|2k-n|\geqslant 6n$. Elle ne contient plus que des entiers :

   ```python
   from math import comb

   def risque(n):
       s = 0
       for k in range(n + 1):
           if 100 * abs(2*k - n) >= 6 * n:
               s = s + comb(n, k)
       return s / 2**n

   print(round(risque(1000), 4))
   print(round(risque(1100), 5))
   ```

   Le programme affiche `0.062`, puis `0.04997`.

   Avec $1\,000$ personnes, le risque est d'environ ~0.062~, alors que l'inégalité dit seulement qu'il est d'au plus $\dfrac{1}{3.6}\approx 0.278$. **Environ $1\,100$ personnes suffisent pour avoir la précision ~0.03~ et le risque ~0.05~ : les instituts ne sont pas imprudents.** L'inégalité de Bienaymé-Tchebychev est valable pour toutes les lois ; elle donne une condition suffisante, mais pas la plus petite taille possible.

4. Ici, $F_n$ est la moyenne d'un échantillon d'une loi d'espérance ~0.43~. Sortir de l'intervalle $]0.42\,;0.44[$, c'est s'écarter de ~0.43~ d'au moins ~0.01~. La variance de $F_n$ est toujours d'au plus $\dfrac{1}{4n}$. D'après l'inégalité de Bienaymé-Tchebychev, avec $\delta=0.01$ :

   $$\begin{align*} P(|F_n-0.43|\geqslant 0.01) &\leqslant \dfrac{1}{4\times2\,000\,000\times0.01^2} \\ &\leqslant \dfrac{1}{800} \end{align*}$$

   **Cette probabilité est d'au plus $\dfrac{1}{800}=0.00125$** : il était presque certain que le sondage annonce la défaite de Roosevelt.

   **Interroger plus de monde n'aurait pas aidé.** D'après la loi des grands nombres, la fréquence observée se rapproche de la proportion parmi les personnes susceptibles de répondre, ~0.43~, et non de la proportion dans tout le pays. Si l'échantillon est mal choisi, plus il est grand, plus on est sûr de se tromper.
