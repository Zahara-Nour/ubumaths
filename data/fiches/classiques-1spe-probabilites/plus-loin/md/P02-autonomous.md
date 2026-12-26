La variance mesure la dispersion d'une variable aléatoire autour de son espérance. Que dit-elle de la probabilité d'être loin de l'espérance ? Irénée-Jules Bienaymé et Pafnouti Tchebychev, deux mathématiciens du 19e siècle, ont donné une réponse valable pour toutes les variables aléatoires.

Sources : I.-J. Bienaymé, Comptes rendus de l'Académie des sciences, 1853 ; P. Tchebychev, « Des valeurs moyennes », Journal de mathématiques pures et appliquées, 1867.

Soit ~X~ une variable aléatoire qui prend un nombre fini de valeurs, d'espérance $\mu$ et de variance ~V(X)~. Soit $\delta$ un nombre strictement positif.

**L'événement étudié.** On s'intéresse à l'événement « ~X~ est à une distance au moins $\delta$ de $\mu$ », c'est-à-dire « $X\leqslant\mu-\delta$ ou $X\geqslant\mu+\delta$ ». La distance entre les nombres ~X~ et $\mu$ est la valeur absolue de leur différence, $|X-\mu|$. L'événement s'écrit donc $|X-\mu|\geqslant\delta$.

**L'inégalité de Bienaymé-Tchebychev.** Pour tout $\delta>0$ :

$$P(|X-\mu|\geqslant\delta)\leqslant\dfrac{V(X)}{\delta^2}$$

*Exemple.* Si $\mu=10$ et ~V(X)=4~, on prend $\delta=5$. L'événement est « $X\leqslant5$ ou $X\geqslant15$ », et sa probabilité est au plus $\dfrac{4}{5^2}=0.16$. Il n'est pas nécessaire de connaître la loi de ~X~.

1. Entraînement. On lance un dé équilibré à six faces et on note ~X~ le numéro obtenu. Calculer $\mu$ et ~V(X)~. Pour $\delta=2$, calculer la valeur exacte de $P(|X-\mu|\geqslant\delta)$ et la comparer avec le nombre donné par l'inégalité.
2. Démontrer l'inégalité dans le cas général, où ~X~ prend les valeurs $x_1$, $x_2$, …, $x_r$ avec les probabilités $p_1$, $p_2$, …, $p_r$. On partira de la définition :

   $$V(X)=p_1(x_1-\mu)^2+\ldots+p_r(x_r-\mu)^2$$

   On ne gardera que les termes pour lesquels $x_i$ est à une distance au moins $\delta$ de $\mu$, et on comparera chacun d'eux à $p_i\delta^2$.

3. On suppose que l'écart type $\sigma$ de ~X~ n'est pas nul. Démontrer que la probabilité d'être à une distance strictement inférieure à $2\sigma$ de l'espérance est toujours au moins ~0.75~. Étudier ensuite la variable aléatoire ~Z~ qui prend les valeurs ~-1~, ~0~ et ~1~ avec les probabilités $\dfrac{1}{8}$, $\dfrac{3}{4}$ et $\dfrac{1}{8}$ : que donne l'inégalité pour $\delta=1$, et que peut-on en conclure ?
4. Deux applications.
   a. La masse ~M~ d'un paquet de farine choisi au hasard dans une production, en grammes, a pour espérance ~500~ et pour écart type ~4~. On ne connaît pas sa loi. Démontrer que $P(490<M<510)\geqslant0.84$.
   b. On lance ~n~ fois une pièce équilibrée et on note ~F~ la fréquence des piles, c'est-à-dire le nombre de piles divisé par ~n~. On **admet** que $E(F)=\dfrac{1}{2}$ et que $V(F)=\dfrac{1}{4n}$. Vérifier ces formules pour ~n=2~. À partir de quel nombre de lancers l'inégalité garantit-elle que ~F~ est à une distance au moins ~0.1~ de $\dfrac{1}{2}$ avec une probabilité d'au plus ~0.05~ ? Pour ~n=100~, la probabilité exacte est environ ~0.057~ : comparer avec le résultat de l'inégalité et commenter.
