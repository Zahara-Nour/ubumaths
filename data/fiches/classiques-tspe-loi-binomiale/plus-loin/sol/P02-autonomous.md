Tous les ensembles de boules ont la même probabilité : il suffit donc de compter des ensembles.

1. **La formule.** Il y a $\binom{N}{n}$ ensembles de ~n~ boules, tous de même probabilité. Pour en former un avec exactement ~k~ rouges, on choisit ~k~ boules parmi les ~R~ rouges, puis ~n-k~ boules parmi les ~N-R~ autres. Il y a donc $\binom{R}{k}\times\binom{N-R}{n-k}$ ensembles de ce type. Si l'un des deux choix est impossible, la convention donne ~0~, ce qui est correct. **On divise par le nombre total d'ensembles et on obtient la formule.**

   **La petite urne.** Il y a $\binom{10}{3}=120$ ensembles de ~3~ boules. Par exemple, $\binom{4}{2}\times\binom{6}{1}=36$ d'entre eux ont exactement ~2~ rouges. De même, ~20~, ~60~ et ~4~ ensembles ont ~0~, ~1~ et ~3~ rouges.

   Avec remise, chaque tirage a deux issues : rouge (succès), avec la probabilité $\dfrac{4}{10}=0.4$, ou non rouge. On répète ~3~ fois cette épreuve, de façon identique et indépendante, et ~Y~ compte les succès. Donc ~Y~ suit la loi $\mathcal{B}(3\,;0.4)$, et $P(Y=k)=\binom{3}{k}\times0.4^k\times0.6^{3-k}$.

   | $k$ | $0$ | $1$ | $2$ | $3$ |
   | --- | --- | --- | --- | --- |
   | $P(X=k)$ | $\dfrac{1}{6}$ | $\dfrac{1}{2}$ | $\dfrac{3}{10}$ | $\dfrac{1}{30}$ |
   | $P(Y=k)$ | $0.216$ | $0.432$ | $0.288$ | $0.064$ |

   **Les deux lois sont nettement différentes.** Sans remise, les tirages ne sont pas indépendants : la probabilité que la deuxième boule soit rouge est $\dfrac{3}{9}$ si la première est rouge, et $\dfrac{4}{9}$ sinon. **On n'est pas dans un schéma de Bernoulli.** Aucune autre loi binomiale ne convient : ~X~ prend les valeurs de ~0~ à ~3~, donc il faudrait $\mathcal{B}(3\,;p)$, avec $p^3=\dfrac{1}{30}$ et $(1-p)^3=\dfrac{1}{6}$. On aurait alors $p\approx0.32$ et $p\approx0.45$ à la fois, ce qui est impossible.

   **La grande urne.** Pour ~N=1000~ et ~R=400~, la calculatrice donne :

   | $k$ | $0$ | $1$ | $2$ | $3$ |
   | --- | --- | --- | --- | --- |
   | $P(X=k)$ | $0.2156$ | $0.4326$ | $0.2881$ | $0.0637$ |

   **C'est presque la loi de ~Y~.** Enlever une ou deux boules ne change presque pas la proportion de rouges : après une boule rouge, elle vaut $\dfrac{399}{999}\approx0.3994$ au lieu de ~0.4~. C'est pourquoi, dans un sondage sur une grande population, on peut raisonner comme si le tirage se faisait avec remise.

