On coince $\sin x$ entre deux quantités en comparant des aires, puis une corde et un arc. Le quotient $\dfrac{\sin x}{x}$ se rapproche alors de ~1~, et la dérivée du sinus s'en déduit.

1. La calculatrice, en radians, donne environ ~0.958851~ pour ~x=0.5~, ~0.998334~ pour ~x=0.1~ et ~0.999983~ pour ~x=0.01~. Le quotient semble se rapprocher de **~1~**.

2.
   a. Dans le triangle $OIM$, la base $[OI]$ mesure ~1~ et la hauteur issue de $M$ est $MH=\sin x$. L'aire est donc $\dfrac{1\times\sin x}{2}=\dfrac{\sin x}{2}$.

   b. Le disque de rayon ~1~ a pour aire $\pi$. Par proportionnalité, l'aire du secteur d'angle ~x~ est $\pi\times\dfrac{x}{2\pi}=\dfrac{x}{2}$.

   c. Les points $H$ et $M$ ont la même abscisse, $I$ et $T$ aussi : les droites $(HM)$ et $(IT)$ sont toutes les deux perpendiculaires à $(OI)$, donc parallèles. D'après le théorème de Thalès dans le triangle $OIT$ :

      $$\dfrac{OH}{OI}=\dfrac{HM}{IT}\text{, soit }\dfrac{\cos x}{1}=\dfrac{\sin x}{IT}$$

      Donc $IT=\dfrac{\sin x}{\cos x}$. Le triangle $OIT$ est rectangle en $I$ : son aire est $\dfrac{OI\times IT}{2}=\dfrac{\sin x}{2\cos x}$.

   d. Le triangle $OIM$ est contenu dans le secteur. Tous les points du disque ont une abscisse inférieure ou égale à ~1~, donc le secteur est contenu dans le triangle $OIT$. Ainsi :

      $$\dfrac{\sin x}{2}<\dfrac{x}{2}<\dfrac{\sin x}{2\cos x}$$

      On multiplie par ~2~ : $\sin x<x<\dfrac{\sin x}{\cos x}$. Comme ~x>0~, la première inégalité donne $\dfrac{\sin x}{x}<1$. Comme $\cos x>0$, la seconde donne $x\cos x<\sin x$, donc $\cos x<\dfrac{\sin x}{x}$. **L'encadrement est démontré.**

3.
   a. Avec $I(1\,;0)$ et $M(\cos x\,;\sin x)$ :

      $$\begin{align*} IM^2 &= (\cos x-1)^2+\sin^2x \\ &= \cos^2x+\sin^2x-2\cos x+1 \\ &= 2-2\cos x \end{align*}$$

      Le rayon vaut ~1~, donc l'arc mesure ~x~ et $IM\leqslant x$. Les deux nombres sont positifs, donc $IM^2\leqslant x^2$, c'est-à-dire $2-2\cos x\leqslant x^2$. On obtient $\cos x\geqslant1-\dfrac{x^2}{2}$.

   b. On a $1-\dfrac{x^2}{2}\leqslant\cos x<\dfrac{\sin x}{x}<1$, ce qui donne le premier encadrement. On multiplie par ~x~, qui est positif : $x-\dfrac{x^3}{2}<\sin x<x$. Donc :

      $$0<x-\sin x<\dfrac{x^3}{2}$$

      Pour ~x=0.1~, $\dfrac{x^3}{2}=0.0005$ : en remplaçant $\sin0.1$ par ~0.1~, on se trompe de **moins de ~0.0005~**.

   c. Quand ~x~ se rapproche de ~0~, $1-\dfrac{x^2}{2}$ se rapproche de ~1~. Le quotient est compris entre ce nombre et ~1~, donc il se rapproche de **~1~**. Comme $\sin(-x)=-\sin x$ :

      $$\dfrac{\sin(-x)}{-x}=\dfrac{-\sin x}{-x}=\dfrac{\sin x}{x}$$

      Le quotient est le même pour ~x~ et pour ~-x~ : il se rapproche aussi de ~1~ quand ~x~ est négatif.

