En 1903, le Russe Constantin Tsiolkovski publie la formule qui donne la vitesse gagnée par une fusée. On l'utilise ici avec des données simplifiées.

Une fusée est au repos dans l'espace, loin de tout astre. Sa masse est $m_0$. Elle brûle un carburant, le **propergol**, et éjecte les gaz obtenus à la vitesse ~w~, mesurée par rapport à elle. Quand sa masse n'est plus que ~m~, elle a gagné la vitesse $v=w\ln\left(\dfrac{m_0}{m}\right)$. Les masses sont en tonnes et les vitesses en kilomètres par seconde (km/s). La pesanteur et le frottement de l'air sont négligés.

On note $m_1$ la masse de la fusée à l'arrêt des moteurs, quand tout le propergol est brûlé, et $R=\dfrac{m_0}{m_1}$. La vitesse finale est donc $v=w\ln(R)$.

Sauf indication contraire, on prend ~w=3~ km/s.

1. La formule.
   a. Calculer la vitesse finale, à ~0.01~ km/s près, pour ~R=2~, ~R=4~ et ~R=8~. Que gagne-t-on chaque fois que l'on double ~R~ ?
   b. La fusée peut-elle aller plus vite que les gaz qu'elle éjecte, c'est-à-dire avoir $v>w$ ? À quelle condition sur ~R~ ?
   c. On prend $m_0=100$ tonnes. La vitesse gagnée est alors une fonction de la masse restante : $v(m)=3\ln\left(\dfrac{100}{m}\right)$, pour ~m~ dans $]0\,;100]$. Calculer $v'(m)$, puis $v'(100)$ et $v'(10)$. À quel moment brûler une tonne de propergol est-il le plus efficace ?
2. Aller en orbite. Pour placer une charge en orbite basse autour de la Terre, on compte que la fusée doit fournir ~9.4~ km/s. Ce nombre tient compte de la pesanteur et de l'air : on peut donc garder la formule.
   a. Quel rapport ~R~ faut-il, au centième près ?
   b. Montrer que la part du propergol dans la masse au départ est $1-\dfrac{1}{R}$. La calculer, en pourcentage, à ~0.1~ % près.
   c. Par combien faut-il multiplier ~R~ pour obtenir ~1~ km/s de plus ?
   d. En brûlant de l'hydrogène, on peut atteindre ~w=4.4~ km/s. Que deviennent ~R~ et la part du propergol ?
3. Un seul étage suffit-il ? Il faut aussi des réservoirs et des moteurs : c'est la **structure**. On suppose qu'il faut ~1~ tonne de structure pour ~9~ tonnes de propergol. La fusée emporte une **charge utile**, l'objet à mettre en orbite, de masse ~c>0~. On note ~s>0~ la masse de la structure.
   a. Exprimer $m_0$ et $m_1$ en fonction de ~c~ et ~s~. En déduire que $R(s)=\dfrac{c+10s}{c+s}$, puis que $R(s)=10-\dfrac{9c}{c+s}$.
   b. La charge ~c~ est fixée. Étudier les variations de ~R~ sur $]0\,;+\infty[$ et sa limite en $+\infty$. Montrer que $R(s)<10$.
   c. Peut-on atteindre ~9.4~ km/s avec ~w=3~, en construisant une fusée très grosse ?
   d. Avec un seul étage, quelle vitesse d'éjection ~w~ faut-il dépasser pour atteindre ~9.4~ km/s ?
4. Deux étages. On reprend ~w=3~. Quand le premier étage a brûlé tout son propergol, on le largue ; le second s'allume alors. Les vitesses gagnées s'ajoutent. On note $R_1$ et $R_2$ les rapports des deux étages : pour chacun, c'est le quotient de la masse totale à l'allumage par la masse totale à l'arrêt de ses moteurs, juste avant le largage. Chaque étage a ~1~ tonne de structure pour ~9~ tonnes de propergol.
   a. Un étage doit pousser une charge ~c~ avec un rapport ~R~, où ~1<R<10~. À l'aide de la question 3) a), montrer que $s=\dfrac{(R-1)c}{10-R}$, puis que la masse à l'allumage est $\dfrac{9R}{10-R}\times c$.
   b. Montrer que la vitesse finale est $3\ln(R_1R_2)$. On choisit $R_1=R_2$. Quelle valeur faut-il leur donner pour atteindre ~9.4~ km/s ? La charge du premier étage est le second étage avec sa propre charge. Quelle est la masse au départ, à la tonne près, pour mettre ~10~ tonnes en orbite ? Quelle part de cette masse la charge utile représente-t-elle ?
   c. Refaire le calcul de la masse au départ avec trois étages de même rapport, puis avec quatre. Que constate-t-on ?
5. Pourquoi partager également ? On garde deux étages et l'objectif de ~9.4~ km/s. On pose $k=\dfrac{9.4}{3}$ et $R_1=\mathrm{e}^x$.
   a. Montrer que $R_2=\mathrm{e}^{k-x}$. Les deux rapports doivent être inférieurs à ~10~ : montrer que ~x~ est dans l'intervalle $I=\left]k-\ln(10)\,;\ln(10)\right[$.
   b. Soit ~g~ la fonction définie sur $]-\infty\,;\ln(10)[$ par $g(x)=\ln\left(\dfrac{9\mathrm{e}^x}{10-\mathrm{e}^x}\right)$. Montrer que $g(x)=\ln(9)+x-\ln(10-\mathrm{e}^x)$, puis que $g'(x)=\dfrac{10}{10-\mathrm{e}^x}$. Montrer que ~g'~ est strictement croissante.
   c. Pour ~x~ dans ~I~, on pose $h(x)=g(x)+g(k-x)$. Que représente $\mathrm{e}^{h(x)}$ pour la fusée ? Étudier les variations de ~h~. Conclure.
   d. Contrôler ce résultat en calculant la masse au départ, pour ~10~ tonnes en orbite, quand $R_1=3$.
