La boule flotte quand l'eau déplacée a la même masse qu'elle : cela donne une équation dont l'inconnue est la hauteur sous l'eau. On prouve qu'elle a au plus une solution, puis on l'encadre.

1. **L'équation.** La boule a une masse de $\dfrac{4}{3}\pi d$ kg. L'eau déplacée a pour volume $\dfrac{\pi h^2(3-h)}{3}$ dm³, donc sa masse, en kilogrammes, est le même nombre. D'après le principe d'Archimède, ces deux masses sont égales :

   $$\dfrac{\pi h^2(3-h)}{3}=\dfrac{4\pi d}{3}$$

   On multiplie par ~3~ et on divise par $\pi$ : **~h^2(3-h)=4d~**.

   **Les variations.** Pour tout ~h~ de $[0\,;2]$, on pose ~f(h)=h^2(3-h)=3h^2-h^3~. La fonction ~f~ est un polynôme, donc elle est dérivable sur $[0\,;2]$, et :

   $$f'(h)=6h-3h^2=3h(2-h)$$

   Pour tout ~h~ de $]0\,;2[$, ~h>0~ et ~2-h>0~, donc $f'(h)>0$. La fonction ~f~ est strictement croissante sur $[0\,;2]$, de ~f(0)=0~ à ~f(2)=4~. Elle est aussi continue, car elle est dérivable.

   **Le nombre de solutions.**

   - Si ~0<d<1~, alors ~4d~ est strictement compris entre ~f(0)=0~ et ~f(2)=4~. D'après le théorème des valeurs intermédiaires, dans le cas strictement monotone, l'équation a **une unique solution**, et elle est dans $]0\,;2[$ : la boule flotte dans une seule position.
   - Si ~d=1~, l'équation est ~f(h)=4~ : elle a **une unique solution, ~h=2~**. La boule est tout entière sous l'eau, juste sous la surface.
   - Si ~d>1~, alors ~4d>4~. Or ~4~ est le maximum de ~f~ : il n'y a **aucune solution**. Même tout entière sous l'eau, la boule ne déplace pas assez d'eau : elle coule.

2. Comme ~0<0.6<1~, l'équation ~f(h)=2.4~ a une unique solution $\alpha$. On l'encadre par balayage :

   - ~f(1.1)=2.299~ et ~f(1.2)=2.592~, donc $1.1<\alpha<1.2$ ;
   - $f(1.13)\approx2.388$ et $f(1.14)\approx2.417$, donc $1.13<\alpha<1.14$ ;
   - $f(1.135)\approx2.4025$, donc $1.13<\alpha<1.135$.

   En centimètres, la hauteur sous l'eau est comprise entre ~11.3~ et ~11.35~. **Au millimètre près, ~11.3~ cm de la boule de pin sont sous l'eau**, sur une hauteur totale de ~20~ cm.

3. Pour tout ~h~ de $[0\,;2]$, le nombre ~2-h~ est aussi dans $[0\,;2]$, et :

   $$\begin{align*} f(2-h) &= (2-h)^2(3-(2-h)) \\ &= (4-4h+h^2)(1+h) \\ &= 4+4h-4h-4h^2+h^2+h^3 \\ &= 4-3h^2+h^3 \end{align*}$$

   Or ~f(h)=3h^2-h^3~. Donc **~f(2-h)=4-f(h)~**.

   **Les deux boules.** Soit ~h~ la hauteur sous l'eau de la première boule : ~f(h)=4d~. Alors ~f(2-h)=4-4d=4(1-d)~. Le nombre ~2-h~ est donc la solution de l'équation pour la seconde boule, et cette solution est unique, car ~0<1-d<1~. **La seconde boule a une hauteur ~2-h~ sous l'eau : ce qui dépasse de l'une est ce qui est sous l'eau pour l'autre.**

   **Le cas ~d=0.4~.** Comme ~0.4=1-0.6~, la hauteur sous l'eau est $2-\alpha$. On a $1.13<\alpha<1.135$, donc $0.865<2-\alpha<0.87$. **Environ ~8.7~ cm de cette boule sont sous l'eau.**

4. On remplace ~h~ par ~xR~, avec $x\in[0\,;2]$, dans le volume de la partie sous l'eau :

   $$\begin{align*} \dfrac{\pi h^2(3R-h)}{3} &= \dfrac{\pi x^2R^2(3R-xR)}{3} \\ &= \dfrac{\pi R^3x^2(3-x)}{3} \end{align*}$$

   La masse de la boule est $\dfrac{4}{3}\pi R^3d$ kg. Le principe d'Archimède donne :

   $$\dfrac{\pi R^3x^2(3-x)}{3}=\dfrac{4\pi R^3d}{3}$$

   On multiplie par ~3~ et on divise par $\pi R^3$ : ~x^2(3-x)=4d~. C'est l'équation de la question 1), et elle ne contient plus ~R~. Le nombre ~x~ est donc le même pour toutes les boules de même matière. La proportion de la hauteur qui est sous l'eau est $\dfrac{h}{2R}=\dfrac{x}{2}$ : **elle ne dépend pas de ~R~**.

   **La boule de pin de ~50~ cm de rayon.** Pour le pin, $x=\alpha$, donc la hauteur sous l'eau est $50\alpha$ cm. Comme $1.13<\alpha<1.135$, on a $56.5<50\alpha<56.75$. **Environ ~57~ cm de cette boule sont sous l'eau**, sur une hauteur totale de ~1~ m.
