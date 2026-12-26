Le nombre de six suit une loi binomiale, et « au moins » se calcule par l'évènement contraire : obtenir trop peu de six.

1. On lance des dés : c'est la même épreuve répétée de façon indépendante, avec deux issues, obtenir un six (succès, de probabilité $\dfrac{1}{6}$) ou non. Le nombre de six compte les succès. Il suit donc une loi binomiale : ~X~, avec ~6~ dés, suit $\mathcal{B}\left(6\,;\dfrac{1}{6}\right)$ ; ~Y~, avec ~12~ dés, suit $\mathcal{B}\left(12\,;\dfrac{1}{6}\right)$ ; ~Z~, avec ~18~ dés, suit $\mathcal{B}\left(18\,;\dfrac{1}{6}\right)$.

   **Pari I.** On perd si l'on n'obtient aucun six :

   $$P(X\geqslant 1)=1-\left(\dfrac{5}{6}\right)^6\approx 0.6651$$

   **Pari II.** On perd si l'on obtient zéro ou un seul six :

   $$\begin{align*} P(Y\geqslant 2) &= 1-\left(\dfrac{5}{6}\right)^{12}-12\times\dfrac{1}{6}\times\left(\dfrac{5}{6}\right)^{11} \\ &\approx 0.6187 \end{align*}$$

   **Pari III.** On perd si l'on obtient zéro, un ou deux six :

   $$\begin{align*} P(Z=0) &= \left(\dfrac{5}{6}\right)^{18}\approx 0.0376 \\ P(Z=1) &= 18\times\dfrac{1}{6}\times\left(\dfrac{5}{6}\right)^{17}\approx 0.1352 \\ P(Z=2) &= \binom{18}{2}\left(\dfrac{1}{6}\right)^2\left(\dfrac{5}{6}\right)^{16}\approx 0.2299 \end{align*}$$

   On enlève ces trois probabilités à ~1~, sans les arrondir : $P(Z\geqslant 3)\approx 0.5973$.

   **Le pari I est le plus sûr, puis le pari II, puis le pari III.** La proportion de six demandée est la même, mais les chances ne le sont pas.

2. Avec ~n~ dés, le nombre de six suit la loi $\mathcal{B}\left(n\,;\dfrac{1}{6}\right)$. La probabilité d'obtenir au moins deux six est :

   $$1-\left(\dfrac{5}{6}\right)^n-\dfrac{n}{6}\left(\dfrac{5}{6}\right)^{n-1}$$

   Elle ne peut pas baisser quand on ajoute un dé : si l'on a déjà deux six, un dé de plus n'y change rien. Il suffit donc de trouver le premier nombre de dés qui convient. À la calculatrice, on trouve environ ~0.6635~ avec ~13~ dés, ce qui est inférieur à ~0.6651~, et environ ~0.7040~ avec ~14~ dés.

   **Ce pari est au moins aussi sûr que le pari I à partir de ~14~ dés.**

3. La fonction `proba(n, k)` renvoie la probabilité d'obtenir au moins `k` six avec `n` dés. Elle additionne les probabilités d'obtenir ~0~ six, ~1~ six, et ainsi de suite jusqu'à `k - 1` six, puis enlève cette somme à ~1~. On utilise l'égalité $\left(\dfrac{1}{6}\right)^j\left(\dfrac{5}{6}\right)^{n-j}=\dfrac{5^{n-j}}{6^n}$.

   ```python
   from math import comb

   def proba(n, k):
       s = 0
       for j in range(k):
           s = s + comb(n, j) * 5**(n-j) / 6**n
       return 1 - s

   for N in [1, 2, 3, 4, 5, 10, 100]:
       print(N, round(proba(6 * N, N), 4))
   ```

   Le programme donne :

   | $N$ | dés | probabilité de gagner |
   | --- | --- | --- |
   | $1$ | $6$ | $0.6651$ |
   | $2$ | $12$ | $0.6187$ |
   | $3$ | $18$ | $0.5973$ |
   | $4$ | $24$ | $0.5845$ |
   | $5$ | $30$ | $0.5757$ |
   | $10$ | $60$ | $0.5536$ |
   | $100$ | $600$ | $0.5170$ |

   **On conjecture que cette probabilité diminue quand ~N~ augmente, et qu'elle se rapproche de ~0.5~.** Ces valeurs ne sont pas une démonstration, mais elles vont toutes dans ce sens.
