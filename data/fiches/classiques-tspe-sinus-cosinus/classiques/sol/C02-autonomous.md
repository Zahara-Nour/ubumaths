On cherche la plus petite place disponible pendant le tournant : c'est elle qui limite l'échelle.

1. La distance du point ~C~ au mur extérieur sur lequel s'appuie ~A~ est ~2.56~ m. Dans le triangle rectangle d'hypoténuse $[AC]$, c'est le côté opposé à ~\theta~, donc $\sin\theta=\dfrac{2.56}{AC}$.

   La distance du point ~C~ à l'autre mur extérieur est ~1.08~ m, mesurée parallèlement au premier mur. Dans le triangle rectangle d'hypoténuse $[CB]$, c'est le côté adjacent à ~\theta~, donc $\cos\theta=\dfrac{1.08}{CB}$.

   Le point ~C~ est sur $[AB]$, donc ~AB=AC+CB~ :

   $$L(\theta)=\dfrac{2.56}{\sin\theta}+\dfrac{1.08}{\cos\theta}$$

2. On dérive ~L~ avec la dérivée de $\dfrac{1}{u}$, qui est $-\dfrac{u'}{u^2}$ :

   $$\begin{align*} L'(\theta) &= -\dfrac{2.56\cos\theta}{\sin^2\theta}+\dfrac{1.08\sin\theta}{\cos^2\theta} \\ &= \dfrac{1.08\sin^3\theta-2.56\cos^3\theta}{\sin^2\theta\cos^2\theta} \end{align*}$$

   Le dénominateur est strictement positif, donc $L'(\theta)$ est du signe de $N(\theta)=1.08\sin^3\theta-2.56\cos^3\theta$.

   Sur $\left]0\,;\dfrac{\pi}{2}\right[$, la fonction sinus est positive et strictement croissante, donc $\sin^3\theta$ est strictement croissante. La fonction cosinus est positive et strictement décroissante, donc $-\cos^3\theta$ est strictement croissante. Par somme, ~N~ est strictement croissante.

   Par définition, $\cos\theta_0=0.6$ et $\sin\theta_0=0.8$. Donc :

   $$\begin{align*} N(\theta_0) &= 1.08\times0.512-2.56\times0.216 \\ &= 0.55296-0.55296=0 \end{align*}$$

   Ainsi $L'(\theta)$ est négatif avant $\theta_0$ et positif après.

   ```variation
   variable: \theta
   domain: 0, \theta_0, \pi/2

   sign: L'(\theta)
     0: ||
     0,\theta_0: -
     \theta_0: z
     \theta_0,\pi/2: +
     \pi/2: ||

   variation: L(\theta)
     0: ||, right, +inf, top
     \theta_0: 5, bottom
     \pi/2: ||, left, +inf, top
   ```

   À chaque borne, un des deux dénominateurs, $\sin\theta$ ou $\cos\theta$, tend vers ~0~ en restant strictement positif, donc $L(\theta)$ tend vers $+\infty$. **La fonction ~L~ atteint son minimum en $\theta_0$**, et :

   $$L(\theta_0)=\dfrac{2.56}{0.8}+\dfrac{1.08}{0.6}=3.2+1.8=5$$

   **Ce minimum est ~5~ mètres**, pour un angle d'environ ~0.927~ radian, soit $53.1^\circ$.

3. Pour un angle ~\theta~ donné, la place disponible est $L(\theta)$. L'échelle, de longueur $\ell$, doit tenir pour **tous** les angles : elle passe si et seulement si $\ell\leqslant L(\theta)$ pour tout ~\theta~ de $\left]0\,;\dfrac{\pi}{2}\right[$. C'est donc le minimum de ~L~ qui décide. **La plus longue échelle qui passe à plat mesure ~5~ mètres.**

4. L'échelle inclinée est l'hypoténuse d'un triangle rectangle dont un côté est vertical et mesure ~2.40~ m. Vue de dessus, d'après le théorème de Pythagore, elle a pour longueur $\sqrt{\ell^2-2.4^2}$. Elle tourne comme une échelle à plat de cette longueur, donc elle passe si et seulement si $\sqrt{\ell^2-5.76}\leqslant5$.

   Pour $\ell=5.50$ : $\sqrt{30.25-5.76}=\sqrt{24.49}\approx4.95$. **L'échelle de ~5.50~ m passe**, alors qu'à plat elle resterait bloquée.

   Tous les nombres étant positifs, la condition s'écrit $\ell^2\leqslant30.76$, c'est-à-dire $\ell\leqslant\sqrt{30.76}$. Or $\sqrt{30.76}\approx5.546$. On arrondit par défaut, sinon l'échelle serait trop longue : **la longueur maximale est ~5.54~ m, au centimètre près**.
