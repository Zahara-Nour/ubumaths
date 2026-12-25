L'exponentielle fixe la hauteur des oscillations, le cosinus fixe leur rythme. On étudie d'abord la hauteur, puis les variations.

1.
   a. Pour tout $t\geqslant0$, $-1\leqslant\cos(2.4t)\leqslant1$. On multiplie par $10\mathrm{e}^{-0.7t}$, qui est strictement positif : **$-10\mathrm{e}^{-0.7t}\leqslant y(t)\leqslant10\mathrm{e}^{-0.7t}$**.

      Quand ~t~ tend vers $+\infty$, $-0.7t$ tend vers $-\infty$, donc $\mathrm{e}^{-0.7t}$ tend vers ~0~. Les deux bornes tendent vers ~0~. D'après le théorème des gendarmes :

      $$\lim\limits_{t \to +\infty} y(t)=0$$

      La caisse revient vers sa position d'équilibre.
   b. Comme $10\mathrm{e}^{-0.7t}$ n'est pas nul, l'égalité équivaut à $\cos(2.4t)=1$, c'est-à-dire $2.4t=2n\pi$, avec ~n~ entier naturel car $t\geqslant0$. Donc :

      $$t=\dfrac{2n\pi}{2.4}=n\times\dfrac{5\pi}{6}=nT$$

      **La courbe de ~y~ rencontre celle de $t\mapsto10\mathrm{e}^{-0.7t}$ aux instants ~0~, ~T~, ~2T~, etc.**, avec $T\approx2.62$ s.
   c. On a $2.4T=2\pi$, donc $\cos(2.4(t+T))=\cos(2.4t+2\pi)=\cos(2.4t)$. Ainsi :

      $$\begin{align*} y(t+T) &= 10\mathrm{e}^{-0.7(t+T)}\cos(2.4t) \\ &= \mathrm{e}^{-0.7T}\times10\mathrm{e}^{-0.7t}\cos(2.4t) \\ &= \mathrm{e}^{-0.7T}y(t) \end{align*}$$

      **$\mathrm{e}^{-0.7T}\approx0.160$.** Toutes les ~T~ secondes, l'écart est multiplié par ~0.16~ environ. **La fonction ~y~ n'est pas périodique** : $y(0)=10$, et $y(t)$ tend vers ~0~, alors qu'une fonction périodique reprendrait sans fin la valeur ~10~.

      ```courbe
      x: 0 ; 6
      y: -11 ; 11
      grille: 1 ; 5
      f(x) = 10*e^(-0.7*x)*cos(2.4*x)   bleu
      g(x) = 10*e^(-0.7*x)   orange pointillé
      h(x) = -10*e^(-0.7*x)   orange pointillé
      axes: x = temps (s) ; y = écart (cm)
      description: La courbe de y, en bleu, oscille entre les deux courbes en orange pointillé, symétriques par rapport à l'axe des abscisses, qui se rapprochent de cet axe. Les oscillations deviennent très petites après 4 secondes.
      ```

      En bleu, la courbe de ~y~ ; en orange pointillé, les deux courbes qui l'encadrent.

