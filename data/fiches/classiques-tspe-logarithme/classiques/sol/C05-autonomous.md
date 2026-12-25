Le logarithme change le quotient $\dfrac{d+1}{d}$ en différence : la somme des probabilités se simplifie, et les durées se calculent.

1. Pour ~d~ de ~1~ à ~9~, $1+\dfrac{1}{d}>1$. La fonction $\ln$ est strictement croissante, donc $\ln\left(1+\dfrac{1}{d}\right)>\ln(1)=0$. Comme $\ln(10)>0$, on a ~p(d)>0~.

   De plus, $\ln\left(\dfrac{d+1}{d}\right)=\ln(d+1)-\ln(d)$, donc $p(d)=\log(d+1)-\log(d)$. La somme ~S~ des neuf probabilités est :

   $$\begin{align*} S &= (\log(2)-\log(1))+(\log(3)-\log(2)) \\ &+\ldots+(\log(10)-\log(9)) \end{align*}$$

   Les termes de $\log(2)$ à $\log(9)$ s'annulent deux à deux. Il reste $\log(10)-\log(1)=1$. **Les neuf nombres sont positifs et leur somme est ~1~ : c'est une loi de probabilité.** On trouve **$p(1)\approx0.301$ et $p(9)\approx0.046$**.

2. On a $C'(t)=1\,000\ln(1.05)\,\mathrm{e}^{t\ln(1.05)}$ et $\ln(1.05)>0$, car ~1.05>1~. Donc $C'(t)>0$ : la fonction ~C~ est strictement croissante. Pour ~d~ entier de ~1~ à ~10~ :

   $$\begin{align*} C(t)=1\,000d &\iff t\ln(1.05)=\ln(d) \\ &\iff t=\dfrac{\ln(d)}{\ln(1.05)} \end{align*}$$

   Le premier chiffre est ~d~ quand $1\,000d\leqslant C(t)<1\,000(d+1)$. Cela dure donc :

   $$\dfrac{\ln(d+1)-\ln(d)}{\ln(1.05)}=\dfrac{\ln\left(1+\frac{1}{d}\right)}{\ln(1.05)}$$

   La durée totale est l'instant où $C(t)=10\,000$, c'est-à-dire $\dfrac{\ln(10)}{\ln(1.05)}\approx47.2$ ans. La part du temps est le quotient des deux durées :

   $$\dfrac{\ln\left(1+\frac{1}{d}\right)}{\ln(1.05)}\times\dfrac{\ln(1.05)}{\ln(10)}=\dfrac{\ln\left(1+\frac{1}{d}\right)}{\ln(10)}$$

   **C'est ~p(d)~.** Le nombre $\ln(1.05)$ a disparu : **le taux n'a pas d'importance**, pourvu que le capital augmente toujours au même rythme. Par exemple, le premier chiffre est ~1~ pendant environ ~14.2~ ans, et ~9~ pendant environ ~2.2~ ans.

3.
   a. **Pour ~n=1~**, les puissances d'un seul chiffre sont ~1~, ~2~, ~4~ et ~8~. Seule ~1~ commence par ~1~.

      **Pour $n\geqslant2$**, on cherche les puissances supérieures ou égales à $10^{n-1}$ et strictement inférieures à $2\times10^{n-1}$. Comme ~2^k~ tend vers $+\infty$ quand ~k~ tend vers $+\infty$, il existe une première puissance de ~2~ supérieure ou égale à $10^{n-1}$. On la note ~2^k~.

      La précédente vérifie $2^{k-1}<10^{n-1}$, donc $2^k<2\times10^{n-1}$ : ~2^k~ convient. La suivante vérifie $2^{k+1}\geqslant2\times10^{n-1}$ : elle ne convient pas, ni celles d'après. Celles d'avant sont trop petites. **Il y en a donc une et une seule.**
   b. Pour chaque ~n~ de ~1~ à ~301~, la puissance trouvée est la première qui a ~n~ chiffres : elle ne dépasse pas $2^{999}$, qui a ~301~ chiffres. **Il y a donc ~301~ puissances qui commencent par ~1~, soit ~30.1~ %.** C'est presque exactement $p(1)\approx0.301$.
