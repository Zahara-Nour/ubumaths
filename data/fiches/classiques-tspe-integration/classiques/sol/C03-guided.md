Le volume fait intervenir $\dfrac{1}{x^2}$, dont l'intégrale reste bornée. La surface fait intervenir $\dfrac{1}{x}$, dont l'intégrale est un logarithme.

1.
   a. **La section est un disque de rayon $f(x)=\dfrac{1}{x}$**, donc $S(x)=\dfrac{\pi}{x^2}$, une fonction continue sur $[1\,;a]$. Ainsi :

      $$V(a)=\pi\displaystyle\int_1^a\dfrac{1}{x^2}\,\mathrm{d}x=\pi\left[-\dfrac{1}{x}\right]_1^a$$

      Ce crochet vaut $-\dfrac{1}{a}+1$.

      **C'est bien $V(a)=\pi\left(1-\dfrac{1}{a}\right)$.**
   b. Quand ~a~ tend vers $+\infty$, $\dfrac{1}{a}$ tend vers ~0~. **Le volume de la trompette entière est $\pi$ dm³**, c'est-à-dire $\pi$ litres. Comme $\pi<3.15$, **~3.15~ litres suffisent**, bien que la trompette soit infiniment longue.

2.
   a. On a $f'(x)=-\dfrac{1}{x^2}$, donc $1+(f'(x))^2=1+\dfrac{1}{x^4}$. Pour $x\geqslant1$, on a $x^4\geqslant1$, donc $0<\dfrac{1}{x^4}\leqslant1$ et $1\leqslant1+\dfrac{1}{x^4}\leqslant2$. La fonction racine carrée est croissante : **$1\leqslant\sqrt{1+(f'(x))^2}\leqslant\sqrt{2}$**.
   b. Pour tout ~x~ de $[1\,;a]$, on multiplie par $\dfrac{1}{x}$, qui est strictement positif :

      $$\dfrac{1}{x}\leqslant f(x)\sqrt{1+(f'(x))^2}\leqslant\dfrac{\sqrt{2}}{x}$$

      Ces fonctions sont continues et ~1<a~ : on peut intégrer ces inégalités de ~1~ à ~a~. Or $\displaystyle\int_1^a\dfrac{1}{x}\,\mathrm{d}x=\ln(a)-\ln(1)=\ln(a)$. On multiplie par $2\pi$ : **$2\pi\ln(a)\leqslant A(a)\leqslant2\pi\sqrt{2}\ln(a)$**.

      Quand ~a~ tend vers $+\infty$, $2\pi\ln(a)$ tend vers $+\infty$. Par comparaison, **$A(a)$ tend vers $+\infty$** : la surface de la trompette est infinie.

3. **Une couche d'épaisseur constante demande un volume de peinture proportionnel à l'aire** : pour une aire infinie, aucune quantité ne suffit.

   À l'intérieur, la couche n'a pas une épaisseur constante. Elle ne peut pas dépasser le rayon de la trompette, $\dfrac{1}{x}$, qui tend vers ~0~. **Au loin, la peinture est de plus en plus mince : c'est pour cela qu'un volume fini suffit.** Il n'y a pas de contradiction : une aire et un volume ne se comparent pas.

4.
   a. On a $\ln(10^{28})=28\ln(10)$. D'après la question 2) b) :

      $$56\pi\ln(10)\leqslant A(10^{28})\leqslant56\pi\sqrt{2}\ln(10)$$

      Or $56\pi\ln(10)\approx405.1$ et $56\pi\sqrt{2}\ln(10)\approx572.9$. **L'aire est donc comprise entre ~405~ et ~573~ dm².** Comme ~1~ m² vaut ~100~ dm², **c'est moins de ~6~ m²** : la surface d'un petit tapis, pour une trompette plus longue que l'Univers observable.
   b. On a ~100~ m² $=10^4$ dm². D'après la question 2) b), il suffit que $2\pi\ln(a)>10^4$. Avec $a=10^n$, $\ln(a)=n\ln(10)$, et la condition devient :

      $$n>\dfrac{10^4}{2\pi\ln(10)}\approx691.2$$

      **L'entier ~n=692~ convient** : pour $a=10^{692}$, l'aire dépasse ~100~ m² à coup sûr.

5. Les trois fonctions sont continues et positives sur $[1\,;a]$. Des primitives de $\dfrac{1}{x}$, $\dfrac{1}{x^2}$ et $\dfrac{1}{\sqrt{x}}$ sont $\ln(x)$, $-\dfrac{1}{x}$ et $2\sqrt{x}$. Les aires sous les courbes sont, dans l'ordre ~f~, ~g~, ~h~ :

   $$\begin{align*} \left[\ln(x)\right]_1^a &= \ln(a) \\ \left[-\dfrac{1}{x}\right]_1^a &= 1-\dfrac{1}{a} \\ \left[2\sqrt{x}\right]_1^a &= 2\sqrt{a}-2 \end{align*}$$

   Le volume pour ~f~ est celui de la question 1). Pour ~g~ puis ~h~, les sections ont pour aires $\dfrac{\pi}{x^4}$ et $\dfrac{\pi}{x}$, dont des primitives sont $-\dfrac{\pi}{3x^3}$ et $\pi\ln(x)$. Les volumes sont :

   $$\begin{align*} \left[-\dfrac{\pi}{3x^3}\right]_1^a &= \dfrac{\pi}{3}\left(1-\dfrac{1}{a^3}\right) \\ \left[\pi\ln(x)\right]_1^a &= \pi\ln(a) \end{align*}$$

   Le tableau complété est donc :

   | fonction | aire sous la courbe | volume |
   | --- | --- | --- |
   | $f$ | $\ln(a)$ | $\pi\left(1-\dfrac{1}{a}\right)$ |
   | $g$ | $1-\dfrac{1}{a}$ | $\dfrac{\pi}{3}\left(1-\dfrac{1}{a^3}\right)$ |
   | $h$ | $2\sqrt{a}-2$ | $\pi\ln(a)$ |

   Quand ~a~ tend vers $+\infty$, les limites sont :

   | fonction | aire sous la courbe | volume |
   | --- | --- | --- |
   | $f$ | $+\infty$ | $\pi$ |
   | $g$ | $1$ | $\dfrac{\pi}{3}$ |
   | $h$ | $+\infty$ | $+\infty$ |

   **Les trois fonctions tendent vers ~0~, mais les résultats diffèrent** : pour ~g~, l'aire et le volume sont finis ; pour ~h~, ils sont infinis. **Entre les deux, ~f~ donne une aire infinie et un volume fini.** Tout dépend de la vitesse à laquelle la fonction tend vers ~0~.
