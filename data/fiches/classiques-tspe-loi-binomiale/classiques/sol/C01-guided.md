« Au moins » se calcule par l'évènement contraire : on enlève à ~1~ les probabilités d'obtenir trop peu de six.

1.
   a. On répète ~6~ fois la même épreuve, « lancer un dé », de façon indépendante. Chaque épreuve a deux issues : obtenir un six (succès, de probabilité $\dfrac{1}{6}$) ou non. ~X~ compte les succès, donc **~X~ suit la loi $\mathcal{B}\left(6\,;\dfrac{1}{6}\right)$**.
   b. On gagne le pari I si $X\geqslant 1$. L'évènement contraire est $\{X=0\}$ : aucun dé ne donne six.

      $$\begin{align*} P(X\geqslant 1) &= 1-\left(\dfrac{5}{6}\right)^6 \\ &= \dfrac{31\,031}{46\,656} \\ &\approx 0.6651 \end{align*}$$

      **On gagne le pari I avec une probabilité d'environ ~0.6651~.**

2.
   a. C'est la même épreuve, répétée ~12~ fois ou ~18~ fois de façon indépendante, et on compte les succès. Donc **~Y~ suit la loi $\mathcal{B}\left(12\,;\dfrac{1}{6}\right)$ et ~Z~ suit la loi $\mathcal{B}\left(18\,;\dfrac{1}{6}\right)$**.
   b. L'évènement contraire de $\{Y\geqslant 2\}$ est formé de $\{Y=0\}$ et de $\{Y=1\}$. Or :

      $$\begin{align*} P(Y=0) &= \left(\dfrac{5}{6}\right)^{12} \\ P(Y=1) &= \binom{12}{1}\times\dfrac{1}{6}\times\left(\dfrac{5}{6}\right)^{11} \\ &= 2\left(\dfrac{5}{6}\right)^{11} \end{align*}$$

      On enlève ces deux probabilités à ~1~ :

      $$P(Y\geqslant 2)=1-\left(\dfrac{5}{6}\right)^{12}-2\left(\dfrac{5}{6}\right)^{11}$$

      **On gagne le pari II avec une probabilité d'environ ~0.6187~.**
   c. On applique la formule de la loi binomiale, puis la calculatrice :

      $$\begin{align*} P(Z=0) &= \left(\dfrac{5}{6}\right)^{18}\approx 0.0376 \\ P(Z=1) &= 18\times\dfrac{1}{6}\times\left(\dfrac{5}{6}\right)^{17}\approx 0.1352 \\ P(Z=2) &= \binom{18}{2}\left(\dfrac{1}{6}\right)^2\left(\dfrac{5}{6}\right)^{16}\approx 0.2299 \end{align*}$$

      On enlève ces trois probabilités à ~1~, sans les arrondir : $P(Z\geqslant 3)\approx 0.5973$. **On gagne le pari III avec une probabilité d'environ ~0.5973~.**
   d. **Le pari I est le plus sûr**, puis vient le pari II, puis le pari III. Le raisonnement est faux : la proportion de six demandée est la même, mais les chances ne le sont pas.

3. On utilise encore la formule de la loi binomiale :

   $$\begin{align*} P(X=1) &= 6\times\dfrac{1}{6}\times\left(\dfrac{5}{6}\right)^5\approx 0.4019 \\ P(Y=2) &= \binom{12}{2}\left(\dfrac{1}{6}\right)^2\left(\dfrac{5}{6}\right)^{10}\approx 0.2961 \\ P(Z=3) &= \binom{18}{3}\left(\dfrac{1}{6}\right)^3\left(\dfrac{5}{6}\right)^{15}\approx 0.2452 \end{align*}$$

   **Ces probabilités baissent aussi** : plus il y a de dés, plus il est rare d'obtenir exactement un six pour six dés.

4.
   a. Le nombre de six obtenus avec ~n~ dés suit la loi $\mathcal{B}\left(n\,;\dfrac{1}{6}\right)$, pour les mêmes raisons. On perd si l'on obtient zéro ou un seul six. La probabilité de gagner est donc :

      $$1-\left(\dfrac{5}{6}\right)^n-\dfrac{n}{6}\left(\dfrac{5}{6}\right)^{n-1}$$

   b. Si les ~n~ premiers dés donnent déjà au moins deux six, un dé de plus n'y change rien : on gagne encore. Ajouter un dé garde donc tous les cas gagnants : **la probabilité de gagner ne peut pas baisser**.
   c. Il faut une probabilité d'au moins $P(X\geqslant 1)\approx 0.6651$. À la calculatrice, on trouve environ ~0.6635~ avec ~13~ dés : ce n'est pas assez, et c'est encore moins avec moins de dés, d'après la question b). Avec ~14~ dés, on trouve environ ~0.7040~. **Il faut ~14~ dés.**

5.
   a. On additionne dans `s` les probabilités d'obtenir ~0~ six, ~1~ six, et ainsi de suite jusqu'à `k - 1` six, puis on enlève cette somme à ~1~ :

      ```python
      from math import comb

      def proba(n, k):
          s = 0
          for j in range(k):
              s = s + comb(n, j) * 5**(n-j) / 6**n
          return 1 - s
      ```

      En effet, $\left(\dfrac{1}{6}\right)^j\left(\dfrac{5}{6}\right)^{n-j}=\dfrac{5^{n-j}}{6^n}$. On peut aussi écrire `comb(n, j) * (1/6)**j * (5/6)**(n-j)`.
   b. On appelle la fonction pour chaque valeur de ~N~ :

      ```python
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

   c. **On conjecture que cette probabilité diminue quand ~N~ augmente, et qu'elle se rapproche de ~0.5~.** Sept valeurs ne sont pas une démonstration, mais elles vont toutes dans ce sens : le pari de Pepys à ~6~ dés semble être le plus sûr de tous.