2. **L'égalité.** Pour $1\leqslant b\leqslant a$ :

   $$\begin{align*} b\times\binom{a}{b} &= \dfrac{b\times a!}{b!(a-b)!} \\ &= a\times\dfrac{(a-1)!}{(b-1)!(a-b)!} \\ &= a\times\binom{a-1}{b-1} \end{align*}$$

   La dernière ligne vient de $(a-1)-(b-1)=a-b$. Si ~b>a~, alors ~b-1>a-1~ : les deux combinaisons sont nulles, et l'égalité reste vraie.

   **La transformation.** Soit ~k~ un entier de ~1~ à ~n~. L'égalité donne :

   $$\begin{align*} k\times\binom{R}{k} &= R\times\binom{R-1}{k-1} \\ \binom{N}{n} &= \dfrac{N}{n}\times\binom{N-1}{n-1} \end{align*}$$

   On remplace dans la formule de la question 1) :

   $$k\times P(X=k)=\dfrac{nR}{N}\times\dfrac{\binom{R-1}{k-1}\times\binom{N-R}{n-k}}{\binom{N-1}{n-1}}$$

   **La seconde urne.** Elle contient ~N-1~ boules, dont ~R-1~ rouges, et toujours ~N-R~ boules d'une autre couleur. On en tire ~n-1~ sans remise, et on note ~Z~ le nombre de rouges. Pour avoir ~k-1~ rouges, il faut $(n-1)-(k-1)=n-k$ boules d'une autre couleur. Le raisonnement de la question 1) montre que la dernière fraction est égale à $P(Z=k-1)$. Donc :

   $$k\times P(X=k)=\dfrac{nR}{N}\times P(Z=k-1)$$

   Si ~R=1~ ou si ~n=1~, on n'obtient aucune boule rouge dans la seconde urne, et ce résultat reste vrai.

   **La somme.** Dans l'espérance, la valeur ~0~ n'apporte rien :

   $$\begin{align*} E(X) &= 1\times P(X=1)+\ldots+n\times P(X=n) \\ &= \dfrac{nR}{N}\left(P(Z=0)+\ldots+P(Z=n-1)\right) \end{align*}$$

   La somme entre parenthèses est celle de toutes les probabilités de la loi de ~Z~ : elle vaut ~1~. Donc :

   $$E(X)=\dfrac{nR}{N}$$

   En moyenne, on obtient ~n~ fois la proportion $\dfrac{R}{N}$ de boules rouges. Pour la petite urne, c'est $\dfrac{3\times4}{10}=1.2$. Avec remise, la loi de ~Y~ donne la même moyenne :

   $$\begin{align*} E(Y) &= 1\times0.432+2\times0.288+3\times0.064 \\ &= 1.2 \end{align*}$$

3. **La probabilité $L(N)$.** Les « boules rouges » sont les ~50~ truites marquées, et on en tire ~40~, dont ~40-7=33~ non marquées. D'après la question 1) :

   $$L(N)=\dfrac{\binom{50}{7}\times\binom{N-50}{33}}{\binom{N}{40}}$$

   Elle est strictement positive pour $N\geqslant83$, car $N-50\geqslant33$.

   **Le quotient.** Pour des entiers ~a~ et ~b~ tels que $0\leqslant b\leqslant a-1$ :

   $$\begin{align*} \binom{a}{b} &= \dfrac{a!}{b!(a-b)!} \\ &= \dfrac{a}{a-b}\times\dfrac{(a-1)!}{b!(a-1-b)!} \\ &= \dfrac{a}{a-b}\times\binom{a-1}{b} \end{align*}$$

   Soit $N\geqslant84$. On utilise cette égalité avec ~a=N-50~ et ~b=33~, puis avec ~a=N~ et ~b=40~ :

   $$\begin{align*} \binom{N-50}{33} &= \dfrac{N-50}{N-83}\times\binom{N-51}{33} \\ \binom{N}{40} &= \dfrac{N}{N-40}\times\binom{N-1}{40} \end{align*}$$

   On remplace dans l'expression de $L(N)$, puis on divise par $L(N-1)$, qui n'est pas nul car $N-1\geqslant83$ :

   $$\dfrac{L(N)}{L(N-1)}=\dfrac{(N-50)(N-40)}{N(N-83)}$$

   **Le maximum.** Le dénominateur $N(N-83)$ est strictement positif. Le quotient est donc supérieur à ~1~ si et seulement si :

   $$\begin{align*} (N-50)(N-40) &> N(N-83) \\ N^2-90N+2000 &> N^2-83N \\ 2000 &> 7N \end{align*}$$

   Or $\dfrac{2000}{7}\approx285.7$. Le quotient est supérieur à ~1~ pour $84\leqslant N\leqslant285$ et inférieur à ~1~ pour $N\geqslant286$. Donc $L(N)$ augmente jusqu'à ~N=285~, puis diminue. **L'estimation la plus vraisemblable est ~285~ truites.**

   **La cohérence.** La proportion de truites marquées est $\dfrac{7}{40}$ dans la seconde pêche et $\dfrac{50}{N}$ dans le lac. Si elles sont égales, $N=\dfrac{40\times50}{7}\approx286$. **On retrouve l'estimation, à une unité près.**

   **La précision.** La calculatrice donne :

   | $N$ | $200$ | $285$ | $400$ |
   | --- | --- | --- | --- |
   | $L(N)$ | $0.081$ | $0.177$ | $0.111$ |

   Avec ~200~ ou ~400~ truites, le résultat de la pêche reste tout à fait possible. **L'estimation est donc imprécise.** Attention, ~0.177~ est la probabilité de pêcher ~7~ truites marquées si le lac en contient ~285~ en tout ; ce n'est pas la probabilité que le lac contienne ~285~ truites.
