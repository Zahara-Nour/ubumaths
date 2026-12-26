Sans remise, les tirages dépendent les uns des autres : la loi binomiale ne convient plus. Mais tous les ensembles de boules ont la même probabilité, donc il suffit de compter des ensembles.

1.
   a. Si la première boule est rouge, il reste ~9~ boules, dont ~3~ rouges : la probabilité est $\dfrac{3}{9}=\dfrac{1}{3}$. Si la première n'est pas rouge, il reste ~9~ boules, dont ~4~ rouges : la probabilité est $\dfrac{4}{9}$.

      Ces deux probabilités sont différentes : les épreuves ne sont pas indépendantes. **On n'est pas dans un schéma de Bernoulli**, donc on ne peut pas utiliser la loi binomiale.

   b. Il y a $\binom{10}{3}=120$ ensembles de ~3~ boules. Pour en former un avec exactement ~2~ rouges, on choisit ~2~ rouges parmi ~4~, puis ~1~ boule parmi les ~6~ autres : $\binom{4}{2}\times\binom{6}{1}=6\times6=36$ ensembles. Tous les ensembles ont la même probabilité, donc :

      $$P(X=2)=\dfrac{36}{120}=\dfrac{3}{10}$$

   c. On compte de la même façon les ensembles qui ont ~0~, ~1~ et ~3~ boules rouges : $\binom{6}{3}=20$, $\binom{4}{1}\times\binom{6}{2}=60$ et $\binom{4}{3}=4$. On divise par ~120~ :

      | $k$ | $0$ | $1$ | $2$ | $3$ |
      | --- | --- | --- | --- | --- |
      | $P(X=k)$ | $\dfrac{1}{6}$ | $\dfrac{1}{2}$ | $\dfrac{3}{10}$ | $\dfrac{1}{30}$ |

      Vérification : $20+60+36+4=120$, donc la somme des probabilités est bien ~1~.

2.
   a. Il y a $\binom{N}{n}$ ensembles de ~n~ boules, tous de même probabilité. Pour en former un avec exactement ~k~ rouges, on choisit ~k~ boules parmi les ~R~ rouges, puis ~n-k~ boules parmi les ~N-R~ autres. Il y a donc $\binom{R}{k}\times\binom{N-R}{n-k}$ ensembles de ce type. Si l'un des deux choix est impossible, la convention donne ~0~, ce qui est correct. On divise le nombre d'ensembles favorables par le nombre total : **c'est la formule demandée**.

   b. Avec remise, chaque tirage a deux issues : rouge (succès), avec la probabilité $\dfrac{4}{10}=0.4$, ou non rouge. On répète ~3~ fois cette épreuve, de façon identique et indépendante, et ~Y~ compte les succès. Donc **~Y~ suit la loi $\mathcal{B}(3\,;0.4)$**, et $P(Y=k)=\binom{3}{k}\times0.4^k\times0.6^{3-k}$ :

      | $k$ | $0$ | $1$ | $2$ | $3$ |
      | --- | --- | --- | --- | --- |
      | $P(Y=k)$ | $0.216$ | $0.432$ | $0.288$ | $0.064$ |
      | $P(X=k)$ | $0.167$ | $0.5$ | $0.3$ | $0.033$ |

      Les valeurs de $P(X=k)$ sont arrondies à $10^{-3}$ près. **Les deux lois sont nettement différentes.** Sans remise, les résultats extrêmes, ~0~ ou ~3~ rouges, sont plus rares : chaque boule rouge tirée rend la suivante moins probable.

   c. On applique la formule avec ~N=1000~, ~R=400~ et ~n=3~. La calculatrice donne :

      | $k$ | $0$ | $1$ | $2$ | $3$ |
      | --- | --- | --- | --- | --- |
      | $P(X=k)$ | $0.2156$ | $0.4326$ | $0.2881$ | $0.0637$ |

      **C'est presque la loi de ~Y~.** Dans une grande urne, enlever une ou deux boules ne change presque pas la proportion de rouges : après une boule rouge, elle vaut $\dfrac{399}{999}\approx0.3994$ au lieu de ~0.4~. C'est pourquoi, dans un sondage sur une grande population, on peut raisonner comme si le tirage se faisait avec remise.

