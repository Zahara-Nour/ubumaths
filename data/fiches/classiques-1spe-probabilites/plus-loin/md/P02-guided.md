La variance mesure la dispersion d'une variable aléatoire autour de son espérance. Que dit-elle de la probabilité d'être loin de l'espérance ? Irénée-Jules Bienaymé et Pafnouti Tchebychev, deux mathématiciens du 19e siècle, ont donné une réponse valable pour toutes les variables aléatoires.

Sources : I.-J. Bienaymé, Comptes rendus de l'Académie des sciences, 1853 ; P. Tchebychev, « Des valeurs moyennes », Journal de mathématiques pures et appliquées, 1867.

Soit ~X~ une variable aléatoire qui prend un nombre fini de valeurs, d'espérance $\mu$ et de variance ~V(X)~. Soit $\delta$ un nombre strictement positif.

**L'événement étudié.** On s'intéresse à l'événement « ~X~ est à une distance au moins $\delta$ de $\mu$ », c'est-à-dire « $X\leqslant\mu-\delta$ ou $X\geqslant\mu+\delta$ ». La distance entre les nombres ~X~ et $\mu$ est la valeur absolue de leur différence, $|X-\mu|$. L'événement s'écrit donc $|X-\mu|\geqslant\delta$.

**L'inégalité de Bienaymé-Tchebychev.** Pour tout $\delta>0$ :

$$P(|X-\mu|\geqslant\delta)\leqslant\dfrac{V(X)}{\delta^2}$$

*Exemple.* Si $\mu=10$ et ~V(X)=4~, on prend $\delta=5$. L'événement est « $X\leqslant5$ ou $X\geqslant15$ », et sa probabilité est au plus $\dfrac{4}{5^2}=0.16$. Il n'est pas nécessaire de connaître la loi de ~X~.

1. Entraînement. On lance un dé équilibré à six faces et on note ~X~ le numéro obtenu.
   a. Démontrer que $\mu=3.5$ et que $V(X)=\dfrac{35}{12}$.
   b. On prend $\delta=2$. Quels numéros sont à une distance au moins ~2~ de ~3.5~ ? En déduire la valeur exacte de $P(|X-3.5|\geqslant2)$.
   c. Calculer le nombre $\dfrac{V(X)}{\delta^2}$ donné par l'inégalité. Est-elle bien vérifiée ?
2. La démonstration. On revient au cas général : ~X~ prend les valeurs $x_1$, $x_2$, …, $x_r$ avec les probabilités $p_1$, $p_2$, …, $p_r$. Par définition :

   $$V(X)=p_1(x_1-\mu)^2+\ldots+p_r(x_r-\mu)^2$$

   Dans cette somme, on ne garde que les termes pour lesquels la valeur $x_i$ est à une distance au moins $\delta$ de $\mu$. On note ~S~ la somme des termes gardés (~S=0~ s'il n'y en a aucun).

   a. Pour le dé et $\delta=2$, quels termes garde-t-on ? Calculer ~S~.
   b. Dans le cas général, expliquer pourquoi $S\leqslant V(X)$.
   c. Soit $x_i$ une valeur gardée. Expliquer pourquoi $(x_i-\mu)^2\geqslant\delta^2$, puis pourquoi $p_i(x_i-\mu)^2\geqslant p_i\delta^2$.
   d. Quelle est la probabilité obtenue en additionnant les $p_i$ de toutes les valeurs gardées ? En déduire que $S\geqslant\delta^2\,P(|X-\mu|\geqslant\delta)$.
   e. Conclure.
3. Compter en écarts types. On suppose que l'écart type $\sigma$ de ~X~ n'est pas nul.
   a. Soit ~k~ un nombre strictement positif. En prenant $\delta=k\sigma$, démontrer que :

      $$P(|X-\mu|\geqslant k\sigma)\leqslant\dfrac{1}{k^2}$$

   b. En déduire que, pour toute variable aléatoire, la probabilité d'être à une distance strictement inférieure à $2\sigma$ de l'espérance est au moins ~0.75~.
   c. Soit ~Z~ la variable aléatoire qui prend les valeurs ~-1~, ~0~ et ~1~ avec les probabilités $\dfrac{1}{8}$, $\dfrac{3}{4}$ et $\dfrac{1}{8}$. Calculer ~E(Z)~ et ~V(Z)~, puis comparer les deux membres de l'inégalité pour $\delta=1$. Que peut-on en conclure ?
4. Des paquets de farine. La masse ~M~ d'un paquet choisi au hasard dans une production, en grammes, a pour espérance ~500~ et pour écart type ~4~. On ne connaît pas sa loi.
   a. Écrire l'événement contraire de ~490<M<510~ avec une distance.
   b. Démontrer que la probabilité que la masse soit strictement comprise entre ~490~ g et ~510~ g est au moins ~0.84~.
5. La fréquence des piles. On lance ~n~ fois une pièce équilibrée et on note ~F~ la fréquence des piles, c'est-à-dire le nombre de piles divisé par ~n~. On **admet** que, pour tout entier ~n>=1~ :

   $$E(F)=\dfrac{1}{2}\text{ et }V(F)=\dfrac{1}{4n}$$

   a. Entraînement. Donner la loi de ~F~ pour ~n=2~ et vérifier ces deux formules dans ce cas.
   b. Démontrer que la probabilité que ~F~ soit à une distance au moins ~0.1~ de $\dfrac{1}{2}$ est au plus $\dfrac{25}{n}$.
   c. À partir de quel nombre de lancers cette inégalité garantit-elle une probabilité d'au plus ~0.05~ ? Que peut-on dire alors de la fréquence des piles ?
   d. Pour ~n=100~, un ordinateur donne la probabilité exacte : environ ~0.057~. Comparer avec le résultat de l'inégalité. Quels sont l'avantage et le défaut de cette inégalité ?
