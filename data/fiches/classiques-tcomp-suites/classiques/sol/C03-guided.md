Les vagues de dépenses forment une suite géométrique ; le revenu total est la limite de la somme de ses termes.

1.
   a. On multiplie par ~0.8~ à chaque vague : $d_1=0.8\times10=8$ et $d_2=0.8\times8=6.4$. **Les vagues ~1~ et ~2~ valent ~8~ et ~6.4~ milliards d'euros.**
   b. Pour tout entier naturel ~n~, $d_{n+1}=0.8d_n$. **La suite $(d_n)$ est géométrique de raison ~0.8~** et de premier terme $d_0=10$, donc $d_n=10\times0.8^n$. Comme $0<0.8<1$, $\lim\limits_{n \to +\infty} 0.8^n=0$, donc **$\lim\limits_{n \to +\infty} d_n=0$** : les vagues deviennent négligeables.

2.
   a. On ajoute les vagues une par une. Comme $d_3=0.8\times6.4=5.12$ :

      $$\begin{align*} S_1 &= 10+8=18 \\ S_2 &= 18+6.4=24.4 \\ S_3 &= 24.4+5.12=29.52 \end{align*}$$

   b. Multiplier une vague par ~0.8~ donne la vague suivante :

      $$\begin{align*} S_n &= d_0+d_1+\ldots+d_n \\ 0.8S_n &= d_1+\ldots+d_n+d_{n+1} \end{align*}$$

      On soustrait. Les termes $d_1$ à $d_n$ se compensent :

      $$\begin{align*} S_n-0.8S_n &= d_0-d_{n+1} \\ 0.2S_n &= 10-10\times0.8^{n+1} \\ S_n &= \dfrac{10}{0.2}\left(1-0.8^{n+1}\right) \\ S_n &= 50\left(1-0.8^{n+1}\right) \end{align*}$$

   c. Comme $0<0.8<1$, $0.8^{n+1}$ tend vers ~0~. Donc **$\lim\limits_{n \to +\infty} S_n=50$** : le revenu total créé s'approche de ~50~ milliards d'euros. Or $\dfrac{50}{10}=5$. **La dépense de l'État est multipliée par ~5~ : le multiplicateur vaut ~5~.**

3. On ajoute les vagues tant que le total est inférieur à ~45~.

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

   **Le programme affiche `10`** : $S_9\approx44.63$ et $S_{10}\approx45.71$. Dix vagues après la dépense de l'État, plus de ~90~ % du revenu total est déjà créé.

4. Ceux qui reçoivent une somme en épargnent ~20~ %. Des vagues ~0~ à ~n~, ils ont reçu $S_n$ : ils ont donc épargné en tout $0.2S_n$ milliards d'euros. Comme $S_n$ tend vers ~50~, **la somme épargnée tend vers $0.2\times50=10$**.

   L'argent de l'État n'a pas disparu : **les ~10~ milliards finissent tout entiers en épargne**, répartis entre tous ceux qui ont reçu une part. Entre-temps, le même argent a servi plusieurs fois.

5.
   a. On note encore $S_n$ le revenu créé par les vagues ~0~ à ~n~. Cette fois $d_{n+1}=c\times d_n$, donc $d_n=10c^n$. La même soustraction donne :

      $$\begin{align*} S_n-c\times S_n &= d_0-d_{n+1} \\ (1-c)S_n &= 10-10c^{n+1} \\ S_n &= \dfrac{10}{1-c}\left(1-c^{n+1}\right) \end{align*}$$

      On a pu diviser par ~1-c~, car ~c<1~. Comme ~0<c<1~, $c^{n+1}$ tend vers ~0~, donc $\lim\limits_{n \to +\infty} S_n=\dfrac{10}{1-c}$. En divisant par les ~10~ milliards de départ, **on obtient le multiplicateur : $\dfrac{1}{1-c}$**.

   b. Si la part épargnée est ~25~ %, alors ~c=0.75~ et le multiplicateur vaut $\dfrac{1}{0.25}=4$. Le revenu total tend vers $4\times10=40$ milliards, au lieu de ~50~. **Cinq points d'épargne de plus font perdre ~10~ milliards d'euros de revenus.**
   c. L'égalité $\dfrac{1}{1-c}=2$ équivaut à $1-c=\dfrac{1}{2}$. **Le multiplicateur vaut ~2~ pour ~c=0.5~** : la moitié de l'argent reçu est dépensée dans le pays.

6.
   a. Sur ~100~ € reçus, il reste $100-25=75$ € après les impôts. La dépense est $0.8\times75=60$ €. Un sixième, soit $\dfrac{60}{6}=10$ €, achète des produits étrangers. Il reste $60-10=50$ € dépensés dans le pays. **La part cherchée est ~c=0.5~ et le multiplicateur vaut ~2~**, d'après la question 5) c). L'effet est bien plus faible que dans le premier modèle.
   b. Une réponse parmi d'autres : le modèle suppose que chacun dépense toujours la même part de ce qu'il reçoit. Il suppose aussi que les entreprises peuvent produire davantage, et que les prix ne montent pas quand la demande augmente. **Si l'une de ces hypothèses n'est pas vérifiée, le revenu réellement créé peut être différent.**
