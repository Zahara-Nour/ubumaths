On coince $\sin x$ entre deux quantités en comparant des aires, puis une corde et un arc. Le quotient $\dfrac{\sin x}{x}$ se rapproche alors de ~1~, et la dérivée du sinus s'en déduit.

1. **Triangle $OIM$.** Sa base est $OI=1$ et sa hauteur $MH=\sin x$ : son aire est $\dfrac{\sin x}{2}$.

   **Secteur $OIM$.** Le disque a pour aire $\pi$, pour un angle de $2\pi$. Par proportionnalité, l'aire du secteur est $\pi\times\dfrac{x}{2\pi}=\dfrac{x}{2}$.

   **Triangle $OIT$.** Les droites $(HM)$ et $(IT)$ sont perpendiculaires à $(OI)$, donc parallèles. D'après le théorème de Thalès, $\dfrac{OH}{OI}=\dfrac{HM}{IT}$, soit $\cos x=\dfrac{\sin x}{IT}$. Donc $IT=\dfrac{\sin x}{\cos x}$, et l'aire du triangle, rectangle en $I$, est $\dfrac{\sin x}{2\cos x}$.

   Le triangle $OIM$ est contenu dans le secteur. Les points du disque ont une abscisse inférieure ou égale à ~1~, donc le secteur est contenu dans le triangle $OIT$. En doublant les aires :

   $$\sin x<x<\dfrac{\sin x}{\cos x}$$

   Comme ~x>0~, la première inégalité donne $\dfrac{\sin x}{x}<1$. Comme $\cos x>0$, la seconde donne $x\cos x<\sin x$, donc $\cos x<\dfrac{\sin x}{x}$. **Donc $\cos x<\dfrac{\sin x}{x}<1$.**

2. Avec $I(1\,;0)$ et $M(\cos x\,;\sin x)$ :

   $$\begin{align*} IM^2 &= (\cos x-1)^2+\sin^2x \\ &= \cos^2x+\sin^2x-2\cos x+1 \\ &= 2-2\cos x \end{align*}$$

   Le segment est plus court que l'arc, de longueur ~x~ car le rayon vaut ~1~. Donc $IM^2\leqslant x^2$, c'est-à-dire $2-2\cos x\leqslant x^2$, et $\cos x\geqslant1-\dfrac{x^2}{2}$.

   D'après la question 1), $1-\dfrac{x^2}{2}<\dfrac{\sin x}{x}<1$. On multiplie par ~x>0~ : $x-\dfrac{x^3}{2}<\sin x<x$, donc :

   $$0<x-\sin x<\dfrac{x^3}{2}$$

   Pour ~x=0.1~, $\dfrac{x^3}{2}=0.0005$ : l'erreur est **inférieure à ~0.0005~**.

3.
   a. Comme $\sin0=0$, le taux de variation entre ~0~ et ~h~ est $\dfrac{\sin h}{h}$. Pour ~h~ positif et proche de ~0~, il est compris entre $1-\dfrac{h^2}{2}$ et ~1~ : il se rapproche de ~1~. De plus $\dfrac{\sin(-h)}{-h}=\dfrac{-\sin h}{-h}=\dfrac{\sin h}{h}$ : le résultat est le même pour ~h~ négatif. **La fonction sinus est dérivable en ~0~, de nombre dérivé ~1~**, et la tangente a pour équation ~y=x~.

   b. Pour ~h~ dans $\left]0\,;\dfrac{\pi}{2}\right[$, $-\dfrac{h^2}{2}\leqslant\cos h-1\leqslant0$. On divise par ~h>0~ :

      $$-\dfrac{h}{2}\leqslant\dfrac{\cos h-1}{h}\leqslant0$$

      Le quotient se rapproche donc de ~0~. Comme $\cos(-h)=\cos h$, remplacer ~h~ par ~-h~ le change en son opposé : il se rapproche aussi de ~0~ pour ~h~ négatif.

      Soit ~a~ un réel et $h\neq0$. Avec la formule admise :

      $$\begin{align*} &\dfrac{\sin(a+h)-\sin a}{h} \\ &=\dfrac{\sin a\cos h+\cos a\sin h-\sin a}{h} \\ &=\sin a\times\dfrac{\cos h-1}{h}+\cos a\times\dfrac{\sin h}{h} \end{align*}$$

      Quand ~h~ se rapproche de ~0~, ce nombre se rapproche de $\sin a\times0+\cos a\times1=\cos a$. **La dérivée de la fonction sinus est la fonction cosinus.**

      En $\dfrac{\pi}{3}$, la pente est $\cos\dfrac{\pi}{3}=\dfrac{1}{2}$ et l'ordonnée est $\dfrac{\sqrt{3}}{2}$. La tangente a pour équation :

      $$y=\dfrac{1}{2}\left(x-\dfrac{\pi}{3}\right)+\dfrac{\sqrt{3}}{2}$$

4.
   a. La longueur d'un arc est le produit du rayon par l'angle en radians, donc l'angle est d'environ $\dfrac{\ell}{D}$ radians. Pour la Lune, $\dfrac{3474}{384400}\approx0.0090$ rad. On multiplie par $\dfrac{180}{\pi}$ : on voit la Lune sous un angle d'environ **$0.52^\circ$**.

   b. L'angle de ~x~ degrés mesure $t=\dfrac{\pi x}{180}$ radians, donc $s(x)=\sin t$ et, pour $x\neq0$ :

      $$\dfrac{s(x)}{x}=\dfrac{\pi}{180}\times\dfrac{\sin t}{t}$$

      Quand ~x~ se rapproche de ~0~, ~t~ aussi, donc ce quotient se rapproche de **$\dfrac{\pi}{180}$**, et non de ~1~. En degrés, ce facteur apparaîtrait dans la dérivée du sinus. En radians, il disparaît : la dérivée est simplement le cosinus.
