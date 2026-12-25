Le volume fait intervenir $\dfrac{1}{x^2}$, dont l'intégrale reste bornée. La surface fait intervenir $\dfrac{1}{x}$, dont l'intégrale est un logarithme.

1. À l'abscisse ~x~, la section est un disque de rayon $\dfrac{1}{x}$, donc $S(x)=\dfrac{\pi}{x^2}$, une fonction continue sur $[1\,;a]$. Ainsi :

   $$V(a)=\pi\left[-\dfrac{1}{x}\right]_1^a=\pi\left(1-\dfrac{1}{a}\right)$$

   Quand ~a~ tend vers $+\infty$, $\dfrac{1}{a}$ tend vers ~0~. **Le volume de la trompette entière est $\pi$ dm³ : il faut $\pi$ litres de peinture, soit environ ~3.14~ litres.**

2. On a $f'(x)=-\dfrac{1}{x^2}$, donc $1+(f'(x))^2=1+\dfrac{1}{x^4}$. Pour $x\geqslant1$, $0<\dfrac{1}{x^4}\leqslant1$. La fonction racine carrée est croissante, donc $1\leqslant\sqrt{1+(f'(x))^2}\leqslant\sqrt{2}$. On multiplie par $\dfrac{1}{x}$, qui est strictement positif :

   $$\dfrac{1}{x}\leqslant f(x)\sqrt{1+(f'(x))^2}\leqslant\dfrac{\sqrt{2}}{x}$$

   Ces inégalités sont vraies pour tout ~x~ de $[1\,;a]$, avec ~1<a~, et les fonctions sont continues : on peut intégrer de ~1~ à ~a~. Comme $\displaystyle\int_1^a\dfrac{1}{x}\,\mathrm{d}x=\ln(a)$, on obtient, en multipliant par $2\pi$ : **$2\pi\ln(a)\leqslant A(a)\leqslant2\pi\sqrt{2}\ln(a)$**.

   Or $2\pi\ln(a)$ tend vers $+\infty$ quand ~a~ tend vers $+\infty$. Par comparaison, **$A(a)$ tend vers $+\infty$**.

   Une couche d'épaisseur constante demande un volume de peinture proportionnel à l'aire, donc infini. Quand la trompette est pleine, la couche intérieure n'a pas une épaisseur constante : elle ne dépasse pas le rayon $\dfrac{1}{x}$, qui tend vers ~0~. **La peinture est de plus en plus mince, et un volume fini suffit. Il n'y a pas de contradiction** : une aire et un volume ne se comparent pas.

3. Les trois fonctions sont continues et positives sur $[1\,;a]$. Des primitives de $\dfrac{1}{x}$, $\dfrac{1}{x^2}$ et $\dfrac{1}{\sqrt{x}}$ sont $\ln(x)$, $-\dfrac{1}{x}$ et $2\sqrt{x}$. Les aires sous les courbes sont, dans l'ordre ~f~, ~g~, ~h~ :

   $$\begin{align*} \left[\ln(x)\right]_1^a &= \ln(a) \\ \left[-\dfrac{1}{x}\right]_1^a &= 1-\dfrac{1}{a} \\ \left[2\sqrt{x}\right]_1^a &= 2\sqrt{a}-2 \end{align*}$$

   Le volume pour ~f~ est celui de la question 1). Pour ~g~ puis ~h~, les sections ont pour aires $\dfrac{\pi}{x^4}$ et $\dfrac{\pi}{x}$, dont des primitives sont $-\dfrac{\pi}{3x^3}$ et $\pi\ln(x)$. Les volumes sont :

   $$\begin{align*} \left[-\dfrac{\pi}{3x^3}\right]_1^a &= \dfrac{\pi}{3}\left(1-\dfrac{1}{a^3}\right) \\ \left[\pi\ln(x)\right]_1^a &= \pi\ln(a) \end{align*}$$

   Quand ~a~ tend vers $+\infty$, $\ln(a)$ et $\sqrt{a}$ tendent vers $+\infty$, $\dfrac{1}{a}$ et $\dfrac{1}{a^3}$ tendent vers ~0~. D'où les limites :

   | fonction | limite de l'aire | limite du volume |
   | --- | --- | --- |
   | $f$ | $+\infty$ | $\pi$ |
   | $g$ | $1$ | $\dfrac{\pi}{3}$ |
   | $h$ | $+\infty$ | $+\infty$ |

   **Les trois fonctions tendent vers ~0~, mais pas à la même vitesse.** Pour ~g~, la plus rapide, l'aire et le volume sont finis. Pour ~h~, la plus lente, ils sont infinis. **Entre les deux, ~f~ donne une aire infinie et un volume fini.**
