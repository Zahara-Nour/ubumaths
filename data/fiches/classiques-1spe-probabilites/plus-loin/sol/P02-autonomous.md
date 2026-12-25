Les valeurs éloignées de l'espérance pèsent lourd dans la variance, car leur écart est élevé au carré. Si la variance est petite, ces valeurs ne peuvent donc pas être très probables.

1. Les six numéros ont la même probabilité, $\dfrac{1}{6}$. On utilise la formule de König-Huygens, $V(X)=E(X^2)-\mu^2$ :

   $$\begin{align*} \mu &= \dfrac{1+2+3+4+5+6}{6}=\dfrac{21}{6}=3.5 \\ E(X^2) &= \dfrac{1+4+9+16+25+36}{6}=\dfrac{91}{6} \\ V(X) &= \dfrac{91}{6}-\dfrac{49}{4}=\dfrac{35}{12} \end{align*}$$

   Les numéros à une distance au moins ~2~ de ~3.5~ sont inférieurs ou égaux à ~1.5~ ou supérieurs ou égaux à ~5.5~ : ce sont ~1~ et ~6~. La probabilité exacte est donc $\dfrac{2}{6}=\dfrac{1}{3}\approx0.333$.

   L'inégalité donne $\dfrac{35}{12}\times\dfrac{1}{4}=\dfrac{35}{48}\approx0.729$. **Elle est bien vérifiée**, mais la probabilité exacte est nettement plus petite.

2. On note ~S~ la somme des termes gardés, ceux pour lesquels $|x_i-\mu|\geqslant\delta$.

   **On compare ~S~ et ~V(X)~.** Chaque terme $p_i(x_i-\mu)^2$ est positif ou nul. En retirant des termes positifs ou nuls d'une somme, on ne peut pas l'augmenter, donc $S\leqslant V(X)$.

   **On compare chaque terme gardé à $p_i\delta^2$.** On a $|x_i-\mu|\geqslant\delta>0$, et la fonction carré est croissante sur les nombres positifs, donc $(x_i-\mu)^2\geqslant\delta^2$. Comme $p_i$ est positif ou nul, $p_i(x_i-\mu)^2\geqslant p_i\delta^2$.

   **On additionne ces inégalités.** L'événement $|X-\mu|\geqslant\delta$ est réalisé exactement quand ~X~ prend l'une des valeurs gardées : la somme des $p_i$ gardés est donc sa probabilité. On met $\delta^2$ en facteur :

   $$S\geqslant\delta^2\,P(|X-\mu|\geqslant\delta)$$

   (Si aucune valeur n'est gardée, les deux membres sont nuls.)

   **Conclusion.** On a $\delta^2\,P(|X-\mu|\geqslant\delta)\leqslant S\leqslant V(X)$. On divise par $\delta^2$, qui est strictement positif :

   $$P(|X-\mu|\geqslant\delta)\leqslant\dfrac{V(X)}{\delta^2}$$

3. On prend $\delta=2\sigma$, qui est strictement positif. Comme $V(X)=\sigma^2$ :

   $$P(|X-\mu|\geqslant2\sigma)\leqslant\dfrac{\sigma^2}{4\sigma^2}=\dfrac{1}{4}$$

   On passe à l'événement contraire :

   $$P(|X-\mu|<2\sigma)\geqslant1-\dfrac{1}{4}=0.75$$

   **Étude de ~Z~.**

   $$\begin{align*} E(Z) &= -\dfrac{1}{8}+0+\dfrac{1}{8}=0 \\ V(Z) &= \dfrac{1}{8}\times(-1)^2+\dfrac{1}{8}\times1^2=\dfrac{1}{4} \end{align*}$$

   Pour $\delta=1$, le membre de gauche est la probabilité que ~Z~ vaille ~-1~ ou ~1~, soit $\dfrac{1}{4}$. Le membre de droite est aussi $\dfrac{1}{4}$. **Les deux membres sont égaux** : on ne peut pas trouver de borne plus petite que $\dfrac{V(X)}{\delta^2}$ qui soit valable pour toutes les variables aléatoires.

4.
   a. L'événement contraire de ~490<M<510~ est « ~M~ est à une distance au moins ~10~ de ~500~ ». La variance est $V(M)=4^2=16$, et on prend $\delta=10$ :

      $$P(|M-500|\geqslant10)\leqslant\dfrac{16}{10^2}=0.16$$

      Donc $P(490<M<510)\geqslant1-0.16=0.84$ : **au moins ~84~ % des paquets** ont une masse strictement comprise entre ~490~ g et ~510~ g.

   b. **Vérification pour ~n=2~.** Les lancers sont indépendants et la pièce est équilibrée : ~F~ vaut ~0~, $\dfrac{1}{2}$ et ~1~ avec les probabilités $\dfrac{1}{4}$, $\dfrac{1}{2}$ et $\dfrac{1}{4}$.

      $$\begin{align*} E(F) &= \dfrac{1}{2}\times\dfrac{1}{2}+1\times\dfrac{1}{4}=\dfrac{1}{2} \\ V(F) &= \dfrac{1}{4}\times\left(\dfrac{1}{2}\right)^2+\dfrac{1}{4}\times\left(\dfrac{1}{2}\right)^2=\dfrac{1}{8} \end{align*}$$

      On a bien $\dfrac{1}{8}=\dfrac{1}{4\times2}$.

      **Nombre de lancers.** Avec $\delta=0.1$, donc $\delta^2=0.01$ :

      $$\begin{align*} P\left(\left|F-\dfrac{1}{2}\right|\geqslant0.1\right) &\leqslant \dfrac{1}{4n}\times\dfrac{1}{0.01} \\ &\leqslant \dfrac{25}{n} \end{align*}$$

      On veut $\dfrac{25}{n}\leqslant0.05$, c'est-à-dire $n\geqslant500$. **L'inégalité donne cette garantie à partir de ~500~ lancers.**

      **Commentaire.** Pour ~n=100~, l'inégalité donne ~0.25~, plus de ~4~ fois la probabilité exacte. Elle est sûre mais grossière : elle est vraie pour toutes les lois, et le prix à payer est une borne souvent bien trop grande.
