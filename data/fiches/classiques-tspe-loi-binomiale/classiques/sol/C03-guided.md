On compte les choix faits avant d'ouvrir la boîte vide : le nombre de choix de la poche gauche suit une loi binomiale.

1.
   a. Les trois premiers choix, G, D et G, vident la boîte de gauche et laissent une allumette à droite. Au quatrième choix, il ouvre la boîte de gauche : elle est vide. Il reste une allumette dans l'autre, donc **~K=1~**.
   b. Il reste ~2~ allumettes dans l'autre boîte si elle n'a jamais servi. Les suites sont **GGG et DDD** : deux choix vident la boîte, le troisième la trouve vide. Les choix sont indépendants, donc chacune a la probabilité $\left(\dfrac{1}{2}\right)^3=\dfrac{1}{8}$ :

      $$P(K=2)=2\times\dfrac{1}{8}=\dfrac{1}{4}$$

   c. Si la boîte trouvée vide est celle de gauche, les trois premiers choix contiennent deux G et un D, puis vient un G : **GGDG, GDGG, DGGG**. Si c'est celle de droite, on échange les rôles : **DDGD, DGDD, GDDD**. Cela fait ~6~ suites de ~4~ choix, chacune de probabilité $\left(\dfrac{1}{2}\right)^4=\dfrac{1}{16}$ :

      $$P(K=1)=6\times\dfrac{1}{16}=\dfrac{3}{8}$$

      ~K~ ne peut valoir que ~0~, ~1~ ou ~2~, donc :

      $$P(K=0)=1-\dfrac{1}{4}-\dfrac{3}{8}=\dfrac{3}{8}$$

2.
   a. La boîte de gauche a été vidée : il a choisi la poche gauche **~n~ fois**. Il reste ~k~ allumettes à droite : il a choisi la poche droite **~n-k~ fois**. En tout, il a fait **~2n-k~ choix**.
   b. On répète ~2n-k~ fois la même épreuve, « choisir une poche », de façon indépendante. Chaque épreuve a deux issues : la poche gauche (succès, de probabilité $\dfrac{1}{2}$) ou la droite. ~X~ compte les succès, donc **~X~ suit la loi $\mathcal{B}\left(2n-k\,;\dfrac{1}{2}\right)$**. Ainsi :

      $$\begin{align*} P(X=n) &= \binom{2n-k}{n}\left(\dfrac{1}{2}\right)^n\left(\dfrac{1}{2}\right)^{n-k} \\ &= \binom{2n-k}{n}\left(\dfrac{1}{2}\right)^{2n-k} \end{align*}$$

   c. Il trouve vide la boîte de gauche, avec ~k~ allumettes à droite, exactement quand deux évènements se produisent : ~X=n~, puis le choix suivant est la poche gauche. Ce choix est indépendant des précédents et a la probabilité $\dfrac{1}{2}$. La probabilité cherchée est donc $P(X=n)\times\dfrac{1}{2}$.

      Les deux poches jouent le même rôle : la probabilité est la même pour la boîte de droite. Ces deux cas ne peuvent pas se produire ensemble, donc on additionne :

      $$\begin{align*} P(K=k) &= 2\times P(X=n)\times\dfrac{1}{2} \\ &= P(X=n) \\ &= \binom{2n-k}{n}\left(\dfrac{1}{2}\right)^{2n-k} \end{align*}$$

      Pour ~n=2~, on retrouve bien $\dfrac{6}{16}=\dfrac{3}{8}$, puis $\dfrac{3}{8}$ et $\dfrac{1}{4}$.

