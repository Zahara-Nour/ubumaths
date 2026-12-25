We study Einstein's formula very close to ~x=1~, then very close to ~x=0~, and finally read it the other way round: from the energy to the speed.

1. As ~x~ tends to ~1~ with ~x<1~, the number ~1-x^2~ tends to ~0~ while remaining strictly positive. Setting $X=1-x^2$, since $\sqrt{X}$ tends to ~0~ as ~X~ tends to ~0~, the denominator $\sqrt{1-x^2}$ tends to ~0~ while remaining strictly positive. So its reciprocal tends to $+\infty$. By the rules for operations on limits:

   $$\lim\limits_{x \to 1,\ x<1} E(x)=+\infty$$

   Moreover, ~x^2~ tends to ~1~, so **~C(x)~ tends to $\dfrac{0.511}{2}=0.2555$**.

   **The line with equation ~x=1~ is a vertical asymptote to the curve of ~E~.** As the speed approaches ~c~, the energy needed exceeds any number fixed in advance: no finite energy gives the electron the speed ~c~. The classical formula does not reveal this obstacle.

   ```courbe
   x: 0 ; 1.1
   y: 0 ; 3
   grille: 0.2 ; 0.5
   E(x) = 0.511*(1/sqrt(1-x^2)-1)   bleu
   C(x) = 0.511*x^2/2   rouge pointillé
   asymptotes: x=1
   axes: x = v/c ; y = energy (MeV)
   description: The curves of E, in blue, and of C, dotted in red, almost coincide near 0. Near x = 1, the curve of E climbs along its vertical asymptote, while that of C stays low and goes past x = 1.
   ```

   In blue, the curve of ~E~; in dotted red, that of ~C~, which carries on past ~x=1~.

2. As ~x~ tends to ~0~, ~E(x)~ and ~C(x)~ both tend to ~0~: the quotient is an indeterminate form of the type “$\dfrac{0}{0}$”. We rewrite it. For $0<x<1$, let $s=\sqrt{1-x^2}$. Then $1-s^2=x^2$, and:

   $$\begin{align*} \dfrac{1}{s}-1 &= \dfrac{1-s}{s} \\ &= \dfrac{(1-s)(1+s)}{s(1+s)} \\ &= \dfrac{x^2}{s(1+s)} \end{align*}$$

   So $E(x)=\dfrac{0.511\,x^2}{s(1+s)}$. We divide by $C(x)=\dfrac{0.511\,x^2}{2}$, which is not zero:

   $$\dfrac{E(x)}{C(x)}=\dfrac{2}{s(1+s)}$$

   It remains to find the limit of ~s~. We have $0<s<1$, so $s^2\leqslant s$, that is $1-x^2\leqslant s\leqslant1$. As ~x~ tends to ~0~, ~1-x^2~ tends to ~1~. By the squeeze theorem, ~s~ tends to ~1~. Then $s(1+s)$ tends to ~2~ and, by the quotient rule for limits:

   $$\lim\limits_{x \to 0,\ x>0} \dfrac{E(x)}{C(x)}=1$$

   **At low speeds, the classical formula is a very good approximation of Einstein's.**

3. Let $g=1+\dfrac{y}{0.511}$. Since $y\geqslant0$, we have $g\geqslant1$. In $[0\,;1[$, the equation ~E(x)=y~ is successively equivalent to:

   $$\begin{align*} \dfrac{1}{\sqrt{1-x^2}} &= g \\ \sqrt{1-x^2} &= \dfrac{1}{g} \\ 1-x^2 &= \dfrac{1}{g^2} \\ x^2 &= 1-\dfrac{1}{g^2} \end{align*}$$

   Taking reciprocals and squaring are equivalences here, because all these numbers are strictly positive. Moreover, $0\leqslant1-\dfrac{1}{g^2}<1$. So the equation has exactly one solution in $[0\,;1[$:

   $$V(y)=\sqrt{1-\dfrac{1}{g^2}}$$

   This number is between ~0~ and ~1~, so $V(y)^2\leqslant V(y)\leqslant1$, that is:

   $$1-\dfrac{1}{g^2}\leqslant V(y)\leqslant1$$

   As ~y~ tends to $+\infty$, ~g~ tends to $+\infty$, so $\dfrac{1}{g^2}$ tends to ~0~. By the squeeze theorem:

   $$\lim\limits_{y \to +\infty} V(y)=1$$

   **The line with equation ~x=1~, where ~x~ is now read on the vertical axis, is a horizontal asymptote to the curve of ~V~ at $+\infty$.** The more energy we supply, the closer the speed gets to ~c~, without reaching it.

4. Let ~x~ be the value of ~V(y)~ for $y=104\,500$, and $g=1+\dfrac{104\,500}{0.511}\approx204\,502$. We have $1-x^2=\dfrac{1}{g^2}$, that is $(1-x)(1+x)=\dfrac{1}{g^2}$. So:

   $$1-x=\dfrac{1}{g^2(1+x)}$$

   But $1\leqslant1+x\leqslant2$. We take reciprocals, which reverses the order, then divide by ~g^2~:

   $$\dfrac{1}{2g^2}\leqslant1-x\leqslant\dfrac{1}{g^2}$$

   Since ~v=cx~, the difference is $c-v=c(1-x)$. We multiply by $c\approx3\times10^8$:

   $$\dfrac{3\times10^8}{2g^2}\leqslant c-v\leqslant\dfrac{3\times10^8}{g^2}$$

   But $\dfrac{3\times10^8}{g^2}\approx0.00717$. So **$0.0035\leqslant c-v\leqslant0.0072$, in metres per second**. These electrons are less than one centimetre per second short of the speed of light.
