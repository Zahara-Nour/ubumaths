Les intervalles musicaux multiplient les fréquences. Le logarithme en fait des additions : on peut alors les mesurer et les comparer.

1. Douze demi-tons font une octave, donc $q^{12}=2$. Comme ~q>0~, on prend le logarithme : $12\ln(q)=\ln(2)$. Donc **$q=\mathrm{e}^{\frac{\ln(2)}{12}}=2^{\frac{1}{12}}\approx1.0595$**.

   On a $\ln(q^n)=n\ln(q)=\dfrac{n\ln(2)}{12}$. Deux réels strictement positifs sont égaux si et seulement si leurs logarithmes sont égaux :

   $$\begin{align*} q^n=r &\iff \dfrac{n\ln(2)}{12}=\ln(r) \\ &\iff n=\dfrac{12\ln(r)}{\ln(2)} \end{align*}$$

   Pour $r=\dfrac{3}{2}$, on trouve $n\approx7.020$. **La quinte juste vaut environ ~7.020~ demi-tons** : au piano, on la remplace par ~7~ demi-tons.

2. Le rapport entre douze quintes justes et sept octaves est :

   $$\dfrac{(3/2)^{12}}{2^7}=\dfrac{3^{12}}{2^{19}}=\dfrac{531\,441}{524\,288}$$

   L'écart est $\dfrac{12}{\ln(2)}\ln\left(\dfrac{531\,441}{524\,288}\right)\approx0.235$. **Douze quintes justes dépassent sept octaves d'environ ~0.235~ demi-ton.**

   Supposons que ~a~ quintes justes, avec $a\geqslant1$, donnent un nombre entier ~b~ d'octaves. Comme on monte, $b\geqslant0$. Alors $\left(\dfrac{3}{2}\right)^a=2^b$, donc $3^a=2^{a+b}$. Or ~3^a~ est impair, comme produit de nombres impairs, et $2^{a+b}$ est pair, car $a+b\geqslant1$. C'est impossible. **Aucun nombre de quintes justes ne donne un nombre entier d'octaves.**

3.
   a. Un degré multiplie la fréquence par $2^{\frac{1}{N}}$. La quinte juste vaut ~x~ degrés, où $2^{\frac{x}{N}}=\dfrac{3}{2}$. On prend le logarithme : $\dfrac{x}{N}\ln(2)=\ln\left(\dfrac{3}{2}\right)$, donc $\dfrac{x}{N}=\dfrac{\ln(3/2)}{\ln(2)}$. Un degré vaut $\dfrac{12}{N}$ demi-tons. L'écart, en demi-tons, est donc :

      $$\dfrac{12}{N}|k-x|=12\left|\dfrac{k}{N}-\dfrac{\ln(3/2)}{\ln(2)}\right|$$

      S'il était nul, on aurait $2^{\frac{k}{N}}=\dfrac{3}{2}$, donc $2^k=\left(\dfrac{3}{2}\right)^N$ : ~N~ quintes justes feraient ~k~ octaves. C'est impossible d'après la question 2). **L'écart n'est jamais nul.**
   b. On garde en mémoire le meilleur écart déjà trouvé :

      ```python
      from math import log

      quinte = log(3 / 2) / log(2)
      record = 12
      for N in range(1, 61):
          k = round(N * quinte)
          ecart = 12 * abs(k / N - quinte)
          if ecart < record:
              record = ecart
              print(N, k, round(ecart, 4))
      ```

      Le programme affiche :

      | $N$ | $k$ | écart |
      | --- | --- | --- |
      | $1$ | $1$ | $4.9804$ |
      | $2$ | $1$ | $1.0196$ |
      | $3$ | $2$ | $0.9804$ |
      | $5$ | $3$ | $0.1804$ |
      | $7$ | $4$ | $0.1624$ |
      | $12$ | $7$ | $0.0196$ |
      | $29$ | $17$ | $0.0149$ |
      | $41$ | $24$ | $0.0048$ |
      | $53$ | $31$ | $0.0007$ |

      Avec ~12~ degrés, l'écart est huit fois plus petit qu'avec ~7~. Pour faire mieux, il faut au moins ~29~ degrés. **Le nombre ~12~ est un excellent compromis** : une quinte presque juste, avec peu de touches.
