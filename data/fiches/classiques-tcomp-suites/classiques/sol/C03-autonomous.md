Les vagues de dépenses forment une suite géométrique ; le revenu total est la limite de la somme de ses termes.

1. Pour tout entier naturel ~n~, $d_{n+1}=0.8d_n$ : la suite $(d_n)$ est géométrique de raison ~0.8~, et $d_n=10\times0.8^n$. Multiplier une vague par ~0.8~ donne la vague suivante :

   $$\begin{align*} S_n &= d_0+d_1+\ldots+d_n \\ 0.8S_n &= d_1+\ldots+d_n+d_{n+1} \end{align*}$$

   On soustrait. Les termes $d_1$ à $d_n$ se compensent :

   $$\begin{align*} 0.2S_n &= d_0-d_{n+1} \\ 0.2S_n &= 10-10\times0.8^{n+1} \\ S_n &= 50\left(1-0.8^{n+1}\right) \end{align*}$$

   Comme $0<0.8<1$, $0.8^{n+1}$ tend vers ~0~, donc $\lim\limits_{n \to +\infty} S_n=50$. Or $\dfrac{50}{10}=5$ : **le multiplicateur vaut ~5~**. La dépense de l'État crée un revenu total de ~50~ milliards d'euros.

   Pour le seuil, on ajoute les vagues tant que le total est inférieur à ~45~.

   ```python
   n = 0
   d = 10
   S = 10
   while S < 45:
       n = n + 1
       d = 0.8 * d
       S = S + d
   print(n)
   ```

   Le programme affiche `10` : $S_9\approx44.63$ et $S_{10}\approx45.71$. **Le premier entier est ~n=10~.**

2. Ceux qui reçoivent une somme en épargnent ~20~ %. Des vagues ~0~ à ~n~, ils ont reçu $S_n$, donc ils ont épargné en tout $0.2S_n$ milliards d'euros. Comme $S_n$ tend vers ~50~, **la somme épargnée tend vers $0.2\times50=10$**.

   **Les ~10~ milliards de l'État finissent tout entiers en épargne**, répartis entre tous ceux qui ont reçu une part. Entre-temps, le même argent a servi plusieurs fois.

3. La même soustraction, avec $d_{n+1}=c\times d_n$ et $d_n=10c^n$, donne :

   $$\begin{align*} (1-c)S_n &= 10-10c^{n+1} \\ S_n &= \dfrac{10}{1-c}\left(1-c^{n+1}\right) \end{align*}$$

   On a pu diviser par ~1-c~, car ~c<1~. Comme ~0<c<1~, $c^{n+1}$ tend vers ~0~, donc $\lim\limits_{n \to +\infty} S_n=\dfrac{10}{1-c}$. On divise par ~10~ : **le multiplicateur vaut $\dfrac{1}{1-c}$**.

   Si la part épargnée passe à ~25~ %, alors ~c=0.75~ et le multiplicateur vaut $\dfrac{1}{0.25}=4$. Le revenu total passe de ~50~ à ~40~ milliards. **Cinq points d'épargne de plus font perdre ~10~ milliards d'euros de revenus.**

   Enfin, $\dfrac{1}{1-c}=2$ équivaut à $1-c=\dfrac{1}{2}$. **Le multiplicateur vaut ~2~ pour ~c=0.5~.**

4. Après les impôts, il reste $100-25=75$ €. La dépense est $0.8\times75=60$ €, dont un sixième, soit ~10~ €, pour des produits étrangers. Il reste ~50~ € dépensés dans le pays, donc ~c=0.5~. D'après la question 3), **le nouveau multiplicateur vaut ~2~** : l'effet est bien plus faible que dans le premier modèle.

   **Critique.** Le modèle suppose que chacun dépense toujours la même part de ce qu'il reçoit, que les entreprises peuvent produire davantage et que les prix ne montent pas quand la demande augmente. Si l'une de ces hypothèses n'est pas vérifiée, le revenu réellement créé peut être différent.
