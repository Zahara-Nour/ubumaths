L'exponentielle fixe la hauteur des oscillations, le cosinus fixe leur rythme.

1. Pour tout $t\geqslant0$, $-1\leqslant\cos(2.4t)\leqslant1$. On multiplie par $10\mathrm{e}^{-0.7t}$, qui est strictement positif :

   $$-10\mathrm{e}^{-0.7t}\leqslant y(t)\leqslant10\mathrm{e}^{-0.7t}$$

   Quand ~t~ tend vers $+\infty$, $-0.7t$ tend vers $-\infty$, donc $\mathrm{e}^{-0.7t}$ tend vers ~0~. D'après le théorème des gendarmes, **$y(t)$ tend vers ~0~**. La caisse revient vers sa position d'équilibre.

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
   a. On pose $N(\theta)=7\cos\theta+24\sin\theta$.

      **Sur $\left[0\,;\dfrac{\pi}{2}\right]$**, $\cos\theta$ et $\sin\theta$ sont positifs ou nuls, et jamais nuls en même temps. Donc $N(\theta)>0$.

      **Sur $\left[\dfrac{\pi}{2}\,;\pi\right]$**, $N'(\theta)=-7\sin\theta+24\cos\theta$. Ici $\sin\theta\geqslant0$ et $\cos\theta\leqslant0$, et ils ne sont jamais nuls en même temps. Donc $N'(\theta)<0$ : ~N~ est strictement décroissante. Elle est continue, avec $N\left(\dfrac{\pi}{2}\right)=24>0$ et $N(\pi)=-7<0$. D'après le corollaire du théorème des valeurs intermédiaires, elle s'annule une seule fois.

      **L'équation a donc une unique solution $\theta_0$ dans $[0\,;\pi]$**, et $N(\theta)$ est positif avant $\theta_0$, négatif après.

      On sait que $\cos(\theta+\pi)=-\cos\theta$ et $\sin(\theta+\pi)=-\sin\theta$, donc $N(\theta+\pi)=-N(\theta)$. Sur $[\pi\,;2\pi]$, l'unique solution est $\theta_0+\pi$. **Les solutions dans $[0\,;2\pi]$ sont $\theta_0$ et $\theta_0+\pi$.**

      Pour calculer $\theta_0$, on remplace $\cos\theta_0$ par $-\dfrac{24}{7}\sin\theta_0$ dans $\cos^2\theta_0+\sin^2\theta_0=1$ : $\dfrac{625}{49}\sin^2\theta_0=1$. Le sinus est positif sur $[0\,;\pi]$, donc $\sin\theta_0=\dfrac{7}{25}$ et $\cos\theta_0=-\dfrac{24}{25}$. La calculatrice donne $\theta_0\approx2.858$.
   b. On dérive le produit :

      $$\begin{align*} y'(t) &= -7\mathrm{e}^{-0.7t}\cos(2.4t) \\ &\ -24\mathrm{e}^{-0.7t}\sin(2.4t) \\ &= -\mathrm{e}^{-0.7t}N(2.4t) \end{align*}$$

      Donc $y'(t)$ est du signe contraire de $N(2.4t)$. Quand ~t~ parcourt $[0\,;T]$, $2.4t$ parcourt $[0\,;2\pi]$. La dérivée s'annule en $t_1=\dfrac{\theta_0}{2.4}\approx1.19$ et en $t_2=\dfrac{\theta_0+\pi}{2.4}\approx2.50$. D'après la question 2) a), $N(2.4t)$ est positif avant $t_1$, négatif entre $t_1$ et $t_2$, et positif après $t_2$.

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

      Les valeurs sont arrondies au centième. Avec $T\approx2.62$ et $\cos\theta_0=-0.96$ :

      $$\begin{align*} y(t_1) &= -9.6\mathrm{e}^{-0.7t_1}\approx-4.17 \\ y(t_2) &= 9.6\mathrm{e}^{-0.7t_2}\approx1.67 \\ y(T) &= 10\mathrm{e}^{-0.7T}\approx1.60 \end{align*}$$

      Attention : le maximum en $t_2$ n'est pas sur la courbe orange. La courbe de ~y~ la touche quand $\cos(2.4t)=1$, donc en ~T~, un peu après $t_2$.

3. On a $2.4\times\dfrac{T}{2}=\pi$ et $0.7\times\dfrac{T}{2}=\dfrac{7}{10}\times\dfrac{5\pi}{12}=\dfrac{7\pi}{24}$. Donc :

   $$\begin{align*} y\left(t+\dfrac{T}{2}\right) &= 10\mathrm{e}^{-0.7t-\frac{7\pi}{24}}\cos(2.4t+\pi) \\ &= -\mathrm{e}^{-\frac{7\pi}{24}}\,y(t) \end{align*}$$

   **Quand $y(t)$ n'est pas nul, le quotient est constant : il vaut $-\mathrm{e}^{-\frac{7\pi}{24}}\approx-0.400$.**

   La dérivée vérifie la même relation. Elle s'annule donc en $t_1$, puis toutes les $\dfrac{T}{2}$ secondes, en changeant de signe à chaque fois : les extremums sont espacés de $\dfrac{T}{2}\approx1.31$ s. **D'un extremum au suivant, l'écart change de signe et sa hauteur est multipliée par ~0.4~ environ : elle perd $60\,\%$.**

4. On a $1$ mm $=0.1$ cm. D'après la question 1), $\left|y(t)\right|\leqslant10\mathrm{e}^{-0.7t}$. Il suffit donc que $10\mathrm{e}^{-0.7t}\leqslant0.1$ :

   $$\begin{align*} \mathrm{e}^{-0.7t} &\leqslant 0.01 \\ -0.7t &\leqslant \ln(0.01) \\ t &\geqslant \dfrac{\ln(100)}{0.7} \end{align*}$$

   Or $\dfrac{\ln(100)}{0.7}\approx6.58$. **À partir de ~6.6~ secondes, l'écart reste inférieur à ~1~ mm.**