3.
   a. Les « boules rouges » sont les ~5~ numéros cochés par le joueur, parmi les ~49~. On en tire ~5~ sans remise. Donc **~N=49~, ~R=5~ et ~n=5~**.

   b. Il y a $\binom{49}{5}=1906884$ tirages possibles. Un seul est formé des ~5~ numéros cochés, donc :

      $$P(X=5)=\dfrac{1}{1906884}\approx5.2\times10^{-7}$$

      **C'est environ une chance sur ~2~ millions.**

   c. Pour ~3~ bons numéros, on en choisit ~3~ parmi les ~5~ cochés et ~2~ parmi les ~44~ autres :

      $$\begin{align*} P(X=3) &= \dfrac{\binom{5}{3}\times\binom{44}{2}}{\binom{49}{5}} \\ &= \dfrac{10\times946}{1906884} \\ &= \dfrac{9460}{1906884}\approx0.0050 \end{align*}$$

      Pour aucun bon numéro, les ~5~ numéros tirés sont parmi les ~44~ autres :

      $$P(X=0)=\dfrac{\binom{44}{5}}{\binom{49}{5}}=\dfrac{1086008}{1906884}\approx0.5695$$

      **Le joueur a environ ~5~ chances sur ~1000~ d'avoir ~3~ bons numéros, et ~57~ % de chances de n'en avoir aucun.**

4.
   a. Pour $1\leqslant b\leqslant a$, on simplifie $\dfrac{b}{b!}=\dfrac{1}{(b-1)!}$ et on écrit $a!=a\times(a-1)!$ :

      $$\begin{align*} b\times\binom{a}{b} &= \dfrac{b\times a!}{b!(a-b)!} \\ &= a\times\dfrac{(a-1)!}{(b-1)!(a-b)!} \\ &= a\times\binom{a-1}{b-1} \end{align*}$$

      La dernière ligne vient de $(a-1)-(b-1)=a-b$. Si ~b>a~, alors ~b-1>a-1~ : les deux combinaisons sont nulles par convention, et **l'égalité reste vraie**.

   b. On applique la question 4) a) deux fois :

      $$\begin{align*} k\times\binom{R}{k} &= R\times\binom{R-1}{k-1} \\ n\times\binom{N}{n} &= N\times\binom{N-1}{n-1} \end{align*}$$

      La seconde égalité donne $\binom{N}{n}=\dfrac{N}{n}\times\binom{N-1}{n-1}$. Donc :

      $$\begin{align*} k\times P(X=k) &= \dfrac{k\times\binom{R}{k}\times\binom{N-R}{n-k}}{\binom{N}{n}} \\ &= \dfrac{R\times\binom{R-1}{k-1}\times\binom{N-R}{n-k}}{\dfrac{N}{n}\times\binom{N-1}{n-1}} \end{align*}$$

      Diviser par $\dfrac{N}{n}$, c'est multiplier par $\dfrac{n}{N}$ : **on obtient la formule demandée**.

   c. La nouvelle urne contient ~N-1~ boules, dont ~R-1~ rouges, et toujours ~N-R~ boules d'une autre couleur. On en tire ~n-1~. Pour avoir ~k-1~ rouges, il faut $(n-1)-(k-1)=n-k$ boules d'une autre couleur. Le raisonnement de la question 2) a) donne :

      $$P(Z=k-1)=\dfrac{\binom{R-1}{k-1}\times\binom{N-R}{n-k}}{\binom{N-1}{n-1}}$$

      **C'est bien la dernière fraction de la question 4) b).** Si ~R=1~ ou si ~n=1~, on n'obtient aucune boule rouge, et la formule reste vraie.

   d. L'espérance est la somme des valeurs multipliées par leurs probabilités. La valeur ~0~ n'apporte rien, donc :

      $$\begin{align*} E(X) &= 1\times P(X=1)+\ldots+n\times P(X=n) \\ &= \dfrac{nR}{N}\left(P(Z=0)+\ldots+P(Z=n-1)\right) \end{align*}$$

      Quand ~k~ va de ~1~ à ~n~, ~k-1~ prend toutes les valeurs de ~0~ à ~n-1~, c'est-à-dire toutes les valeurs possibles de ~Z~. La somme entre parenthèses est donc la somme de toutes les probabilités d'une loi : elle vaut ~1~. Donc :

      $$E(X)=\dfrac{nR}{N}$$

   e. Avec la loi de la question 1) c) :

      $$\begin{align*} E(X) &= 1\times\dfrac{1}{2}+2\times\dfrac{3}{10}+3\times\dfrac{1}{30} \\ &= 0.5+0.6+0.1=1.2 \end{align*}$$

      La formule donne $\dfrac{3\times4}{10}=1.2$ : **les deux résultats sont égaux**. Avec la loi de la question 2) b) :

      $$\begin{align*} E(Y) &= 1\times0.432+2\times0.288+3\times0.064 \\ &= 0.432+0.576+0.192=1.2 \end{align*}$$

      **Avec ou sans remise, on obtient en moyenne le même nombre de boules rouges**, même si les deux lois sont différentes : ~n~ fois la proportion $\dfrac{R}{N}$ de rouges. On démontrera plus tard dans l'année que c'est toujours le cas pour une loi binomiale.

