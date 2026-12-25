Les valeurs éloignées de l'espérance pèsent lourd dans la variance, car leur écart est élevé au carré. Si la variance est petite, ces valeurs ne peuvent donc pas être très probables.

1.
   a. Les six numéros ont la même probabilité, $\dfrac{1}{6}$ :

      $$\mu=\dfrac{1+2+3+4+5+6}{6}=\dfrac{21}{6}=3.5$$

      Avec la formule de König-Huygens, $V(X)=E(X^2)-\mu^2$ :

      $$\begin{align*} E(X^2) &= \dfrac{1+4+9+16+25+36}{6}=\dfrac{91}{6} \\ V(X) &= \dfrac{91}{6}-\dfrac{49}{4} \\ &= \dfrac{182-147}{12}=\dfrac{35}{12} \end{align*}$$

   b. Les numéros cherchés sont inférieurs ou égaux à ~3.5-2=1.5~, ou supérieurs ou égaux à ~3.5+2=5.5~ : ce sont **~1~ et ~6~**. Donc :

      $$P(|X-3.5|\geqslant2)=\dfrac{2}{6}=\dfrac{1}{3}\approx0.333$$

   c. $\dfrac{V(X)}{\delta^2}=\dfrac{35}{12}\times\dfrac{1}{4}=\dfrac{35}{48}\approx0.729$. Comme $\dfrac{1}{3}=\dfrac{16}{48}\leqslant\dfrac{35}{48}$, **l'inégalité est bien vérifiée**, mais la probabilité exacte est nettement plus petite.

2.
   a. On garde les termes des numéros ~1~ et ~6~, tous deux à la distance ~2.5~ de ~3.5~ :

      $$S=\dfrac{1}{6}\times2.5^2+\dfrac{1}{6}\times2.5^2=\dfrac{12.5}{6}=\dfrac{25}{12}$$

   b. Chaque terme $p_i(x_i-\mu)^2$ est positif ou nul, car c'est le produit d'une probabilité et d'un carré. En retirant des termes positifs ou nuls d'une somme, on ne peut pas l'augmenter, donc $S\leqslant V(X)$.

   c. La valeur $x_i$ est à une distance au moins $\delta$ de $\mu$ : $|x_i-\mu|\geqslant\delta$. Ces deux nombres sont positifs, et la fonction carré est croissante sur les nombres positifs, donc $(x_i-\mu)^2\geqslant\delta^2$. On multiplie par $p_i$, qui est positif ou nul : $p_i(x_i-\mu)^2\geqslant p_i\delta^2$.

   d. L'événement $|X-\mu|\geqslant\delta$ est réalisé exactement quand ~X~ prend l'une des valeurs gardées. La somme des $p_i$ gardés est donc $P(|X-\mu|\geqslant\delta)$.

      On additionne les inégalités de la question 2) c) pour toutes les valeurs gardées. À gauche, on obtient ~S~. À droite, on met $\delta^2$ en facteur, et il reste la somme des $p_i$ gardés :

      $$S\geqslant\delta^2\,P(|X-\mu|\geqslant\delta)$$

      Si aucune valeur n'est gardée, les deux membres sont nuls et l'inégalité reste vraie.

   e. D'après les questions 2) b) et 2) d), $\delta^2\,P(|X-\mu|\geqslant\delta)\leqslant S\leqslant V(X)$. On divise par $\delta^2$, qui est strictement positif :

      $$P(|X-\mu|\geqslant\delta)\leqslant\dfrac{V(X)}{\delta^2}$$

      **L'inégalité de Bienaymé-Tchebychev est démontrée**, sans rien supposer sur la loi de ~X~.

