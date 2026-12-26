L'idée : à chaque instant, la variation de la masse de sel est ce qui entre moins ce qui sort.

1. Pendant la petite durée ~h~, il entre ~20h~ litres à ~5~ grammes par litre, donc ~100h~ grammes de sel. Le volume reste égal à ~1000~ litres, donc il y a $\dfrac{Q(t)}{1000}$ grammes de sel par litre à l'instant ~t~. Cette valeur change très peu pendant la durée ~h~ : les ~20h~ litres qui sortent emportent à peu près $20h\times\dfrac{Q(t)}{1000}$ grammes de sel. Le bilan donne :

   $$Q(t+h)-Q(t)\approx100h-20h\times\dfrac{Q(t)}{1000}$$

   On divise par ~h~ :

   $$\dfrac{Q(t+h)-Q(t)}{h}\approx100-\dfrac{Q(t)}{50}$$

   Quand ~h~ tend vers ~0~, le membre de gauche tend vers $Q'(t)$, et l'erreur tend vers ~0~. Donc **$Q'(t)=100-\dfrac{Q(t)}{50}$**.

2. Comme $\dfrac{1}{50}=0.02$, ~Q~ est solution de l'équation $y'=-0.02y+100$. Elle est du type $y'=ay+b$. Sa solution constante est ~5000~, car $-0.02\times5000+100=0$. Les solutions sont donc les fonctions $t\mapsto Ce^{-0.02t}+5000$, où ~C~ est un réel. Au départ, l'eau est pure : ~Q(0)=0~ donne ~C=-5000~. Ainsi **$Q(t)=5000\left(1-e^{-0.02t}\right)$**.

   Pour tout $t\geqslant0$, $Q'(t)=100e^{-0.02t}>0$ : la masse de sel augmente. Quand ~t~ tend vers $+\infty$, ~-0.02t~ tend vers $-\infty$, donc $e^{-0.02t}$ tend vers ~0~ :

   $$\lim\limits_{t \to +\infty} Q(t)=5000$$

   **La masse de sel augmente et se rapproche de ~5000~ grammes**, soit ~5~ grammes par litre : le mélange devient presque aussi salé que l'eau qui entre.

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

   Il y a ~4~ grammes par litre quand la masse vaut ~4000~ grammes :

   $$\begin{align*} 5000(1-e^{-0.02t}) &= 4000 \\ e^{-0.02t} &= \dfrac{1}{5} \\ -0.02t &= -\ln 5 \\ t &= 50\ln 5 \end{align*}$$

   **C'est à l'instant $50\ln 5\approx80.5$ minutes**, le point ~A~ de la courbe.

3. On note ~R(t)~ la masse de sel, en grammes. L'eau qui entre n'apporte pas de sel, et il sort toujours ~20~ litres par minute, donc $R'(t)=-\dfrac{R(t)}{50}=-0.02R(t)$. Les solutions de $y'=-0.02y$ sont les fonctions $t\mapsto Ce^{-0.02t}$, où ~C~ est un réel. Comme $R(0)=1000\times5=5000$, on a **$R(t)=5000e^{-0.02t}$**.

   On veut au plus ~0.1~ gramme par litre, donc au plus ~100~ grammes de sel. La fonction $\ln$ est strictement croissante, donc on obtient successivement :

   $$\begin{align*} 5000e^{-0.02t} &\leqslant 100 \\ e^{-0.02t} &\leqslant \dfrac{1}{50} \\ -0.02t &\leqslant -\ln 50 \\ t &\geqslant 50\ln 50 \end{align*}$$

   **Il faut $50\ln 50\approx195.6$ minutes**, soit environ ~3~ heures et quart, et $20\times50\ln 50\approx3912$ litres d'eau pure : **près de quatre fois le volume de la cuve**.

4. Chaque minute, il entre ~20~ litres et il en sort ~10~. Le volume est donc ~1000+10t~ litres, et la cuve est pleine à l'instant ~100~ minutes. Pour $0\leqslant t\leqslant100$, il y a $\dfrac{S(t)}{1000+10t}$ grammes de sel par litre, et il sort ~10~ litres par minute :

   $$\begin{align*} S'(t) &= -10\times\dfrac{S(t)}{1000+10t} \\ &= -\dfrac{S(t)}{100+t} \end{align*}$$

   **C'est l'équation cherchée.** On pose ~P(t)=(100+t)S(t)~. C'est un produit de fonctions dérivables, et $(100+t)S'(t)=-S(t)$. Donc :

   $$\begin{align*} P'(t) &= S(t)+(100+t)S'(t) \\ &= S(t)-S(t) \\ &= 0 \end{align*}$$

   Sur l'intervalle $[0\,;100]$, la dérivée de ~P~ est nulle : **~(100+t)S(t)~ reste constant**, égal à sa valeur de départ $100\times5000=500\,000$. Comme ~100+t~ n'est pas nul :

   $$S(t)=\dfrac{500\,000}{100+t}$$

   Quand la cuve est pleine, $S(100)=\dfrac{500\,000}{200}=2500$ grammes dans ~2000~ litres : il y a **~1.25~ gramme de sel par litre**. Avec le rinçage de la question 3), après ~100~ minutes, $R(100)=5000e^{-2}\approx677$ grammes dans ~1000~ litres : il y a environ **~0.68~ gramme par litre**.

   Dans les deux cas, on a utilisé $20\times100=2000$ litres d'eau pure. **Le rinçage avec une sortie lente est moins bon** : en laissant sortir moins d'eau, on garde le sel dans la cuve plus longtemps.