2.
   a. On dérive le produit de $u(t)=10\mathrm{e}^{-0.7t}$ par $v(t)=\cos(2.4t)$, avec $u'(t)=-7\mathrm{e}^{-0.7t}$ et $v'(t)=-2.4\sin(2.4t)$ :

      $$\begin{align*} y'(t) &= -7\mathrm{e}^{-0.7t}\cos(2.4t) \\ &\ -24\mathrm{e}^{-0.7t}\sin(2.4t) \end{align*}$$

      On met $-\mathrm{e}^{-0.7t}$ en facteur :

      $$y'(t)=-\mathrm{e}^{-0.7t}\,(7\cos(2.4t)+24\sin(2.4t))$$
   b. **Sur $\left[0\,;\dfrac{\pi}{2}\right]$**, $\cos\theta$ et $\sin\theta$ sont positifs ou nuls, et jamais nuls en même temps. Donc $N(\theta)>0$.

      **Sur $\left[\dfrac{\pi}{2}\,;\pi\right]$**, $N'(\theta)=-7\sin\theta+24\cos\theta$. Ici $\sin\theta\geqslant0$ et $\cos\theta\leqslant0$, et ils ne sont jamais nuls en même temps. Donc $N'(\theta)<0$ : ~N~ est strictement décroissante. Elle est continue, avec $N\left(\dfrac{\pi}{2}\right)=24>0$ et $N(\pi)=-7<0$. D'après le corollaire du théorème des valeurs intermédiaires, elle s'annule une seule fois sur cet intervalle.

      **Sur $[0\,;\pi]$, ~N~ s'annule donc une seule fois, en $\theta_0$. $N(\theta)$ est strictement positif avant $\theta_0$ et strictement négatif après.**
   c. L'égalité $N(\theta_0)=0$ donne $\cos\theta_0=-\dfrac{24}{7}\sin\theta_0$. On remplace dans $\cos^2\theta_0+\sin^2\theta_0=1$ :

      $$\begin{align*} \left(\dfrac{576}{49}+1\right)\sin^2\theta_0 &= 1 \\ \sin^2\theta_0 &= \dfrac{49}{625} \end{align*}$$

      Comme $\theta_0$ est dans $[0\,;\pi]$, son sinus est positif : **$\sin\theta_0=\dfrac{7}{25}$**. Donc $\cos\theta_0=-\dfrac{24}{7}\times\dfrac{7}{25}$, c'est-à-dire **$\cos\theta_0=-\dfrac{24}{25}$**. La touche $\cos^{-1}$ de la calculatrice, en radians, donne **$\theta_0\approx2.858$**.

3.
   a. On sait que $\cos(\theta+\pi)=-\cos\theta$ et $\sin(\theta+\pi)=-\sin\theta$, donc **$N(\theta+\pi)=-N(\theta)$**. Sur $[\pi\,;2\pi]$, ~N~ s'annule donc une seule fois, en $\theta_0+\pi$ : elle est négative avant et positive après.

      Quand ~t~ parcourt $[0\,;T]$, $\theta=2.4t$ parcourt $[0\,;2\pi]$. L'exponentielle ne s'annule pas, donc $y'(t)=0$ équivaut à $N(2.4t)=0$, c'est-à-dire $2.4t=\theta_0$ ou $2.4t=\theta_0+\pi$. Or $\dfrac{\pi}{2.4}=\dfrac{5\pi}{12}=\dfrac{T}{2}$. **Les deux solutions sont $t_1=\dfrac{\theta_0}{2.4}$ et $t_2=t_1+\dfrac{T}{2}$.** On trouve $t_1\approx1.19$ et $t_2\approx2.50$.
   b. Le nombre $y'(t)$ est du signe contraire de $N(2.4t)$.

      ```variation
      variable: t
      domain: 0, t_1, t_2, T

      sign: y'(t)
        0,t_1: -
        t_1: z
        t_1,t_2: +
        t_2: z
        t_2,T: -

      variation: y(t)
        0: 10, top
        t_1: -4.17, bottom
        t_2: 1.67, top
        T: 1.60, bottom
      ```

      Les valeurs sont arrondies au centième : $t_1\approx1.19$, $t_2\approx2.50$ et $T\approx2.62$. Comme $\cos\theta_0=-0.96$ :

      $$\begin{align*} y_1 &= y(t_1)=-9.6\mathrm{e}^{-0.7t_1}\approx-4.17 \\ y_2 &= y(t_2)=9.6\mathrm{e}^{-0.7t_2}\approx1.67 \\ y(T) &= 10\mathrm{e}^{-0.7T}\approx1.60 \end{align*}$$

   c. **Non.** D'après la question 1) b), les deux courbes se rencontrent en ~t=0~ puis en ~t=T~, mais pas en $t_2$, qui est strictement compris entre ~0~ et ~T~. Le maximum est atteint un peu avant : ~2.50~ s au lieu de ~2.62~ s. D'ailleurs, $y'(T)=-7\mathrm{e}^{-0.7T}$ n'est pas nul. C'est aussi la pente de la courbe de $t\mapsto10\mathrm{e}^{-0.7t}$ en ~T~ : **les deux courbes y ont la même tangente, qui n'est pas horizontale**.

