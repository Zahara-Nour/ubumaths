On attend la première année de crue : c'est l'attente d'un premier succès. Pour « au moins une crue », on passe par l'évènement contraire, « aucune crue ».

1.
   a. Chaque année est une épreuve à deux issues : c'est une année de crue (succès, de probabilité ~0.01~) ou non. Dans le modèle, cette épreuve est répétée de façon identique et indépendante, et ~X~ est le rang du premier succès. **~X~ suit donc la loi géométrique de paramètre ~0.01~**, notée $\mathcal{G}(0.01)$.
   b. L'espérance est l'inverse du paramètre :

      $$E(X)=\dfrac{1}{0.01}=100$$

      **La première année de crue arrive en moyenne au bout de ~100~ ans : la période de retour est de ~100~ ans.** C'est une moyenne, pas un calendrier.

2.
   a. L'évènement $\{X>n\}$ signifie qu'aucune des ~n~ premières années n'est une année de crue, donc $P(X>n)=0.99^n$. La probabilité d'au moins une année de crue en ~n~ ans est donc $P(X\leqslant n)=1-0.99^n$ :

      $$\begin{align*} P(X\leqslant 10) &= 1-0.99^{10}\approx 0.0956 \\ P(X\leqslant 30) &= 1-0.99^{30}\approx 0.2603 \\ P(X\leqslant 100) &= 1-0.99^{100}\approx 0.6340 \end{align*}$$

      **Pendant un prêt de ~30~ ans, il y a déjà plus d'une chance sur quatre de voir une crue centennale.**

   b. On répète ~100~ fois, de façon identique et indépendante, l'épreuve de la question 1) a), et ~S~ compte les succès. **~S~ suit donc la loi binomiale $\mathcal{B}(100\,;0.01)$.** Ainsi :

      $$\begin{align*} P(S=0) &= 0.99^{100}\approx 0.3660 \\ P(S=1) &= 100\times 0.01\times 0.99^{99} \\ &= 0.99^{99}\approx 0.3697 \end{align*}$$

      On passe à l'évènement contraire :

      $$\begin{align*} P(S\geqslant 2) &= 1-P(S=0)-P(S=1) \\ &\approx 0.2642 \end{align*}$$

   c. **L'affirmation est fausse.** Un siècle a environ ~37~ chances sur ~100~ de compter exactement une année de crue, presque autant de n'en compter aucune, et plus d'une chance sur quatre d'en compter au moins deux. « Centennale » décrit une probabilité de ~0.01~ chaque année, pas un rendez-vous tous les cent ans.

3. On cherche les entiers ~n~ tels que $1-0.99^n>0.9$, c'est-à-dire $0.99^n<0.1$. La fonction logarithme népérien est strictement croissante, donc :

   $$\begin{align*} \ln\left(0.99^n\right) &< \ln(0.1) \\ n\ln(0.99) &< \ln(0.1) \\ n &> \dfrac{\ln(0.1)}{\ln(0.99)} \end{align*}$$

   L'inégalité change de sens, car $\ln(0.99)<0$. Or $\dfrac{\ln(0.1)}{\ln(0.99)}\approx 229.1$. **La probabilité dépasse ~0.9~ à partir de ~230~ ans.** On vérifie : $0.99^{229}\approx 0.1001$ et $0.99^{230}\approx 0.0991$.

4.
   a. On compte ici les années depuis le début des observations : ~X~ est encore le rang de la première année de crue, et on sait que ~X>110~. On cherche la probabilité que ~X~ soit au plus égal à ~120~. Une loi géométrique est sans mémoire :

      $$\begin{align*} P_{X>110}(X\leqslant 120) &= 1-P_{X>110}(X>120) \\ &= 1-P(X>10) \\ &= 1-0.99^{10} \\ &\approx 0.0956 \end{align*}$$

      **La probabilité est d'environ ~0.0956~, comme à la question 2) a).**

   b. Les années sont indépendantes : la crue de l'an dernier ne change pas la probabilité des années suivantes. **La probabilité est encore $1-0.99^{10}\approx 0.0956$.**
   c. **Les deux se trompent : dans ce modèle, le passé ne change rien.** Après ~110~ ans sans crue, le risque de l'année suivante est toujours ~0.01~ : la crue n'est pas « en retard ». Après une crue, il est aussi de ~0.01~ : personne n'est « tranquille pour cent ans ».

5.
   a. Chaque année, l'eau ne passe pas par-dessus la digue avec la probabilité $1-\dfrac{1}{T}$. Les années sont indépendantes, donc le risque en ~50~ ans est :

      $$1-\left(1-\dfrac{1}{T}\right)^{50}$$

      Pour ~T=100~, il vaut $1-0.99^{50}\approx 0.3950$. Pour ~T=1000~, il vaut $1-0.999^{50}\approx 0.0488$. **Une digue prévue pour la crue centennale a près de ~40~ chances sur ~100~ d'être débordée en ~50~ ans.**

   b. On pose $p=\dfrac{1}{T}$. On veut $1-(1-p)^{50}\leqslant 0.05$, c'est-à-dire $(1-p)^{50}\geqslant 0.95$. On prend le logarithme, puis l'exponentielle, qui sont strictement croissantes :

      $$\begin{align*} 50\ln(1-p) &\geqslant \ln(0.95) \\ \ln(1-p) &\geqslant \dfrac{\ln(0.95)}{50} \\ 1-p &\geqslant \exp\left(\dfrac{\ln(0.95)}{50}\right) \\ p &\leqslant 1-\exp\left(\dfrac{\ln(0.95)}{50}\right) \end{align*}$$

      Le membre de droite vaut environ ~0.001025~. Comme $T=\dfrac{1}{p}$, il faut que ~T~ soit au moins égal à l'inverse de ce nombre, soit environ ~975.3~ (calculé sans arrondi intermédiaire).

      **La plus petite période de retour possible est ~976~ ans : il faut une digue prévue pour une crue presque millénale.** C'est cohérent avec la question 5) a) : pour ~T=1000~, le risque est juste en dessous de ~5~ %.

6.
   a. La nouvelle période de retour est $\dfrac{1}{0.02}=50$ ans. Le risque en ~30~ ans devient $1-0.98^{30}\approx 0.4545$, au lieu de ~0.2603~. **La crue « centennale » reviendrait en moyenne tous les ~50~ ans, et le risque pendant un prêt de ~30~ ans approcherait une chance sur deux.**
   b. Le modèle suppose que la probabilité est la même chaque année. Or elle peut changer avec le climat, ou avec les travaux faits sur le fleuve. Il suppose aussi que les années sont indépendantes. Or plusieurs années très humides peuvent se suivre, et un sol déjà gorgé d'eau favorise une nouvelle crue. **Ces deux hypothèses rendent le calcul possible, mais elles sont à vérifier sur des données.**
