Quand une grandeur est régulièrement multipliée, elle reste longtemps entre $1\,000$ et $2\,000$, et peu de temps entre $9\,000$ et $10\,000$ : c'est l'origine de la loi de Benford.

1.
   a. Comme $1+\dfrac{1}{d}>1$ et que $\ln$ est strictement croissante, $\ln\left(1+\dfrac{1}{d}\right)>\ln(1)=0$. On divise par $\ln(10)$, qui est strictement positif : **~p(d)>0~**.

      De plus, $1+\dfrac{1}{d}=\dfrac{d+1}{d}$ et $\ln\left(\dfrac{d+1}{d}\right)=\ln(d+1)-\ln(d)$. On divise par $\ln(10)$ : **$p(d)=\log(d+1)-\log(d)$**.
   b. On écrit la somme ~S~ avec cette formule :

      $$\begin{align*} S &= (\log(2)-\log(1))+(\log(3)-\log(2)) \\ &+\ldots+(\log(10)-\log(9)) \end{align*}$$

      Chaque terme de $\log(2)$ à $\log(9)$ apparaît une fois avec le signe « plus » et une fois avec le signe « moins ». Il reste $\log(10)-\log(1)=1-0$. **La somme est égale à ~1~** : on a bien une loi de probabilité.
   c. La calculatrice donne :

      | $d$ | $p(d)$ |
      | --- | --- |
      | $1$ | $0.301$ |
      | $2$ | $0.176$ |
      | $3$ | $0.125$ |
      | $4$ | $0.097$ |
      | $5$ | $0.079$ |
      | $6$ | $0.067$ |
      | $7$ | $0.058$ |
      | $8$ | $0.051$ |
      | $9$ | $0.046$ |

      ```barres
      titre: Loi de Benford
      axes: premier chiffre ; probabilité (en %)
      1 = 30.1 %
      2 = 17.6 %
      3 = 12.5 %
      4 = 9.7 %
      5 = 7.9 %
      6 = 6.7 %
      7 = 5.8 %
      8 = 5.1 %
      9 = 4.6 %
      valeurs: oui
      ```

2.
   a. Pour tout $t\geqslant0$, $C'(t)=1\,000\ln(1.05)\,\mathrm{e}^{t\ln(1.05)}$. Comme ~1.05>1~, $\ln(1.05)>0$, donc $C'(t)>0$ : **la fonction ~C~ est strictement croissante**.

      On divise par $1\,000$, puis on prend le logarithme de deux nombres strictement positifs :

      $$\begin{align*} C(t)=1\,000d &\iff \mathrm{e}^{t\ln(1.05)}=d \\ &\iff t\ln(1.05)=\ln(d) \end{align*}$$

      Comme $\ln(1.05)\ne0$, **c'est équivalent à $t=\dfrac{\ln(d)}{\ln(1.05)}$**.
   b. Le premier chiffre est ~d~ quand $1\,000d\leqslant C(t)<1\,000(d+1)$. Comme ~C~ est strictement croissante, cela dure de $t=\dfrac{\ln(d)}{\ln(1.05)}$ à $t=\dfrac{\ln(d+1)}{\ln(1.05)}$, soit pendant :

      $$\dfrac{\ln(d+1)-\ln(d)}{\ln(1.05)}=\dfrac{\ln\left(1+\frac{1}{d}\right)}{\ln(1.05)}$$

      Pour ~d=1~, on trouve $\dfrac{\ln(2)}{\ln(1.05)}\approx14.2$. Pour ~d=9~, on trouve $\dfrac{\ln(10/9)}{\ln(1.05)}\approx2.2$. **Le premier chiffre est ~1~ pendant environ ~14.2~ ans, et ~9~ pendant environ ~2.2~ ans seulement.**
   c. On prend ~d=10~ dans la question 2) a) : il faut $\dfrac{\ln(10)}{\ln(1.05)}\approx47.2$, soit **environ ~47.2~ ans**. La part du temps où le premier chiffre est ~d~ est :

      $$\dfrac{\ln\left(1+\frac{1}{d}\right)}{\ln(1.05)}\times\dfrac{\ln(1.05)}{\ln(10)}=\dfrac{\ln\left(1+\frac{1}{d}\right)}{\ln(10)}$$

      **C'est bien ~p(d)~.** Le nombre $\ln(1.05)$ a disparu : avec un autre taux d'augmentation, les durées changent, mais **les parts restent les mêmes**. Et de $10\,000$ € à $100\,000$ €, tout recommence.