3.
   a. On prend ~n=4~. Par exemple, $P(K=0)=\binom{8}{4}\left(\dfrac{1}{2}\right)^8=\dfrac{70}{256}=\dfrac{35}{128}$. De même pour les autres valeurs :

      | $k$ | $0$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- | --- |
      | $P(K=k)$ | $\dfrac{35}{128}$ | $\dfrac{35}{128}$ | $\dfrac{15}{64}$ | $\dfrac{5}{32}$ | $\dfrac{1}{16}$ |

      On écrit tout avec le dénominateur ~256~ :

      $$\dfrac{70+70+60+40+16}{256}=\dfrac{256}{256}=1$$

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

   b. On multiplie chaque valeur par sa probabilité :

      $$\begin{align*} E(K) &= \dfrac{0\times70+1\times70+2\times60}{256} \\ &+\dfrac{3\times40+4\times16}{256} \\ &= \dfrac{374}{256} \\ &= \dfrac{187}{128}\approx 1.46 \end{align*}$$

      **Si l'on répète l'expérience un grand nombre de fois avec des boîtes de ~4~ allumettes, il en reste en moyenne environ ~1.46~ dans l'autre boîte.**

4.
   a. On remplace ~k~ par ~k+1~ dans la formule : l'exposant devient ~2n-k-1~. Le quotient des puissances de $\dfrac{1}{2}$ vaut donc ~2~. Pour les coefficients binomiaux :

      $$\begin{align*} \binom{2n-k-1}{n} &= \dfrac{(2n-k-1)!}{n!\,(n-k-1)!} \\ \binom{2n-k}{n} &= \dfrac{(2n-k)!}{n!\,(n-k)!} \end{align*}$$

      Or $(n-k)!=(n-k)\times(n-k-1)!$ et $(2n-k)!=(2n-k)\times(2n-k-1)!$. Le quotient des coefficients est donc $\dfrac{n-k}{2n-k}$. **On multiplie par ~2~** :

      $$\dfrac{P(K=k+1)}{P(K=k)}=\dfrac{2(n-k)}{2n-k}$$

   b. On compare le numérateur ~2n-2k~ au dénominateur ~2n-k~, qui est strictement positif. Pour ~k=0~, ils sont égaux : le quotient vaut ~1~, donc $P(K=1)=P(K=0)$. Pour $k\geqslant 1$, on a ~2n-2k<2n-k~ : le quotient est strictement inférieur à ~1~, et la probabilité diminue quand on passe de ~k~ à ~k+1~.

      **Quel que soit ~n~, les valeurs les plus probables sont ~0~ et ~1~, à égalité.**

5.
   a. On applique la formule de la question 2) c) :

      ```python
      from math import comb

      def proba(n, k):
          return comb(2*n - k, n) / 2**(2*n - k)

      print(round(proba(50, 0), 4))
      ```

      Le programme affiche `0.0796` : **$P(K=0)\approx 0.0796$**. C'est l'une des deux valeurs les plus probables, et pourtant elle est rare.
   b. On additionne les probabilités à partir de ~k=0~, jusqu'à atteindre ~c~ :

      ```python
      def seuil(n, c):
          k = 0
          s = proba(n, 0)
          while s < c:
              k = k + 1
              s = s + proba(n, k)
          return k

      print(seuil(50, 0.5), seuil(50, 0.95))
      ```

      Le programme affiche `6 17`. En affichant aussi les sommes, on trouve $P(K\leqslant 5)\approx 0.4616$ et $P(K\leqslant 6)\approx 0.5295$, puis $P(K\leqslant 16)\approx 0.9370$ et $P(K\leqslant 17)\approx 0.9525$.

      **Un peu plus d'une fois sur deux, il reste au plus ~6~ allumettes dans l'autre boîte ; dans plus de ~95~ % des cas, il en reste au plus ~17~.**
   c. On additionne les produits $k\times P(K=k)$ :

      ```python
      def esperance(n):
          s = 0
          for k in range(n + 1):
              s = s + k * proba(n, k)
          return s

      print(round(esperance(50), 2))
      ```

      Le programme affiche `7.04`. **En moyenne, il reste environ ~7~ allumettes sur ~50~.**
