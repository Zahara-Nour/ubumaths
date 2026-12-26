On écrit l'aire de la section en fonction de l'angle, puis on étudie le signe de sa dérivée. Quand la largeur ~x~ varie aussi, on choisit d'abord le meilleur ~x~, puis le meilleur angle.

1. Chaque côté est l'hypoténuse, de longueur ~10~, d'un triangle rectangle dont un angle est ~\theta~. La section est donc formée d'un rectangle, de côtés ~10~ et $10\sin\theta$, et de deux triangles rectangles, de côtés de l'angle droit $10\cos\theta$ et $10\sin\theta$. Son aire, en cm², est :

   $$\begin{align*} A(\theta) &= 100\sin\theta+2\times\dfrac{100\sin\theta\cos\theta}{2} \\ &= 100\sin\theta\,(1+\cos\theta) \end{align*}$$

   On dérive ce produit, puis on remplace $\sin^2\theta$ par $1-\cos^2\theta$ :

   $$\begin{align*} A'(\theta) &= 100(\cos\theta\,(1+\cos\theta)-\sin^2\theta) \\ &= 100(2\cos^2\theta+\cos\theta-1) \end{align*}$$

   Le polynôme $2X^2+X-1$ a pour racines ~-1~ et $\dfrac{1}{2}$, donc :

   $$A'(\theta)=100(2\cos\theta-1)(\cos\theta+1)$$

   Sur $\left[0\,;\dfrac{\pi}{2}\right]$, $\cos\theta+1>0$, donc $A'(\theta)$ est du signe de $2\cos\theta-1$. La fonction cosinus y est strictement décroissante et $\cos\dfrac{\pi}{3}=\dfrac{1}{2}$ : $A'(\theta)$ est positif avant $\dfrac{\pi}{3}$ et négatif après.

   ```variation
   variable: \theta
   domain: 0, \pi/3, \pi/2

   sign: A'(\theta)
     0,\pi/3: +
     \pi/3: z
     \pi/3,\pi/2: -

   variation: A(\theta)
     0: 0, bottom
     \pi/3: 75\sqrt{3}, top
     \pi/2: 100, bottom
   ```

   **L'aire est maximale pour $\theta=\dfrac{\pi}{3}$. Elle vaut $100\times\dfrac{\sqrt{3}}{2}\times\dfrac{3}{2}=75\sqrt{3}$ cm², soit environ ~129.9~ cm².** C'est mieux que des côtés verticaux, qui donnent ~100~ cm².

2.
   a. Le fond a pour largeur ~30-2x~, la hauteur est $x\sin\theta$ et chaque triangle rectangle a une base de $x\cos\theta$. L'aire est donc :

      $$\begin{align*} B(x) &= (30-2x)x\sin\theta+x\cos\theta\times x\sin\theta \\ &= 30x\sin\theta-x^2\sin\theta\,(2-\cos\theta) \end{align*}$$

      Pour ~\theta~ fixé, c'est un polynôme du second degré ~ax^2+bx~, avec $a=-\sin\theta\,(2-\cos\theta)$ et $b=30\sin\theta$. Comme $\sin\theta>0$ et $2-\cos\theta>0$, on a ~a<0~. Il a donc un maximum, atteint en :

      $$x=-\dfrac{b}{2a}=\dfrac{15}{2-\cos\theta}$$

      Comme $0\leqslant\cos\theta<1$, on a $1<2-\cos\theta\leqslant2$, donc $7.5\leqslant x<15$ : cette valeur convient. Le maximum est :

      $$-\dfrac{b^2}{4a}=\dfrac{900\sin^2\theta}{4\sin\theta\,(2-\cos\theta)}=\dfrac{225\sin\theta}{2-\cos\theta}$$

   b. On cherche l'angle qui rend ce maximum le plus grand possible. On pose $g(\theta)=\dfrac{\sin\theta}{2-\cos\theta}$ sur $\left]0\,;\dfrac{\pi}{2}\right]$ :

      $$\begin{align*} g'(\theta) &= \dfrac{\cos\theta\,(2-\cos\theta)-\sin^2\theta}{(2-\cos\theta)^2} \\ &= \dfrac{2\cos\theta-1}{(2-\cos\theta)^2} \end{align*}$$

      Comme à la question 1), $g'(\theta)$ est positif avant $\dfrac{\pi}{3}$ et négatif après : $g(\theta)$ est maximal pour $\theta=\dfrac{\pi}{3}$. La largeur est alors $x=\dfrac{15}{2-\frac{1}{2}}=10$, et le fond mesure ~30-20=10~ cm. **Le meilleur pliage est bien celui des trois bandes égales, avec un angle de $\dfrac{\pi}{3}$.**

3. Le demi-cercle a pour longueur ~30~ cm. Si ~R~ est son rayon, $\pi R=30$, donc $R=\dfrac{30}{\pi}$. L'aire de la section est :

   $$\dfrac{\pi R^2}{2}=\dfrac{\pi}{2}\times\dfrac{900}{\pi^2}=\dfrac{450}{\pi}\approx143.2$$

   On compare avec le meilleur pliage :

   $$\dfrac{450}{\pi}\times\dfrac{1}{75\sqrt{3}}\approx1.10$$

   **Oui : la gouttière arrondie a une section plus grande d'environ $10\,\%$.**