4.
   a. Comme $\sin0=0$, le taux de variation de la fonction sinus entre ~0~ et ~h~ est $\dfrac{\sin h-\sin0}{h}=\dfrac{\sin h}{h}$. D'après la question 3) c), il se rapproche de ~1~ quand ~h~ se rapproche de ~0~. **La fonction sinus est dérivable en ~0~, de nombre dérivé ~1~.** La tangente a pour équation ~y=x~.

   b. Pour ~h~ dans $\left]0\,;\dfrac{\pi}{2}\right[$, $1-\dfrac{h^2}{2}\leqslant\cos h\leqslant1$, donc $-\dfrac{h^2}{2}\leqslant\cos h-1\leqslant0$. On divise par ~h>0~ :

      $$-\dfrac{h}{2}\leqslant\dfrac{\cos h-1}{h}\leqslant0$$

      Comme $\cos(-h)=\cos h$, remplacer ~h~ par ~-h~ change le quotient en son opposé, compris entre ~0~ et $\dfrac{h}{2}$. Dans les deux cas, le quotient se rapproche de **~0~** quand ~h~ se rapproche de ~0~.

5.
   a. D'un côté, $\sin\left(\dfrac{\pi}{6}+\dfrac{\pi}{3}\right)=\sin\dfrac{\pi}{2}=1$. De l'autre :

      $$\begin{align*} &\sin\dfrac{\pi}{6}\cos\dfrac{\pi}{3}+\cos\dfrac{\pi}{6}\sin\dfrac{\pi}{3} \\ &=\dfrac{1}{2}\times\dfrac{1}{2}+\dfrac{\sqrt{3}}{2}\times\dfrac{\sqrt{3}}{2} \\ &=\dfrac{1}{4}+\dfrac{3}{4}=1 \end{align*}$$

   b. On remplace $\sin(a+h)$ par son expression et on regroupe les termes en $\sin a$ :

      $$\begin{align*} &\dfrac{\sin(a+h)-\sin a}{h} \\ &=\dfrac{\sin a\cos h+\cos a\sin h-\sin a}{h} \\ &=\dfrac{\sin a\,(\cos h-1)+\cos a\sin h}{h} \\ &=\sin a\times\dfrac{\cos h-1}{h}+\cos a\times\dfrac{\sin h}{h} \end{align*}$$

   c. Quand ~h~ se rapproche de ~0~, $\dfrac{\cos h-1}{h}$ se rapproche de ~0~ et $\dfrac{\sin h}{h}$ de ~1~. Le taux de variation se rapproche donc de $\sin a\times0+\cos a\times1=\cos a$, pour tout réel ~a~. **La dérivée de la fonction sinus est la fonction cosinus.**

      Au point d'abscisse $\dfrac{\pi}{3}$, la pente de la tangente est $\cos\dfrac{\pi}{3}=\dfrac{1}{2}$ et l'ordonnée du point est $\sin\dfrac{\pi}{3}=\dfrac{\sqrt{3}}{2}$. Une équation est :

      $$y=\dfrac{1}{2}\left(x-\dfrac{\pi}{3}\right)+\dfrac{\sqrt{3}}{2}$$

6.
   a. ~180~ degrés correspondent à $\pi$ radians, donc $1^\circ$ correspond à $x=\dfrac{\pi}{180}\approx0.017453$. L'écart entre ~x~ et $\sin x$ est inférieur à $\dfrac{x^3}{2}\approx0.0000027$. Donc $\sin1^\circ\approx0.01745$ à ~10^{-5}~ près. La calculatrice affiche $\sin1^\circ\approx0.017452$.

   b. Pour passer des radians aux degrés, on multiplie par $\dfrac{180}{\pi}$.

      - Objet : $\dfrac{1}{60}\approx0.0167$ rad, soit environ **$0.95^\circ$**. Un mètre vu à soixante mètres donne un angle d'environ un degré.
      - Lune : $\dfrac{3474}{384400}\approx0.0090$ rad, soit environ **$0.52^\circ$**.

   c. L'angle de ~x~ degrés mesure $t=\dfrac{\pi x}{180}$ radians, donc $s(x)=\sin t$. Pour $x\neq0$, on a $x=\dfrac{180}{\pi}t$, donc :

      $$\dfrac{s(x)}{x}=\dfrac{\pi}{180}\times\dfrac{\sin t}{t}$$

      Quand ~x~ se rapproche de ~0~, ~t~ aussi, donc ce quotient se rapproche de **$\dfrac{\pi}{180}$**, et non de ~1~. En degrés, le facteur $\dfrac{\pi}{180}$ apparaîtrait dans la dérivée du sinus. En radians, il disparaît : la dérivée du sinus est simplement le cosinus.
