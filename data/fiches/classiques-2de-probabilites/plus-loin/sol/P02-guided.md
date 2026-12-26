L'idée est de remplacer la probabilité par la cote : chaque mot lu devient alors une simple multiplication.

1.
   a. Parmi les ~400~ indésirables, $400\times0.5=200$ contiennent « gratuit ». Parmi les ~600~ utiles, $600\times0.05=30$ le contiennent.

      | | $G$ | $\overline{G}$ | total |
      | --- | --- | --- | --- |
      | $S$ | $200$ | $200$ | $400$ |
      | $\overline{S}$ | $30$ | $570$ | $600$ |
      | total | $230$ | $770$ | $1000$ |

   b. On choisit un message au hasard : les ~1000~ messages sont équiprobables. Parmi les ~230~ qui contiennent « gratuit », ~200~ sont indésirables. **La probabilité est $P_G(S)=\dfrac{200}{230}=\dfrac{20}{23}\approx0.870$.**

   c. Avant : $\dfrac{400}{600}=\dfrac{2}{3}$. Après : $\dfrac{200}{30}=\dfrac{20}{3}$. **La cote passe de $\dfrac{2}{3}$ à $\dfrac{20}{3}$ : elle a été multipliée par ~10~.** La règle donne le facteur $\dfrac{P_S(G)}{P_{\overline{S}}(G)}=\dfrac{0.5}{0.05}=10$ : c'est bien le même.

2.
   a. $P(S\cap G)=P(S)\times P_S(G)$ et $P(\overline{S}\cap G)=P(\overline{S})\times P_{\overline{S}}(G)$.

   b. Par définition, $P_G(S)=\dfrac{P(S\cap G)}{P(G)}$ et $P_G(\overline{S})=\dfrac{P(\overline{S}\cap G)}{P(G)}$. **Dans le quotient, les deux dénominateurs ~P(G)~ se simplifient.**

   c. On remplace avec la question a) :

      $$\begin{align*} \dfrac{P_G(S)}{P_G(\overline{S})} &= \dfrac{P(S)\times P_S(G)}{P(\overline{S})\times P_{\overline{S}}(G)} \\ &= \dfrac{P(S)}{P(\overline{S})}\times\dfrac{P_S(G)}{P_{\overline{S}}(G)} \end{align*}$$

      **La nouvelle cote est l'ancienne cote, multipliée par le facteur.**

   d. On multiplie $c=\dfrac{p}{1-p}$ par ~1-p~ : ~c(1-p)=p~, donc ~c-cp=p~. On ajoute ~cp~ aux deux membres : $c=p+cp=p(1+c)$. Une cote est positive ou nulle, donc ~1+c~ n'est pas nul. On divise : **$p=\dfrac{c}{1+c}$.**

3.
   a. Le facteur de « urgent » est $\dfrac{0.3}{0.06}=5$. La cote devient $\dfrac{20}{3}\times5=\dfrac{100}{3}$. On en déduit la probabilité :

      $$\begin{align*} p &= \dfrac{100}{3}\div\dfrac{103}{3} \\ &= \dfrac{100}{103} \\ &\approx 0.971 \end{align*}$$

      **Le message est indésirable avec la probabilité $\dfrac{100}{103}$.**

   b. D'après l'hypothèse du filtre, parmi les ~200~ indésirables avec « gratuit », on en attend $200\times0.3=60$ avec « urgent ». Parmi les ~30~ utiles avec « gratuit », on en attend $30\times0.06=1.8$ en moyenne. **On retrouve $\dfrac{60}{60+1.8}=\dfrac{600}{618}=\dfrac{100}{103}$.**

   c. Le facteur de « réunion » est $\dfrac{0.02}{0.2}=\dfrac{1}{10}$. La cote devient $\dfrac{100}{3}\times\dfrac{1}{10}=\dfrac{10}{3}$. **La probabilité redescend à $\dfrac{10}{3}\div\dfrac{13}{3}=\dfrac{10}{13}\approx0.769$.** Un mot fréquent dans les messages utiles fait baisser la cote.

   d. On multiplie $\dfrac{2}{3}$ par les trois facteurs ~10~, ~5~ et $\dfrac{1}{10}$. Un produit ne dépend pas de l'ordre des facteurs. **L'ordre des mots ne change rien.**

4.
   a. On a $p=\dfrac{c}{1+c}$, et ~1+c~ est strictement positif : on peut multiplier par ~1+c~ sans changer le sens de l'inégalité. Chaque ligne équivaut à la suivante.

      $$\begin{align*} \dfrac{c}{1+c} &\geqslant 0.99 \\ c &\geqslant 0.99+0.99c \\ 0.01c &\geqslant 0.99 \\ c &\geqslant 99 \end{align*}$$

      **Dire que $p\geqslant0.99$ revient donc à dire que $c\geqslant99$.**

   b. La cote est $\dfrac{100}{3}\approx33.3$. Elle est plus petite que ~99~ : **ce message ne va pas à la corbeille.**

   c. Le facteur de « cliquez » est $\dfrac{0.2}{0.05}=4$. La cote est $\dfrac{100}{3}\times4=\dfrac{400}{3}\approx133.3$. Elle dépasse ~99~ : **ce message va à la corbeille.** La probabilité est $\dfrac{400}{403}\approx0.993$.

5.
   a. On multiplie la cote par le facteur, puis on utilise $p=\dfrac{c}{1+c}$.

      ```python
      def cote_apres(cote, s, u):
          return cote * s / u

      def proba(cote):
          return cote / (1 + cote)

      c = 400 / 600
      c = cote_apres(c, 0.5, 0.05)
      c = cote_apres(c, 0.3, 0.06)
      print(c, proba(c))
      ```

   b. **C'est le message qui contient « gratuit » et « urgent ».** Le programme affiche environ ~33.33~ et ~0.971~, comme à la question 3) a).

   c. On ajoute la ligne `c = cote_apres(c, 0.2, 0.05)`. Le programme affiche alors environ ~133.33~ et ~0.993~.

6.
   a. Le filtre multiplie deux fois par ~10~ : il trouve $\dfrac{2}{3}\times10\times10=\dfrac{200}{3}$, soit une probabilité $\dfrac{200}{203}\approx0.985$. Mais quand on a lu « gratuit », on sait déjà que « cadeau » est là : ce mot n'apprend rien. La vraie cote est $\dfrac{20}{3}$, soit une probabilité $\dfrac{20}{23}\approx0.870$. **Le filtre compte deux fois la même information.** L'hypothèse naïve est fausse ici : la présence de « gratuit » change la fréquence de « cadeau ».

   b. La fréquence est ~0~ parmi les indésirables et $\dfrac{30}{600}=0.05$ parmi les utiles : le facteur est $\dfrac{0}{0.05}=0$. **La cote devient ~0~, et elle reste nulle quels que soient les autres mots.** Il suffirait d'écrire « facture » dans un message indésirable pour tromper le filtre.

   c. Avec les quatre messages ajoutés, il y a ~402~ indésirables, dont ~1~ avec « facture », et ~602~ utiles, dont ~31~ avec « facture ». Le facteur devient :

      $$\begin{align*} \dfrac{1}{402}\div\dfrac{31}{602} &= \dfrac{602}{402\times31} \\ &= \dfrac{301}{6231} \\ &\approx 0.0483 \end{align*}$$

      La cote est $\dfrac{400}{3}\times\dfrac{301}{6231}\approx6.44$. **La probabilité que le message soit indésirable est environ $\dfrac{6.44}{7.44}\approx0.87$.** Le mot « facture » fait baisser la cote, mais il ne décide plus tout seul.
