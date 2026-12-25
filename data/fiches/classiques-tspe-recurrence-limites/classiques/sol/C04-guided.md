On compare chaque terme $\dfrac{1}{k^2}$ à une différence $\dfrac{1}{k-1}-\dfrac{1}{k}$ : lorsqu'on additionne de telles différences, presque tout se simplifie.

1.
   a. $S_1=1$, puis $S_2=1+\dfrac{1}{4}=\dfrac{5}{4}$, et $S_3=\dfrac{5}{4}+\dfrac{1}{9}=\dfrac{45+4}{36}=\dfrac{49}{36}$.
   b. Pour tout entier ~n>=1~, $S_{n+1}-S_n=\dfrac{1}{(n+1)^2}$. Ce nombre est strictement positif, donc la suite ~(S_n)~ est **strictement croissante**.

2.
   a. Pour ~k>=2~, les nombres ~k~ et ~k-1~ ne sont pas nuls :

      $$\begin{align*} \dfrac{1}{k-1}-\dfrac{1}{k} &= \dfrac{k-(k-1)}{k(k-1)} \\ &= \dfrac{1}{k(k-1)} \end{align*}$$

      De plus, ~0<k-1<k~, donc ~0<k(k-1)<=k^2~. La fonction inverse est décroissante sur $]0\,;+\infty[$, donc $\dfrac{1}{k^2}\leqslant\dfrac{1}{k(k-1)}$. Ainsi :

      $$\dfrac{1}{k^2}\leqslant\dfrac{1}{k-1}-\dfrac{1}{k}$$

   b. Pour tout entier ~n>=1~, on note $P(n)$ la propriété : « $S_n\leqslant2-\dfrac{1}{n}$ ».

      **Initialisation.** ~S_1=1~ et $2-\dfrac{1}{1}=1$. Comme $1\leqslant1$, $P(1)$ est vraie.

      **Hérédité.** Soit ~n>=1~ un entier tel que $P(n)$ est vraie. On a $S_{n+1}=S_n+\dfrac{1}{(n+1)^2}$, donc :

      $$S_{n+1}\leqslant2-\dfrac{1}{n}+\dfrac{1}{(n+1)^2}$$

      Comme ~n+1>=2~, la question 2) a) avec ~k=n+1~ donne $\dfrac{1}{(n+1)^2}\leqslant\dfrac{1}{n}-\dfrac{1}{n+1}$. Donc :

      $$\begin{align*} S_{n+1} &\leqslant 2-\dfrac{1}{n}+\dfrac{1}{n}-\dfrac{1}{n+1} \\ &\leqslant 2-\dfrac{1}{n+1} \end{align*}$$

      La propriété $P(n+1)$ est vraie.

      **Conclusion.** Par récurrence, pour tout entier ~n>=1~, $S_n\leqslant2-\dfrac{1}{n}$.

   c. Pour tout entier ~n>=1~, $S_n\leqslant2-\dfrac{1}{n}\leqslant2$ : la suite ~(S_n)~ est majorée par ~2~. Elle est aussi croissante. Or toute suite croissante et majorée converge, donc **la suite ~(S_n)~ converge**.

      En passant à la limite dans l'inégalité $S_n\leqslant2$, on obtient **$\ell\leqslant2$**.

3.
   a. La différence ~S_p-S_n~ est la somme des termes $\dfrac{1}{k^2}$ pour ~k~ allant de ~n+1~ à ~p~. Comme ~n+1>=2~, on peut écrire l'inégalité de la question 2) a) pour chacun d'eux :

      $$\begin{align*} \dfrac{1}{(n+1)^2} &\leqslant \dfrac{1}{n}-\dfrac{1}{n+1} \\ \dfrac{1}{(n+2)^2} &\leqslant \dfrac{1}{n+1}-\dfrac{1}{n+2} \\ &\ \,\vdots \\ \dfrac{1}{p^2} &\leqslant \dfrac{1}{p-1}-\dfrac{1}{p} \end{align*}$$

      On additionne membre à membre. À gauche, on obtient ~S_p-S_n~. À droite, les termes se simplifient de proche en proche : il reste le premier et le dernier. Donc :

      $$S_p-S_n\leqslant\dfrac{1}{n}-\dfrac{1}{p}$$

   b. Pour ~k>=1~, on calcule :

      $$\dfrac{1}{k}-\dfrac{1}{k+1}=\dfrac{(k+1)-k}{k(k+1)}=\dfrac{1}{k(k+1)}$$

      Or ~k(k+1)>=k^2>0~, donc $\dfrac{1}{k(k+1)}\leqslant\dfrac{1}{k^2}$. Ainsi $\dfrac{1}{k^2}\geqslant\dfrac{1}{k}-\dfrac{1}{k+1}$.

      On additionne ces inégalités pour ~k~ allant de ~n+1~ à ~p~. À droite, les termes se simplifient encore de proche en proche : il reste $\dfrac{1}{n+1}$ au début et $-\dfrac{1}{p+1}$ à la fin. Donc :

      $$S_p-S_n\geqslant\dfrac{1}{n+1}-\dfrac{1}{p+1}$$

   c. Pour tout entier ~p>n~, on a donc :

      $$\dfrac{1}{n+1}-\dfrac{1}{p+1}\leqslant S_p-S_n\leqslant\dfrac{1}{n}-\dfrac{1}{p}$$

      L'entier ~n~ est fixé. Lorsque ~p~ tend vers $+\infty$, ~S_p~ tend vers $\ell$, et $\dfrac{1}{p}$ et $\dfrac{1}{p+1}$ tendent vers ~0~. Les inégalités larges sont conservées à la limite :

      $$\dfrac{1}{n+1}\leqslant\ell-S_n\leqslant\dfrac{1}{n}$$

      On ajoute ~S_n~ à chaque membre : **$S_n+\dfrac{1}{n+1}\leqslant\ell\leqslant S_n+\dfrac{1}{n}$**.

4.
   a. On ajoute les termes un par un.

      ```python
      def somme(n):
          s = 0
          for k in range(1, n + 1):
              s = s + 1 / k**2
          return s
      ```

      `somme(10)` renvoie environ `1.5497677`, donc $S_{10}\approx1.549768$. L'encadrement de la question 3) c) pour ~n=10~ est :

      $$S_{10}+\dfrac{1}{11}\leqslant\ell\leqslant S_{10}+\dfrac{1}{10}$$

      Or $S_{10}+\dfrac{1}{11}\approx1.64068$ et $S_{10}+\dfrac{1}{10}\approx1.64977$. Donc **$1.640<\ell<1.650$**.

      L'amplitude exacte est $\dfrac{1}{10}-\dfrac{1}{11}=\dfrac{1}{110}$, soit environ ~0.009~.

   b. On calcule $\ell=\dfrac{\pi^2}{6}\approx1.64493$, et :

      $$\begin{align*} m &= S_{10}+\dfrac{1}{2}\left(\dfrac{1}{11}+\dfrac{1}{10}\right) \\ &\approx 1.64522 \end{align*}$$

      | Nombre | Valeur | Écart avec $\ell$ |
      | --- | --- | --- |
      | $S_{100}$ | $1.63498$ | environ $0.01$ |
      | $S_{1000}$ | $1.64393$ | environ $0.001$ |
      | $m$ | $1.64522$ | environ $0.0003$ |

      **Le nombre ~m~ est le plus proche de $\ell$**, alors qu'il ne demande que ~10~ termes. La somme seule s'approche lentement de sa limite : d'après la question 3) c), il manque toujours au moins $\dfrac{1}{n+1}$ à ~S_n~. L'encadrement, lui, tient compte de ce qui manque.
