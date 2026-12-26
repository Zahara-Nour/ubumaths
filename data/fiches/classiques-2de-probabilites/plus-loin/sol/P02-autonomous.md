L'idée est de remplacer la probabilité par la cote : chaque mot lu devient alors une simple multiplication.

1.
   a. On écrit de deux façons la probabilité que le message soit indésirable et contienne « gratuit » :

      $$\begin{align*} P(S\cap G) &= P(G)\times P_G(S) \\ P(S\cap G) &= P(S)\times P_S(G) \end{align*}$$

      Donc $P_G(S)=\dfrac{P(S)\times P_S(G)}{P(G)}$. De même, $P_G(\overline{S})=\dfrac{P(\overline{S})\times P_{\overline{S}}(G)}{P(G)}$. Dans le quotient, les deux dénominateurs ~P(G)~ se simplifient :

      $$\begin{align*} \dfrac{P_G(S)}{P_G(\overline{S})} &= \dfrac{P(S)\times P_S(G)}{P(\overline{S})\times P_{\overline{S}}(G)} \\ &= \dfrac{P(S)}{P(\overline{S})}\times\dfrac{P_S(G)}{P_{\overline{S}}(G)} \end{align*}$$

      **La nouvelle cote est l'ancienne cote, multipliée par le facteur.**

   b. On multiplie $c=\dfrac{p}{1-p}$ par ~1-p~ : ~c-cp=p~. Donc $c=p+cp=p(1+c)$. Une cote est positive ou nulle, donc ~1+c~ n'est pas nul. On divise : **$p=\dfrac{c}{1+c}$.**

2.
   a. *Avec la règle.* La cote de départ est $\dfrac{400}{600}=\dfrac{2}{3}$. Le facteur de « gratuit » est $\dfrac{0.5}{0.05}=10$. La cote devient $\dfrac{2}{3}\times10=\dfrac{20}{3}$, et la probabilité est $\dfrac{20}{3}\div\dfrac{23}{3}=\dfrac{20}{23}$.

      *Avec les effectifs.* « Gratuit » est dans $400\times0.5=200$ indésirables et dans $600\times0.05=30$ utiles. Les messages sont équiprobables, donc $P_G(S)=\dfrac{200}{230}=\dfrac{20}{23}$.

      **La probabilité est $\dfrac{20}{23}\approx0.870$.**

   b. *Avec la règle.* Le facteur de « urgent » est $\dfrac{0.3}{0.06}=5$. La cote devient $\dfrac{20}{3}\times5=\dfrac{100}{3}$, et la probabilité est $\dfrac{100}{3}\div\dfrac{103}{3}=\dfrac{100}{103}$.

      *Avec les effectifs.* D'après l'hypothèse du filtre, on attend $200\times0.3=60$ indésirables et $30\times0.06=1.8$ message utile avec les deux mots, en moyenne. On retrouve $\dfrac{60}{60+1.8}=\dfrac{600}{618}=\dfrac{100}{103}$.

      **La probabilité est $\dfrac{100}{103}\approx0.971$.**

   c. Le facteur de « réunion » est $\dfrac{0.02}{0.2}=\dfrac{1}{10}$. La cote devient $\dfrac{100}{3}\times\dfrac{1}{10}=\dfrac{10}{3}$. **La probabilité redescend à $\dfrac{10}{3}\div\dfrac{13}{3}=\dfrac{10}{13}\approx0.769$.** On a multiplié $\dfrac{2}{3}$ par ~10~, par ~5~ et par $\dfrac{1}{10}$. Un produit ne dépend pas de l'ordre des facteurs : **l'ordre des mots ne change rien.**

3.
   a. On a $p=\dfrac{c}{1+c}$, et ~1+c~ est strictement positif : on peut multiplier par ~1+c~ sans changer le sens de l'inégalité. Chaque ligne équivaut à la suivante.

      $$\begin{align*} \dfrac{c}{1+c} &\geqslant 0.99 \\ c &\geqslant 0.99+0.99c \\ 0.01c &\geqslant 0.99 \\ c &\geqslant 99 \end{align*}$$

      **Le message va à la corbeille quand sa cote est supérieure ou égale à ~99~.**

      Avec « gratuit » et « urgent », la cote est $\dfrac{100}{3}\approx33.3$ : **le message ne va pas à la corbeille.** Le facteur de « cliquez » est $\dfrac{0.2}{0.05}=4$. Avec les trois mots, la cote est $\dfrac{100}{3}\times4=\dfrac{400}{3}\approx133.3$ : **le message va à la corbeille.** Sa probabilité est $\dfrac{400}{403}\approx0.993$.

   b. On multiplie la cote par le facteur, puis on utilise $p=\dfrac{c}{1+c}$.

      ```python
      def cote_apres(cote, s, u):
          return cote * s / u

      def proba(cote):
          return cote / (1 + cote)

      c = 400 / 600
      c = cote_apres(c, 0.5, 0.05)
      c = cote_apres(c, 0.3, 0.06)
      print(c, proba(c))
      c = cote_apres(c, 0.2, 0.05)
      print(c, proba(c))
      ```

      **Le programme affiche environ ~33.33~ et ~0.971~, puis ~133.33~ et ~0.993~** : ce sont les résultats de la question a).

4.
   a. Le filtre multiplie deux fois par ~10~. Il trouve la cote $\dfrac{2}{3}\times10\times10=\dfrac{200}{3}$, donc la probabilité $\dfrac{200}{203}\approx0.985$. Mais quand on a lu « gratuit », on sait déjà que « cadeau » est là : ce mot n'apprend rien. La vraie probabilité est $\dfrac{20}{23}\approx0.870$. **Le filtre compte deux fois la même information, et il exagère.** L'hypothèse naïve est fausse ici : la présence de « gratuit » change la fréquence de « cadeau ».

   b. La fréquence de « facture » est ~0~ parmi les indésirables et $\dfrac{30}{600}=0.05$ parmi les utiles : le facteur est $\dfrac{0}{0.05}=0$. **La cote et la probabilité deviennent ~0~, et elles le restent quels que soient les autres mots.** Il suffirait d'écrire « facture » dans un message indésirable pour tromper le filtre.

   c. Avec les quatre messages ajoutés, il y a ~402~ indésirables, dont ~1~ avec « facture », et ~602~ utiles, dont ~31~ avec « facture ». Le facteur devient :

      $$\begin{align*} \dfrac{1}{402}\div\dfrac{31}{602} &= \dfrac{602}{402\times31} \\ &= \dfrac{301}{6231} \\ &\approx 0.0483 \end{align*}$$

      D'après la question 3) a), la cote avec les trois autres mots est $\dfrac{400}{3}$. Elle devient $\dfrac{400}{3}\times\dfrac{301}{6231}\approx6.44$. **La probabilité que le message soit indésirable est environ $\dfrac{6.44}{7.44}\approx0.87$.** Le mot « facture » fait baisser la cote, mais il ne décide plus tout seul.
