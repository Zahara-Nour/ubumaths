On attend la première année de crue : c'est l'attente d'un premier succès. Pour « au moins une crue », on passe par l'évènement contraire, « aucune crue ».

1. Chaque année est une épreuve à deux issues : c'est une année de crue (succès, de probabilité ~0.01~) ou non. Dans le modèle, cette épreuve est répétée de façon identique et indépendante, et ~X~ est le rang du premier succès. **~X~ suit donc la loi géométrique de paramètre ~0.01~, et $E(X)=\dfrac{1}{0.01}=100$** : la période de retour est de ~100~ ans.

   On note ~S~ le nombre d'années de crue en ~100~ ans. ~S~ compte les succès de ~100~ épreuves identiques et indépendantes, donc ~S~ suit la loi binomiale $\mathcal{B}(100\,;0.01)$ :

   $$\begin{align*} P(S=0) &= 0.99^{100}\approx 0.3660 \\ P(S=1) &= 100\times 0.01\times 0.99^{99} \\ &= 0.99^{99}\approx 0.3697 \\ P(S\geqslant 2) &= 1-P(S=0)-P(S=1) \\ &\approx 0.2642 \end{align*}$$

   **La phrase est fausse.** Un siècle a plus d'une chance sur trois de ne voir aucune crue centennale, et plus d'une chance sur quatre d'en compter au moins deux. Les ~100~ ans sont une attente moyenne, pas un calendrier.

2. **Le seuil de ~0.9~.** L'évènement $\{X>n\}$ signifie qu'aucune des ~n~ premières années n'est une année de crue, donc $P(X>n)=0.99^n$. On cherche les entiers ~n~ tels que $1-0.99^n>0.9$, c'est-à-dire $0.99^n<0.1$. Le logarithme népérien est strictement croissant, donc :

   $$\begin{align*} n\ln(0.99) &< \ln(0.1) \\ n &> \dfrac{\ln(0.1)}{\ln(0.99)} \end{align*}$$

   L'inégalité change de sens, car $\ln(0.99)<0$. Ce quotient vaut environ ~229.1~. **La probabilité dépasse ~0.9~ à partir de ~230~ ans.**

   **La ville sans crue depuis ~110~ ans.** On compte les années depuis le début de cette période : on sait que ~X>110~. Une loi géométrique est sans mémoire :

   $$\begin{align*} P_{X>110}(X\leqslant 120) &= 1-P_{X>110}(X>120) \\ &= 1-P(X>10) \\ &= 1-0.99^{10} \\ &\approx 0.0956 \end{align*}$$

   Si la dernière crue datait de l'an dernier, la réponse serait la même, car les années sont indépendantes. **Dans les deux cas, la probabilité est d'environ ~0.0956~** : la crue n'est jamais « en retard », et on n'est jamais « tranquille pour cent ans ».

3. On pose $p=\dfrac{1}{T}$. La probabilité que l'eau ne passe jamais par-dessus la digue en ~50~ ans est $(1-p)^{50}$. On veut $1-(1-p)^{50}\leqslant 0.05$, c'est-à-dire $(1-p)^{50}\geqslant 0.95$. On prend le logarithme, puis l'exponentielle, qui sont strictement croissantes :

   $$\begin{align*} 50\ln(1-p) &\geqslant \ln(0.95) \\ 1-p &\geqslant \exp\left(\dfrac{\ln(0.95)}{50}\right) \\ p &\leqslant 1-\exp\left(\dfrac{\ln(0.95)}{50}\right) \end{align*}$$

   Le membre de droite vaut environ ~0.001025~. Il faut donc que ~T~ soit au moins égal à l'inverse de ce nombre, soit environ ~975.3~ (calculé sans arrondi intermédiaire). **La plus petite période de retour possible est ~976~ ans : il faut une digue prévue pour une crue presque millénale.**

   Deux hypothèses à discuter : la probabilité est la même chaque année, alors qu'elle peut changer avec le climat ou avec les travaux faits sur le fleuve ; les années sont indépendantes, alors que plusieurs années très humides peuvent se suivre.

4. Chaque année, cette crue ne se produit pas avec la probabilité $1-\dfrac{1}{T}$. **La probabilité cherchée est donc :**

   $$1-\left(1-\dfrac{1}{T}\right)^T$$

   | $T$ | $10$ | $50$ | $100$ | $1000$ |
   | --- | --- | --- | --- | --- |
   | probabilité | $0.6513$ | $0.6358$ | $0.6340$ | $0.6323$ |

   Ces valeurs diminuent très peu. **On peut conjecturer que cette probabilité reste toujours supérieure à ~0.63~, quelle que soit la période de retour.** Pendant une durée égale à sa période de retour, une crue a donc un peu moins de deux chances sur trois de se produire. C'est une conjecture : quatre calculs ne prouvent pas le cas général.
