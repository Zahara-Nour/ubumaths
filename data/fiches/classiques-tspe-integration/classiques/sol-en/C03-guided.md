The volume involves $\dfrac{1}{x^2}$, whose integral remains bounded. The surface involves $\dfrac{1}{x}$, whose integral is a logarithm.

1.
   a. **The cross-section is a disc of radius $f(x)=\dfrac{1}{x}$**, so $S(x)=\dfrac{\pi}{x^2}$, a continuous function on $[1\,;a]$. Thus:

      $$V(a)=\pi\displaystyle\int_1^a\dfrac{1}{x^2}\,\mathrm{d}x=\pi\left[-\dfrac{1}{x}\right]_1^a$$

      This bracket is equal to $-\dfrac{1}{a}+1$.

      **This is indeed $V(a)=\pi\left(1-\dfrac{1}{a}\right)$.**
   b. As ~a~ tends to $+\infty$, $\dfrac{1}{a}$ tends to ~0~. **The volume of the whole horn is $\pi$ dm³**, that is $\pi$ litres. Since $\pi<3.15$, **~3.15~ litres are enough**, although the horn is infinitely long.

2.
   a. We have $f'(x)=-\dfrac{1}{x^2}$, so $1+(f'(x))^2=1+\dfrac{1}{x^4}$. For $x\geqslant1$, we have $x^4\geqslant1$, so $0<\dfrac{1}{x^4}\leqslant1$ and $1\leqslant1+\dfrac{1}{x^4}\leqslant2$. The square root function is increasing: **$1\leqslant\sqrt{1+(f'(x))^2}\leqslant\sqrt{2}$**.
   b. For every ~x~ in $[1\,;a]$, we multiply by $\dfrac{1}{x}$, which is strictly positive:

      $$\dfrac{1}{x}\leqslant f(x)\sqrt{1+(f'(x))^2}\leqslant\dfrac{\sqrt{2}}{x}$$

      These functions are continuous and ~1<a~: we may integrate these inequalities from ~1~ to ~a~. Now $\displaystyle\int_1^a\dfrac{1}{x}\,\mathrm{d}x=\ln(a)-\ln(1)=\ln(a)$. We multiply by $2\pi$: **$2\pi\ln(a)\leqslant A(a)\leqslant2\pi\sqrt{2}\ln(a)$**.

      As ~a~ tends to $+\infty$, $2\pi\ln(a)$ tends to $+\infty$. By comparison, **$A(a)$ tends to $+\infty$**: the surface of the horn is infinite.

3. **A coat of constant thickness needs a volume of paint proportional to the area**: for an infinite area, no amount is enough.

   Inside, the coat does not have a constant thickness. It cannot exceed the radius of the horn, $\dfrac{1}{x}$, which tends to ~0~. **Far away, the paint is thinner and thinner: this is why a finite volume is enough.** There is no contradiction: an area and a volume cannot be compared.

4.
   a. We have $\ln(10^{28})=28\ln(10)$. By question 2) b):

      $$56\pi\ln(10)\leqslant A(10^{28})\leqslant56\pi\sqrt{2}\ln(10)$$

      Now $56\pi\ln(10)\approx405.1$ and $56\pi\sqrt{2}\ln(10)\approx572.9$. **So the area is between ~405~ and ~573~ dm².** Since ~1~ m² is ~100~ dm², **this is less than ~6~ m²**: the area of a small rug, for a horn longer than the observable Universe.
   b. We have ~100~ m² $=10^4$ dm². By question 2) b), it is enough that $2\pi\ln(a)>10^4$. With $a=10^n$, $\ln(a)=n\ln(10)$, and the condition becomes:

      $$n>\dfrac{10^4}{2\pi\ln(10)}\approx691.2$$

      **The integer ~n=692~ is suitable**: for $a=10^{692}$, the area certainly exceeds ~100~ m².

5. The three functions are continuous and positive on $[1\,;a]$. Antiderivatives of $\dfrac{1}{x}$, $\dfrac{1}{x^2}$ and $\dfrac{1}{\sqrt{x}}$ are $\ln(x)$, $-\dfrac{1}{x}$ and $2\sqrt{x}$. The areas under the curves are, in the order ~f~, ~g~, ~h~:

   $$\begin{align*} \left[\ln(x)\right]_1^a &= \ln(a) \\ \left[-\dfrac{1}{x}\right]_1^a &= 1-\dfrac{1}{a} \\ \left[2\sqrt{x}\right]_1^a &= 2\sqrt{a}-2 \end{align*}$$

   The volume for ~f~ is that of question 1). For ~g~ then ~h~, the cross-sections have areas $\dfrac{\pi}{x^4}$ and $\dfrac{\pi}{x}$, with antiderivatives $-\dfrac{\pi}{3x^3}$ and $\pi\ln(x)$. The volumes are:

   $$\begin{align*} \left[-\dfrac{\pi}{3x^3}\right]_1^a &= \dfrac{\pi}{3}\left(1-\dfrac{1}{a^3}\right) \\ \left[\pi\ln(x)\right]_1^a &= \pi\ln(a) \end{align*}$$

   So the completed table is:

   | function | area under the curve | volume |
   | --- | --- | --- |
   | $f$ | $\ln(a)$ | $\pi\left(1-\dfrac{1}{a}\right)$ |
   | $g$ | $1-\dfrac{1}{a}$ | $\dfrac{\pi}{3}\left(1-\dfrac{1}{a^3}\right)$ |
   | $h$ | $2\sqrt{a}-2$ | $\pi\ln(a)$ |

   As ~a~ tends to $+\infty$, the limits are:

   | function | area under the curve | volume |
   | --- | --- | --- |
   | $f$ | $+\infty$ | $\pi$ |
   | $g$ | $1$ | $\dfrac{\pi}{3}$ |
   | $h$ | $+\infty$ | $+\infty$ |

   **The three functions tend to ~0~, but the results differ**: for ~g~, the area and the volume are finite; for ~h~, they are infinite. **In between, ~f~ gives an infinite area and a finite volume.** Everything depends on how fast the function tends to ~0~.