4.
   a. On a $2.4\times\dfrac{T}{2}=\pi$ et $0.7\times\dfrac{T}{2}=\dfrac{7}{10}\times\dfrac{5\pi}{12}=\dfrac{7\pi}{24}$. Donc :

      $$\begin{align*} y\left(t+\dfrac{T}{2}\right) &= 10\mathrm{e}^{-0.7t-\frac{7\pi}{24}}\cos(2.4t+\pi) \\ &= -q\times10\mathrm{e}^{-0.7t}\cos(2.4t) \\ &= -q\,y(t) \end{align*}$$

      **$q\approx0.400$.** Les extremums sont espacés de $\dfrac{T}{2}\approx1.31$ s. À chaque fois, l'écart change de signe et **sa hauteur est multipliée par ~0.4~ environ : elle perd $60\,\%$**. Le troisième extremum vaut ainsi environ ~-0.67~ cm.
   b. On a $1$ mm $=0.1$ cm. D'après la question 1) a), $\left|y(t)\right|\leqslant10\mathrm{e}^{-0.7t}$. Il suffit donc que $10\mathrm{e}^{-0.7t}\leqslant0.1$ :

      $$\begin{align*} \mathrm{e}^{-0.7t} &\leqslant 0.01 \\ -0.7t &\leqslant \ln(0.01) \\ t &\geqslant \dfrac{\ln(100)}{0.7} \end{align*}$$

      Or $\dfrac{\ln(100)}{0.7}\approx6.58$. **À partir de ~6.6~ secondes, l'écart reste inférieur à ~1~ mm.**

5.
   a. Entre ~0~ et $t_1$, ~y~ décroît de ~10~ à $y_1$, qui est négatif : la distance est **$10-y_1=10+\left|y_1\right|$**, soit environ ~14.2~ cm. Entre $t_1$ et $t_2$, ~y~ croît de $y_1$ à $y_2$, de signes contraires : la distance est **$\left|y_1\right|+\left|y_2\right|$**, soit environ ~5.8~ cm.
   b. Deux extremums successifs sont de signes contraires, donc la distance entre deux extremums est la somme de leurs valeurs absolues. Jusqu'au ~n~-ième, la distance parcourue est :

      $$10+\left|y_1\right|+(\left|y_1\right|+\left|y_2\right|)+\ldots+(\left|y_{n-1}\right|+\left|y_n\right|)$$

      Chaque valeur absolue y figure deux fois, sauf la dernière. De plus, la suite $(\left|y_n\right|)$ est géométrique de raison ~q~, donc $\left|y_n\right|=q^{n-1}\left|y_1\right|$. La distance est donc bien :

      $$10+2\left|y_1\right|\left(1+q+\ldots+q^{n-2}\right)+q^{n-1}\left|y_1\right|$$

      La somme entre parenthèses est égale à $\dfrac{1-q^{n-1}}{1-q}$. Comme $0<q<1$, $q^{n-1}$ tend vers ~0~ quand ~n~ tend vers $+\infty$. La distance tend donc vers :

      $$10+\dfrac{2\left|y_1\right|}{1-q}\approx23.9$$

      **La caisse parcourt au total environ ~23.9~ cm.** D'après la formule, elle oscille une infinité de fois, et pourtant la distance totale est finie.

6. On part de la question 2) a) :

   $$y'(t)=\mathrm{e}^{-0.7t}\,(-7\cos(2.4t)-24\sin(2.4t))$$

   On dérive ce produit. Pour alléger, on note $C=\cos(2.4t)$ et $S=\sin(2.4t)$. La dérivée de ~C~ est $-2.4S$, celle de ~S~ est $2.4C$ :

   $$\begin{align*} y''(t) &= \mathrm{e}^{-0.7t}(4.9C+16.8S) \\ &\ +\mathrm{e}^{-0.7t}(16.8S-57.6C) \\ &= \mathrm{e}^{-0.7t}(-52.7C+33.6S) \end{align*}$$

   De plus :

   $$\begin{align*} 1.4y'(t) &= \mathrm{e}^{-0.7t}(-9.8C-33.6S) \\ 6.25y(t) &= \mathrm{e}^{-0.7t}\times62.5C \end{align*}$$

   On additionne. Le coefficient de ~C~ est $-52.7-9.8+62.5=0$ et celui de ~S~ est $33.6-33.6=0$. **Donc $y''(t)+1.4y'(t)+6.25y(t)=0$ pour tout $t\geqslant0$.**
