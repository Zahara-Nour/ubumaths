On compte les choix faits avant d'ouvrir la boîte vide : le nombre de choix de la poche gauche suit une loi binomiale.

1. Supposons d'abord que la boîte trouvée vide est celle de gauche, et qu'il reste ~k~ allumettes à droite. Avant cette ouverture, il a choisi ~n~ fois la poche gauche et ~n-k~ fois la poche droite, soit ~2n-k~ choix en tout.

   On note ~X~ le nombre de fois où il choisit la poche gauche parmi les ~2n-k~ premiers choix. On répète ~2n-k~ fois la même épreuve, « choisir une poche », de façon indépendante, avec deux issues : la gauche (succès, de probabilité $\dfrac{1}{2}$) ou la droite. ~X~ compte les succès, donc ~X~ suit la loi $\mathcal{B}\left(2n-k\,;\dfrac{1}{2}\right)$ :

   $$\begin{align*} P(X=n) &= \binom{2n-k}{n}\left(\dfrac{1}{2}\right)^n\left(\dfrac{1}{2}\right)^{n-k} \\ &= \binom{2n-k}{n}\left(\dfrac{1}{2}\right)^{2n-k} \end{align*}$$

   Il trouve vide la boîte de gauche, avec ~k~ allumettes à droite, exactement quand ~X=n~ et que le choix suivant est encore la poche gauche. Ce choix est indépendant des précédents, donc la probabilité est $P(X=n)\times\dfrac{1}{2}$.

   Par symétrie, la probabilité est la même si la boîte trouvée vide est celle de droite. Ces deux cas ne peuvent pas se produire ensemble, donc on additionne :

   $$\begin{align*} P(K=k) &= 2\times P(X=n)\times\dfrac{1}{2} \\ &= \binom{2n-k}{n}\left(\dfrac{1}{2}\right)^{2n-k} \end{align*}$$

   **C'est la formule annoncée.** Voici par exemple la loi de ~K~ pour ~n=4~ :

   | $k$ | $0$ | $1$ | $2$ | $3$ | $4$ |
   | --- | --- | --- | --- | --- | --- |
   | $P(K=k)$ | $\dfrac{35}{128}$ | $\dfrac{35}{128}$ | $\dfrac{15}{64}$ | $\dfrac{5}{32}$ | $\dfrac{1}{16}$ |

   ```barres
   titre: Loi de K pour n = 4
   axes: allumettes restantes ; probabilité (en %)
   0 = 27.3 %
   1 = 27.3 %
   2 = 23.4 %
   3 = 15.6 %
   4 = 6.3 %
   valeurs: oui
   ```

2. Ces probabilités sont strictement positives : on compare leur quotient à ~1~. Soit ~k~ un entier tel que $0\leqslant k\leqslant n-1$. On écrit les coefficients binomiaux avec des factorielles :

   $$\begin{align*} \binom{2n-k-1}{n} &= \dfrac{(2n-k-1)!}{n!\,(n-k-1)!} \\ \binom{2n-k}{n} &= \dfrac{(2n-k)!}{n!\,(n-k)!} \end{align*}$$

   Leur quotient est $\dfrac{n-k}{2n-k}$, et celui des puissances de $\dfrac{1}{2}$ est ~2~. Donc :

   $$\dfrac{P(K=k+1)}{P(K=k)}=\dfrac{2n-2k}{2n-k}$$

   Pour ~k=0~, ce quotient vaut ~1~ : $P(K=1)=P(K=0)$. Pour $k\geqslant 1$, le numérateur est strictement inférieur au dénominateur : la probabilité diminue quand on passe de ~k~ à ~k+1~.

   **Quel que soit ~n~, les valeurs les plus probables sont ~0~ et ~1~, à égalité.**

3. On programme la formule, puis on additionne : les produits $k\times P(K=k)$ pour l'espérance, les probabilités jusqu'à atteindre ~c~ pour le seuil.

   ```python
   from math import comb

   def proba(n, k):
       return comb(2*n - k, n) / 2**(2*n - k)

   def esperance(n):
       s = 0
       for k in range(n + 1):
           s = s + k * proba(n, k)
       return s

   def seuil(n, c):
       k = 0
       s = proba(n, 0)
       while s < c:
           k = k + 1
           s = s + proba(n, k)
       return k

   print(round(esperance(50), 2))
   print(seuil(50, 0.5))
   ```

   Le programme affiche `7.04`, puis `6`. **En moyenne, il reste environ ~7~ allumettes sur ~50~ dans l'autre boîte, et un peu plus d'une fois sur deux, il en reste au plus ~6~.** En affichant aussi les sommes, on trouve $P(K\leqslant 5)\approx 0.4616$ et $P(K\leqslant 6)\approx 0.5295$.