3.
   a. $\delta=k\sigma$ est strictement positif et $V(X)=\sigma^2$ :

      $$P(|X-\mu|\geqslant k\sigma)\leqslant\dfrac{\sigma^2}{k^2\sigma^2}=\dfrac{1}{k^2}$$

   b. Avec ~k=2~, la probabilité d'être à une distance au moins $2\sigma$ de l'espérance est au plus $\dfrac{1}{4}$. L'événement contraire est « être à une distance strictement inférieure à $2\sigma$ », donc :

      $$P(|X-\mu|<2\sigma)\geqslant1-\dfrac{1}{4}=0.75$$

   c. On calcule :

      $$\begin{align*} E(Z) &= -\dfrac{1}{8}+0+\dfrac{1}{8}=0 \\ V(Z) &= \dfrac{1}{8}\times(-1)^2+\dfrac{1}{8}\times1^2=\dfrac{1}{4} \end{align*}$$

      Pour $\delta=1$, le membre de gauche est la probabilité que ~Z~ vaille ~-1~ ou ~1~, soit $\dfrac{1}{8}+\dfrac{1}{8}=\dfrac{1}{4}$. Le membre de droite est $\dfrac{V(Z)}{1^2}=\dfrac{1}{4}$. **Les deux membres sont égaux** : on ne peut pas trouver de borne plus petite que $\dfrac{V(X)}{\delta^2}$ qui soit valable pour toutes les variables aléatoires.

4.
   a. L'événement contraire de ~490<M<510~ est « $M\leqslant490$ ou $M\geqslant510$ », c'est-à-dire « ~M~ est à une distance au moins ~10~ de ~500~ ». Il s'écrit $|M-500|\geqslant10$.

   b. La variance est $V(M)=4^2=16$. On applique l'inégalité avec $\delta=10$ :

      $$P(|M-500|\geqslant10)\leqslant\dfrac{16}{10^2}=0.16$$

      On passe à l'événement contraire :

      $$P(490<M<510)\geqslant1-0.16=0.84$$

      **Au moins ~84~ % des paquets ont une masse strictement comprise entre ~490~ g et ~510~ g**, quelle que soit la loi de ~M~.

5.
   a. Pour ~n=2~, les quatre issues PP, PF, FP et FF ont chacune la probabilité $\dfrac{1}{4}$ (lancers indépendants, pièce équilibrée). La loi de la fréquence ~F~ des piles est :

      | valeur de $F$ | $0$ | $\dfrac{1}{2}$ | $1$ |
      | --- | --- | --- | --- |
      | probabilité | $\dfrac{1}{4}$ | $\dfrac{1}{2}$ | $\dfrac{1}{4}$ |

      $$\begin{align*} E(F) &= \dfrac{1}{2}\times\dfrac{1}{2}+1\times\dfrac{1}{4}=\dfrac{1}{2} \\ V(F) &= \dfrac{1}{4}\times\left(\dfrac{1}{2}\right)^2+\dfrac{1}{4}\times\left(\dfrac{1}{2}\right)^2=\dfrac{1}{8} \end{align*}$$

      Comme $\dfrac{1}{4\times2}=\dfrac{1}{8}$, les deux formules sont bien vérifiées.

   b. On applique l'inégalité à ~F~ avec $\delta=0.1$, donc $\delta^2=0.01$ :

      $$\begin{align*} P\left(\left|F-\dfrac{1}{2}\right|\geqslant0.1\right) &\leqslant \dfrac{1}{4n}\times\dfrac{1}{0.01} \\ &\leqslant \dfrac{25}{n} \end{align*}$$

   c. On veut $\dfrac{25}{n}\leqslant0.05$, c'est-à-dire $n\geqslant\dfrac{25}{0.05}=500$. **À partir de ~500~ lancers**, la fréquence des piles est strictement comprise entre ~0.4~ et ~0.6~ avec une probabilité d'au moins ~0.95~.

      Quand ~n~ augmente encore, $\dfrac{25}{n}$ se rapproche de ~0~ : il devient de moins en moins probable que la fréquence soit loin de $\dfrac{1}{2}$.

   d. Pour ~n=100~, l'inégalité donne $\dfrac{25}{100}=0.25$, plus de ~4~ fois la probabilité exacte, environ ~0.057~. **L'inégalité est sûre mais grossière.** Son avantage : elle est vraie pour toutes les lois, et il suffit de connaître l'espérance et la variance. Son défaut : la borne est souvent bien plus grande que la probabilité exacte.
