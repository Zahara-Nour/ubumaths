**Partie A**

1. La fonction $h$ est constante, donc $h'(t)=0$ pour tout $t\geqslant0$. On calcule :

   $$h'(t)+0{,}48\,h(t)=\dfrac{0{,}48}{120}=0{,}004=\dfrac{1}{250}$$

   Donc $h$ est solution de $(E_1)$.
2. L'équation s'écrit $y'=-0{,}48y$. Ses solutions sont les fonctions $t\mapsto C\,\mathrm{e}^{-0{,}48t}$, où $C$ est un réel.
3. Les solutions de $(E_1)$ s'obtiennent en ajoutant la solution particulière $h$ aux solutions de l'équation $y'+0{,}48y=0$. Ce sont les fonctions :

   $$t\mapsto C\,\mathrm{e}^{-0{,}48t}+\dfrac{1}{120},\quad\text{où }C\in\mathbb{R}.$$

**Partie B**

1. Comme $p(t)=\dfrac{1}{y(t)}$, on a $y=\dfrac{1}{p}$. La fonction $p$ est dérivable et ne s'annule pas, donc $y$ est dérivable et :

   $$y'=-\dfrac{p'}{p^2}$$

   On remplace $p'$ par $\dfrac{1}{250}\,p\times(120-p)$ et on simplifie par $p$ :

   $$y'=-\dfrac{120-p}{250\,p}$$

   On sépare la fraction en deux :

   $$y'=-\dfrac{120}{250}\times\dfrac{1}{p}+\dfrac{1}{250}$$

   Or $\dfrac{120}{250}=0{,}48$ et $\dfrac{1}{p}=y$, donc $y'=-0{,}48y+\dfrac{1}{250}$, c'est-à-dire :

   $$y'+0{,}48y=\dfrac{1}{250}$$

   La fonction $y$ est bien solution de $(E_1)$.
2. D'après la question précédente, $y$ est solution de $(E_1)$. D'après la partie A, il existe un réel $C$ tel que, pour tout $t\geqslant0$ :

   $$y(t)=C\,\mathrm{e}^{-0{,}48t}+\dfrac{1}{120}=\dfrac{120\,C\,\mathrm{e}^{-0{,}48t}+1}{120}$$

   On pose $K=120\,C$, qui est une constante réelle. Comme $p(t)=\dfrac{1}{y(t)}$ :

   $$p(t)=\dfrac{120}{1+K\,\mathrm{e}^{-0{,}48t}}.$$
3. On sait que $p(0)=30$. Or $\mathrm{e}^0=1$, donc $p(0)=\dfrac{120}{1+K}$. On résout :

   $$\begin{array}{rcl}\dfrac{120}{1+K}=30&\iff&1+K=\dfrac{120}{30}\\[2ex]
   &\iff&1+K=4\\
   &\iff&K=3\end{array}$$

   Donc $p(t)=\dfrac{120}{1+3\,\mathrm{e}^{-0{,}48t}}$.
4. Comme $-0{,}48<0$, on a $\lim\limits_{t\to+\infty}\mathrm{e}^{-0{,}48t}=0$. Le dénominateur $1+3\,\mathrm{e}^{-0{,}48t}$ tend donc vers $1$, et par quotient :

   $$\lim\limits_{t\to+\infty}p(t)=120.$$

   **Interprétation :** au bout d'un temps très long, la population de bactéries se rapproche de $120\,000$ individus.
5. La population est exprimée en milliers : on cherche $t$ tel que $p(t)>60$. Le dénominateur est strictement positif, donc :

   $$\begin{array}{rcl}p(t)>60&\iff&120>60\left(1+3\,\mathrm{e}^{-0{,}48t}\right)\\
   &\iff&2>1+3\,\mathrm{e}^{-0{,}48t}\\
   &\iff&\mathrm{e}^{-0{,}48t}<\dfrac{1}{3}\end{array}$$

   La fonction $\ln$ est strictement croissante et $\ln\left(\dfrac{1}{3}\right)=-\ln3$, donc cette inéquation équivaut à $-0{,}48t<-\ln3$. On divise par $-0{,}48$, qui est négatif, et le sens change :

   $$t>\dfrac{\ln3}{0{,}48}$$

   À la calculatrice, $\dfrac{\ln3}{0{,}48}\approx2{,}289$ heures. Or $0{,}289\times60\approx17$ : la population dépasse $60\,000$ individus au bout d'environ **2 h 17 min**.