3.
   a. **Pour ~n=1~**, les puissances d'un seul chiffre sont ~1~, ~2~, ~4~ et ~8~. Seule ~1~ commence par ~1~.

      **Pour $n\geqslant2$**, un nombre a ~n~ chiffres et commence par ~1~ quand il est supérieur ou égal à $10^{n-1}$ et strictement inférieur à $2\times10^{n-1}$. Comme ~2^k~ tend vers $+\infty$ quand ~k~ tend vers $+\infty$, il existe une première puissance de ~2~ supérieure ou égale à $10^{n-1}$. On la note ~2^k~.

      La puissance précédente vérifie $2^{k-1}<10^{n-1}$, donc $2^k<2\times10^{n-1}$. Ainsi ~2^k~ a ~n~ chiffres et commence par ~1~.

      Les puissances plus petites ont moins de ~n~ chiffres. Les suivantes sont au moins égales à $2^{k+1}\geqslant2\times10^{n-1}$ : elles ne conviennent pas non plus. **Il y en a donc une et une seule.**
   b. Pour chaque nombre de chiffres ~n~, de ~1~ à ~301~, il y a une seule puissance de ~2~ qui commence par ~1~ : la première qui a ~n~ chiffres. Elle ne dépasse pas $2^{999}$, qui a ~301~ chiffres. **Il y en a donc ~301~ sur $1\,000$, soit ~30.1~ %.** La loi de Benford prévoit $p(1)\approx0.301$ : l'accord est remarquable.
   c. On enlève le dernier chiffre tant qu'il en reste au moins deux, puis on ajoute ~1~ au compteur du chiffre trouvé :

      ```python
      def premier_chiffre(A):
          while A >= 10:
              A = A // 10
          return A

      compte = [0] * 10
      for k in range(1000):
          d = premier_chiffre(2 ** k)
          compte[d] = compte[d] + 1
      print(compte)
      ```

      Le programme affiche `[0, 301, 176, 125, 97, 79, 69, 56, 52, 45]`. Le premier ~0~ est le compteur du chiffre ~0~, qui n'est jamais le premier. La loi prévoit ~301~, ~176~, ~125~, ~97~, ~79~, ~67~, ~58~, ~51~ et ~46~ : **les écarts ne dépassent pas ~2~**.

4.
   a. La loi de Benford prévoit $1\,000\times p(d)$ montants qui commencent par ~d~ :

      | chiffre | relevé | prévu |
      | --- | --- | --- |
      | $1$ | $120$ | $301$ |
      | $2$ | $95$ | $176$ |
      | $3$ | $100$ | $125$ |
      | $4$ | $90$ | $97$ |
      | $5$ | $175$ | $79$ |
      | $6$ | $160$ | $67$ |
      | $7$ | $140$ | $58$ |
      | $8$ | $65$ | $51$ |
      | $9$ | $55$ | $46$ |

      Les montants qui commencent par ~5~, ~6~ ou ~7~ sont ~475~, au lieu de ~204~ prévus ; ceux qui commencent par ~1~ sont bien trop rares. **Le contrôleur peut soupçonner des montants inventés** : quelqu'un qui invente des nombres ne pense pas à cette loi.

      **Ce n'est pas une preuve, seulement un indice.** Il peut y avoir une autre raison, par exemple un article vendu ~59~ € qui revient souvent. L'écart dit où chercher.
   b. **Non.** Presque tous les adultes mesurent entre ~100~ et ~199~ cm : presque toutes les tailles commencent par ~1~. La loi de Benford concerne des nombres qui s'étalent sur plusieurs puissances de ~10~.
