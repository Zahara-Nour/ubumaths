L'idée est de comparer deux fonctions : la masse grandit comme le cube, la solidité des os comme le carré.

1. Le géant mesure ~10*1.70=17~ m. Sa masse est multipliée par $10^3=1\,000$ : $70\times1\,000=70\,000$, donc il pèse $70\,000$ kg, c'est-à-dire ~70~ tonnes. L'aire de la section des os est multipliée par ~10^2=100~. Comme $\dfrac{1\,000}{100}=10$, chaque cm² d'os porte ~10~ fois la masse normale. **Le géant se brise les jambes en se levant.**

   Dans le cas général, la masse est multipliée par ~k^3~ et l'aire de la section par ~k^2~. Or $\dfrac{k^3}{k^2}=k$. **La masse portée par chaque cm² est multipliée par ~k~.**

   Pour comparer ~k^2~ et ~k^3~, on étudie le signe de leur différence : ~k^3-k^2=k^2(k-1)~. Pour ~k>0~, on a ~k^2>0~, donc la différence a le signe de ~k-1~.

   - Si ~0<k<1~, alors **~k^3<k^2~**.
   - Si ~k=1~, alors **~k^3=k^2~**.
   - Si ~k>1~, alors **~k^3>k^2~**.

   On note ~f(k)=k^2~ et ~g(k)=k^3~. Leurs courbes montrent le même résultat :

   ```courbe
   x: 0 ; 2.2
   y: 0 ; 4
   grille: 0.5 ; 0.5
   axes: x = k
   f(x) = x^2 sur [0 ; 2]   bleu   nom=C_f
   g(x) = x^3 sur [0 ; 2]   orange   nom=C_g
   taille: moyenne
   description: Les courbes des fonctions f et g sur l'intervalle [0 ; 2]. Elles partent de l'origine et montent. Le graphique s'arrête à l'ordonnée 4.
   ```

   **Quand on agrandit, la masse prend le dessus sur la solidité.**

2. La masse est multipliée par ~k^3~, donc $70k^3=1\,000$ et $k^3=\dfrac{1\,000}{70}$, soit $k^3\approx14.29$. À la calculatrice, $2.42^3\approx14.17$ et $2.43^3\approx14.35$. Donc ~2.42^3<k^3<2.43^3~. La fonction cube est croissante, donc **~2.42<k<2.43~**.

   $1.70\times2.42\approx4.11$ et $1.70\times2.43\approx4.13$. **Ce géant mesure environ ~4.1~ m.**

3. La masse est multipliée par ~k^3~. Pour que chaque cm² porte la même masse, l'aire de la section doit aussi être multipliée par ~k^3~. Si le diamètre est multiplié par un nombre positif ~p~, l'aire du disque est multipliée par ~p^2~. On veut ~p^2=k^3~ avec ~p>0~. **Il faut multiplier le diamètre par $\sqrt{k^3}$.**

   - Pour ~k=4~ : $\sqrt{4^3}=\sqrt{64}=8$. Les os sont ~8~ fois plus épais, au lieu de ~4~ fois.
   - Pour ~k=9~ : $\sqrt{9^3}=\sqrt{729}=27$. Les os sont ~27~ fois plus épais, au lieu de ~9~ fois.

   **Les os de ce géant seraient bien plus épais que les nôtres par rapport à sa taille : il n'aurait plus notre forme.**

   Pour la réduction, la force est multipliée par ~k^2~ et la masse par ~k^3~. Or $\dfrac{k^2}{k^3}=\dfrac{1}{k}$ : le quotient de la force par la masse est multiplié par $\dfrac{1}{k}$. Ici ~k=0.01~ et ~1/0.01=100~. **La personne réduite peut soulever ~100~ fois sa propre masse.** Elle mesure ~1.70*0.01=0.017~ m, soit ~1.7~ cm.

   La fonction inverse est décroissante sur $]0\,;+\infty[$ : plus on est petit, plus on est fort par rapport à sa masse. **La fourmi n'a pas de super-pouvoir : elle est petite.**