5.
   a. On a vu ~50~ truites marquées, et ~40-7=33~ truites non marquées dans la seconde pêche. Elles sont toutes différentes, donc $N\geqslant50+33=83$. Les « boules rouges » sont les ~50~ truites marquées, et on en tire ~40~ :

      $$L(N)=\dfrac{\binom{50}{7}\times\binom{N-50}{33}}{\binom{N}{40}}$$

   b. Pour $0\leqslant b\leqslant a-1$, on écrit $a!=a\times(a-1)!$ et $(a-b)!=(a-b)\times(a-1-b)!$ :

      $$\begin{align*} \binom{a}{b} &= \dfrac{a!}{b!(a-b)!} \\ &= \dfrac{a}{a-b}\times\dfrac{(a-1)!}{b!(a-1-b)!} \\ &= \dfrac{a}{a-b}\times\binom{a-1}{b} \end{align*}$$

      Soit $N\geqslant84$. On applique cette égalité avec ~a=N-50~ et ~b=33~, puis avec ~a=N~ et ~b=40~ :

      $$\begin{align*} \binom{N-50}{33} &= \dfrac{N-50}{N-83}\times\binom{N-51}{33} \\ \binom{N}{40} &= \dfrac{N}{N-40}\times\binom{N-1}{40} \end{align*}$$

      On remplace dans l'expression de $L(N)$. Diviser par $\dfrac{N}{N-40}$, c'est multiplier par $\dfrac{N-40}{N}$, donc :

      $$L(N) = \dfrac{N-50}{N-83}\times\dfrac{N-40}{N}\times L(N-1)$$

      On divise par $L(N-1)$, qui n'est pas nul car $N-1\geqslant83$ : **on obtient la formule demandée.**

   c. Pour $N\geqslant84$, le dénominateur $N(N-83)$ est strictement positif. Le quotient est donc supérieur à ~1~ si et seulement si :

      $$\begin{align*} (N-50)(N-40) &> N(N-83) \\ N^2-90N+2000 &> N^2-83N \\ 2000 &> 7N \end{align*}$$

      Or $\dfrac{2000}{7}\approx285.7$. **Le quotient est supérieur à ~1~ pour $84\leqslant N\leqslant285$**, et inférieur à ~1~ pour $N\geqslant286$. Il n'est jamais égal à ~1~, car ~2000~ n'est pas un multiple de ~7~.

      Comme $L(N)$ est strictement positif, $L(N)$ augmente jusqu'à ~N=285~, puis diminue. **La probabilité $L(N)$ est maximale pour ~N=285~, et seulement pour cette valeur.**

   d. Dans la pêche, la proportion de truites marquées est $\dfrac{7}{40}$. Dans le lac, elle est $\dfrac{50}{N}$. Si elles sont égales :

      $$N=\dfrac{40\times50}{7}\approx286$$

      **On retrouve l'estimation ~285~, à une unité près.**

   e. La calculatrice donne :

      | $N$ | $200$ | $285$ | $400$ |
      | --- | --- | --- | --- |
      | $L(N)$ | $0.081$ | $0.177$ | $0.111$ |

      Avec ~200~ ou ~400~ truites, le résultat de la pêche reste tout à fait possible. **L'estimation est donc imprécise** : ~285~ est la valeur la plus vraisemblable, pas une valeur certaine. Attention, ~0.177~ est la probabilité de pêcher ~7~ truites marquées si le lac en contient ~285~ en tout ; ce n'est pas la probabilité que le lac contienne ~285~ truites.
