L'idée : à chaque instant, la variation de la masse de sel est ce qui entre moins ce qui sort.

1.
   a. En ~h~ minutes, il entre ~20h~ litres d'eau à ~5~ grammes par litre, donc **~100h~ grammes de sel**.
   b. Il entre autant d'eau qu'il en sort : le volume reste égal à ~1000~ litres. Le mélange est homogène, donc il y a **$\dfrac{Q(t)}{1000}$ grammes de sel par litre** à l'instant ~t~. Pendant une petite durée ~h~, cette valeur change très peu. Il sort ~20h~ litres, donc à peu près $20h\times\dfrac{Q(t)}{1000}$ grammes de sel.
   c. La variation de la masse est ce qui entre moins ce qui sort :

      $$Q(t+h)-Q(t)\approx100h-20h\times\dfrac{Q(t)}{1000}$$

      On divise par ~h~ :

      $$\dfrac{Q(t+h)-Q(t)}{h}\approx100-\dfrac{Q(t)}{50}$$

      Quand ~h~ tend vers ~0~, le membre de gauche tend vers $Q'(t)$, et l'erreur tend vers ~0~. Donc **$Q'(t)=100-\dfrac{Q(t)}{50}$**.

2.
   a. Comme $\dfrac{1}{50}=0.02$, ~Q~ est solution de l'équation $y'=-0.02y+100$. Elle est du type $y'=ay+b$. Une fonction constante est solution si ~0=-0.02y+100~, c'est-à-dire ~y=5000~. Les solutions sont donc les fonctions $t\mapsto Ce^{-0.02t}+5000$, où ~C~ est un réel.

      Au départ, l'eau est pure : ~Q(0)=0~, donc ~C+5000=0~ et ~C=-5000~. Ainsi **$Q(t)=5000\left(1-e^{-0.02t}\right)$**.
   b. Pour tout $t\geqslant0$, $Q'(t)=100e^{-0.02t}>0$ : **~Q~ est strictement croissante**. Quand ~t~ tend vers $+\infty$, ~-0.02t~ tend vers $-\infty$, donc $e^{-0.02t}$ tend vers ~0~ :

      $$\lim\limits_{t \to +\infty} Q(t)=5000$$

      À la longue, la cuve contient presque ~5000~ grammes de sel dans ~1000~ litres, soit ~5~ grammes par litre : **le mélange devient presque aussi salé que l'eau qui entre**.

      ```courbe
      x: 0 ; 250
      y: 0 ; 6000
      grille: 50 ; 1000
      f(x) = 5000*(1-e^(-x/50))   bleu
      asymptotes: y=5000
      points: A(80.47 ; 4000)
      axes: x = t (min) ; y = Q(t) (g)
      taille: moyenne
      description: La courbe de Q part de l'origine, monte de moins en moins vite et se rapproche de la droite horizontale d'ordonnée 5000. Le point A marque l'instant où la masse de sel vaut 4000 g.
      ```

   c. Il y a ~4~ grammes par litre quand la masse vaut ~4000~ grammes :

      $$\begin{align*} 5000(1-e^{-0.02t}) &= 4000 \\ e^{-0.02t} &= \dfrac{1}{5} \\ -0.02t &= -\ln 5 \\ t &= 50\ln 5 \end{align*}$$

      **C'est à l'instant $50\ln 5\approx80.5$ minutes**, le point ~A~ de la courbe.

3.
   a. L'eau qui entre est pure : elle n'apporte pas de sel. La sortie est la même qu'avant : il sort $\dfrac{20\,R(t)}{1000}=\dfrac{R(t)}{50}$ grammes par minute. Donc $R'(t)=-\dfrac{R(t)}{50}=-0.02R(t)$.

      Les solutions de $y'=-0.02y$ sont les fonctions $t\mapsto Ce^{-0.02t}$, où ~C~ est un réel. Au départ, $R(0)=1000\times5=5000$, donc ~C=5000~ : **$R(t)=5000e^{-0.02t}$**.
   b. On veut au plus ~0.1~ gramme par litre, donc au plus ~100~ grammes de sel dans la cuve. La fonction $\ln$ est strictement croissante, donc on obtient successivement :

      $$\begin{align*} 5000e^{-0.02t} &\leqslant 100 \\ e^{-0.02t} &\leqslant \dfrac{1}{50} \\ -0.02t &\leqslant -\ln 50 \\ t &\geqslant 50\ln 50 \end{align*}$$

      **C'est à partir de l'instant $50\ln 50\approx195.6$ minutes**, soit environ ~3~ heures et quart. On a alors utilisé $20\times50\ln 50\approx3912$ litres d'eau pure, **près de quatre fois le volume de la cuve**.

4.
   a. Chaque minute, il entre ~20~ litres et il en sort ~10~ : le volume augmente de ~10~ litres. Il vaut **~1000+10t~ litres** à l'instant ~t~. La cuve est pleine quand ~1000+10t=2000~, c'est-à-dire **à l'instant ~100~ minutes**.
   b. À l'instant ~t~, il y a $\dfrac{S(t)}{1000+10t}$ grammes de sel par litre. Il sort ~10~ litres par minute et il n'entre pas de sel. Pour $0\leqslant t\leqslant100$ :

      $$\begin{align*} S'(t) &= -10\times\dfrac{S(t)}{1000+10t} \\ &= -\dfrac{S(t)}{100+t} \end{align*}$$

   c. La fonction ~P~ est un produit de fonctions dérivables. D'après la question précédente, $(100+t)S'(t)=-S(t)$. Donc :

      $$\begin{align*} P'(t) &= S(t)+(100+t)S'(t) \\ &= S(t)-S(t) \\ &= 0 \end{align*}$$

      Sur l'intervalle $[0\,;100]$, la dérivée de ~P~ est nulle, donc ~P~ est constante. Or $P(0)=100\times5000=500\,000$, donc $(100+t)S(t)=500\,000$ et, comme ~100+t~ n'est pas nul :

      $$S(t)=\dfrac{500\,000}{100+t}$$

      Réciproquement, cette fonction vaut ~5000~ à l'instant ~0~ et $S'(t)=-\dfrac{500\,000}{(100+t)^2}=-\dfrac{S(t)}{100+t}$. **C'est bien la solution.**
   d. À l'instant ~100~, $S(100)=\dfrac{500\,000}{200}=2500$ grammes dans ~2000~ litres : il y a **~1.25~ gramme de sel par litre**.

      Avec le rinçage de la question 3), après ~100~ minutes, $R(100)=5000e^{-2}\approx677$ grammes dans ~1000~ litres : il y a environ **~0.68~ gramme par litre**.

      Dans les deux cas, on a utilisé $20\times100=2000$ litres d'eau pure. **Le réglage de la question 3) rince mieux** : le mélange y est presque deux fois moins salé. En laissant sortir moins d'eau, on garde le sel dans la cuve plus longtemps.
