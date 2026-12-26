On étudie la formule d'Einstein tout près de ~x=1~, puis tout près de ~x=0~, et on la lit enfin dans l'autre sens : de l'énergie vers la vitesse.

1. Quand ~x~ tend vers ~1~ avec ~x<1~, le nombre ~1-x^2~ tend vers ~0~ en restant strictement positif. En posant $X=1-x^2$, comme $\sqrt{X}$ tend vers ~0~ quand ~X~ tend vers ~0~, le dénominateur $\sqrt{1-x^2}$ tend vers ~0~ en restant strictement positif. Son inverse tend donc vers $+\infty$. Par opérations :

   $$\lim\limits_{x \to 1,\ x<1} E(x)=+\infty$$

   De plus, ~x^2~ tend vers ~1~, donc **~C(x)~ tend vers $\dfrac{0.511}{2}=0.2555$**.

   **La droite d'équation ~x=1~ est asymptote verticale à la courbe de ~E~.** Quand la vitesse s'approche de ~c~, l'énergie nécessaire dépasse n'importe quel nombre fixé d'avance : aucune énergie finie ne donne à l'électron la vitesse ~c~. La formule classique, elle, ne signale pas l'obstacle.

   ```courbe
   x: 0 ; 1.1
   y: 0 ; 3
   grille: 0.2 ; 0.5
   E(x) = 0.511*(1/sqrt(1-x^2)-1)   bleu
   C(x) = 0.511*x^2/2   rouge pointillé
   asymptotes: x=1
   axes: x = v/c ; y = énergie (MeV)
   description: Les courbes de E, en bleu, et de C, en rouge pointillé, sont presque confondues près de 0. Près de x = 1, celle de E monte le long de son asymptote verticale, celle de C reste basse et dépasse x = 1.
   ```

   En bleu, la courbe de ~E~ ; en rouge pointillé, celle de ~C~, qui continue au-delà de ~x=1~.

2. Quand ~x~ tend vers ~0~, ~E(x)~ et ~C(x)~ tendent vers ~0~ : le quotient est une forme indéterminée du type « $\dfrac{0}{0}$ ». On transforme l'écriture. Pour $0<x<1$, on pose $s=\sqrt{1-x^2}$. Alors $1-s^2=x^2$, et :

   $$\begin{align*} \dfrac{1}{s}-1 &= \dfrac{1-s}{s} \\ &= \dfrac{(1-s)(1+s)}{s(1+s)} \\ &= \dfrac{x^2}{s(1+s)} \end{align*}$$

   Donc $E(x)=\dfrac{0.511\,x^2}{s(1+s)}$. On divise par $C(x)=\dfrac{0.511\,x^2}{2}$, qui n'est pas nul :

   $$\dfrac{E(x)}{C(x)}=\dfrac{2}{s(1+s)}$$

   Il reste à trouver la limite de ~s~. On a $0<s<1$, donc $s^2\leqslant s$, c'est-à-dire $1-x^2\leqslant s\leqslant1$. Quand ~x~ tend vers ~0~, ~1-x^2~ tend vers ~1~. D'après le théorème des gendarmes, ~s~ tend vers ~1~. Alors $s(1+s)$ tend vers ~2~ et, par quotient :

   $$\lim\limits_{x \to 0,\ x>0} \dfrac{E(x)}{C(x)}=1$$

   **Aux petites vitesses, la formule classique est une très bonne approximation de celle d'Einstein.**

3. On pose $g=1+\dfrac{y}{0.511}$. Comme $y\geqslant0$, on a $g\geqslant1$. Dans $[0\,;1[$, l'équation ~E(x)=y~ équivaut successivement à :

   $$\begin{align*} \dfrac{1}{\sqrt{1-x^2}} &= g \\ \sqrt{1-x^2} &= \dfrac{1}{g} \\ 1-x^2 &= \dfrac{1}{g^2} \\ x^2 &= 1-\dfrac{1}{g^2} \end{align*}$$

   Les passages à l'inverse et au carré sont des équivalences, car tous ces nombres sont strictement positifs. De plus, $0\leqslant1-\dfrac{1}{g^2}<1$. L'équation a donc une seule solution dans $[0\,;1[$ :

   $$V(y)=\sqrt{1-\dfrac{1}{g^2}}$$

   Ce nombre est compris entre ~0~ et ~1~, donc $V(y)^2\leqslant V(y)\leqslant1$, c'est-à-dire :

   $$1-\dfrac{1}{g^2}\leqslant V(y)\leqslant1$$

   Quand ~y~ tend vers $+\infty$, ~g~ tend vers $+\infty$, donc $\dfrac{1}{g^2}$ tend vers ~0~. D'après le théorème des gendarmes :

   $$\lim\limits_{y \to +\infty} V(y)=1$$

   **La droite d'équation ~x=1~, où ~x~ se lit cette fois en ordonnée, est asymptote horizontale à la courbe de ~V~ en $+\infty$.** Plus on fournit d'énergie, plus la vitesse s'approche de ~c~, sans l'atteindre.

4. On note ~x~ la valeur de ~V(y)~ pour $y=104\,500$, et $g=1+\dfrac{104\,500}{0.511}\approx204\,502$. On a $1-x^2=\dfrac{1}{g^2}$, c'est-à-dire $(1-x)(1+x)=\dfrac{1}{g^2}$. Donc :

   $$1-x=\dfrac{1}{g^2(1+x)}$$

   Or $1\leqslant1+x\leqslant2$. On passe à l'inverse, qui change l'ordre, puis on divise par ~g^2~ :

   $$\dfrac{1}{2g^2}\leqslant1-x\leqslant\dfrac{1}{g^2}$$

   Comme ~v=cx~, l'écart est $c-v=c(1-x)$. On multiplie par $c\approx3\times10^8$ :

   $$\dfrac{3\times10^8}{2g^2}\leqslant c-v\leqslant\dfrac{3\times10^8}{g^2}$$

   Or $\dfrac{3\times10^8}{g^2}\approx0.00717$. Donc **$0.0035\leqslant c-v\leqslant0.0072$, en mètres par seconde**. Il manque à ces électrons moins d'un centimètre par seconde pour atteindre la vitesse de la lumière.
