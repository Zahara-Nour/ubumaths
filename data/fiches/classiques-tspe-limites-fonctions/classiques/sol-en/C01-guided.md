We study Einstein's formula very close to ~x=1~, then very close to ~x=0~, and finally read it the other way round: from the energy to the speed.

1.
   a. We calculate each value with a calculator.

      | $x$ | $E(x)$ | $C(x)$ |
      | --- | --- | --- |
      | $0.1$ | $0.00257$ | $0.00256$ |
      | $0.5$ | $0.0791$ | $0.0639$ |
      | $0.9$ | $0.661$ | $0.207$ |
      | $0.99$ | $3.11$ | $0.250$ |
      | $0.999$ | $10.9$ | $0.255$ |

   b. The two formulae seem to agree **at low speeds**: for ~x=0.1~, the energies are almost equal. For ~x=0.9~, Einstein's is already three times larger.

2.
   a. Since $0\leqslant a<b<1$, we have $a^2<b^2<1$, so $1-a^2>1-b^2>0$. The square root function is strictly increasing, so $\sqrt{1-a^2}>\sqrt{1-b^2}>0$. The reciprocal function is strictly decreasing on $]0\,;+\infty[$:

      $$\dfrac{1}{\sqrt{1-a^2}}<\dfrac{1}{\sqrt{1-b^2}}$$

      We subtract ~1~, then multiply by ~0.511~, which is positive: ~E(a)<E(b)~. So **the function ~E~ is strictly increasing on $[0\,;1[$**.
   b. As ~x~ tends to ~1~ with ~x<1~, the number ~1-x^2~ tends to ~0~ while remaining strictly positive. Setting $X=1-x^2$, since $\sqrt{X}$ tends to ~0~ as ~X~ tends to ~0~, the denominator $\sqrt{1-x^2}$ tends to ~0~ while remaining strictly positive. So its reciprocal tends to $+\infty$. By the rules for operations on limits:

      $$\lim\limits_{x \to 1,\ x<1} E(x)=+\infty$$

      **The line with equation ~x=1~ is a vertical asymptote to the curve of ~E~.**
   c. **No.** For every speed less than ~c~, the energy is a finite number. But as the speed approaches ~c~, the energy needed exceeds any number fixed in advance. No finite energy gives the speed ~c~.
   d. As ~x~ tends to ~1~, ~x^2~ tends to ~1~. By the product rule for limits, **~C(x)~ tends to $\dfrac{0.511}{2}=0.2555$**. This is a finite limit: the classical formula does not see the obstacle. It suggests that a little more than ~0.2555~ MeV is enough to overtake light.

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

3.
   a. We use a common denominator, then multiply top and bottom by ~1+s~, which is not zero:

      $$\begin{align*} \dfrac{1}{s}-1 &= \dfrac{1-s}{s} \\ &= \dfrac{(1-s)(1+s)}{s(1+s)} \\ &= \dfrac{1-s^2}{s(1+s)} \end{align*}$$

      But $s^2=1-x^2$, so $1-s^2=x^2$. We do obtain $\dfrac{1}{s}-1=\dfrac{x^2}{s(1+s)}$.
   b. Since $0<x<1$, we have $0<1-x^2<1$, so $0<s<1$. We multiply $s<1$ by ~s~, which is positive: $s^2<s$, that is $1-x^2<s$. Hence $1-x^2\leqslant s\leqslant1$.

      As ~x~ tends to ~0~, ~1-x^2~ tends to ~1~. By the squeeze theorem, **~s~ tends to ~1~**.
   c. By question 3) a), $E(x)=\dfrac{0.511\,x^2}{s(1+s)}$. We divide by $C(x)=\dfrac{0.511\,x^2}{2}$, which is not zero:

      $$\dfrac{E(x)}{C(x)}=\dfrac{2}{s(1+s)}$$

      As ~x~ tends to ~0~, ~s~ tends to ~1~, so $s(1+s)$ tends to ~2~. By the quotient rule for limits:

      $$\lim\limits_{x \to 0,\ x>0} \dfrac{E(x)}{C(x)}=1$$

      Written directly with ~x~, this limit was an indeterminate form of the type “$\dfrac{0}{0}$”. **At low speeds, the classical formula is a very good approximation of Einstein's.**

4.
   a. In $[0\,;1[$, the equation ~E(x)=y~ is successively equivalent to:

      $$\begin{align*} \dfrac{1}{\sqrt{1-x^2}}-1 &= \dfrac{y}{0.511} \\ \dfrac{1}{\sqrt{1-x^2}} &= g \\ \sqrt{1-x^2} &= \dfrac{1}{g} \\ 1-x^2 &= \dfrac{1}{g^2} \\ x^2 &= 1-\dfrac{1}{g^2} \end{align*}$$

      Taking reciprocals and squaring are equivalences here, because all these numbers are strictly positive. Since $y\geqslant0$, we have $g\geqslant1$, so $0\leqslant1-\dfrac{1}{g^2}<1$. So the equation has exactly one solution in $[0\,;1[$: **$V(y)=\sqrt{1-\dfrac{1}{g^2}}$**.
   b. The number ~V(y)~ is between ~0~ and ~1~, so $V(y)^2\leqslant V(y)$. Hence:

      $$1-\dfrac{1}{g^2}\leqslant V(y)\leqslant1$$

      As ~y~ tends to $+\infty$, ~g~ tends to $+\infty$, so $\dfrac{1}{g^2}$ tends to ~0~. By the squeeze theorem:

      $$\lim\limits_{y \to +\infty} V(y)=1$$

      **The line with equation ~x=1~, where ~x~ is now read on the vertical axis, is a horizontal asymptote to the curve of ~V~ at $+\infty$.** The more energy we supply, the closer the speed gets to ~c~, without reaching it.
   c. For ~y=0.511~, we have ~g=2~, so:

      $$V(0.511)=\sqrt{1-\dfrac{1}{4}}=\dfrac{\sqrt{3}}{2}\approx0.866$$

      With the classical formula, $\dfrac{0.511\,x^2}{2}=0.511$ gives ~x^2=2~, so $x=\sqrt{2}\approx1.41$. The electron would travel **faster than light**, which is impossible: at this energy, the classical formula is no longer suitable.

5.
   a. $g=1+\dfrac{104\,500}{0.511}\approx204\,502$. For ~V(y)~, the calculator displays ~1~, or a number such as ~0.999999999988~ if it shows enough digits. It cannot measure the difference accurately.
   b. By question 4) a), $1-x^2=\dfrac{1}{g^2}$, that is $(1-x)(1+x)=\dfrac{1}{g^2}$. We divide by ~1+x~, which is not zero:

      $$1-x=\dfrac{1}{g^2(1+x)}$$

      But $0\leqslant x\leqslant1$, so $1\leqslant1+x\leqslant2$. We take reciprocals, which reverses the order, then divide by ~g^2~:

      $$\dfrac{1}{2g^2}\leqslant1-x\leqslant\dfrac{1}{g^2}$$

   c. Since ~v=cx~, the difference is $c-v=c(1-x)$. So:

      $$\dfrac{3\times10^8}{2g^2}\leqslant c-v\leqslant\dfrac{3\times10^8}{g^2}$$

      With $g\approx204\,502$, we calculate $\dfrac{3\times10^8}{g^2}\approx0.00717$. So **$0.0035\leqslant c-v\leqslant0.0072$, in metres per second**. These electrons are less than one centimetre per second short of the speed of light. Since ~1+x~ is very close to ~2~, the actual difference is very close to the smaller value, about ~0.0036~ m/s.
