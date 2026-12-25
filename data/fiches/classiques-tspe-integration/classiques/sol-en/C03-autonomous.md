The volume involves $\dfrac{1}{x^2}$, whose integral remains bounded. The surface involves $\dfrac{1}{x}$, whose integral is a logarithm.

1. At ~x~, the cross-section is a disc of radius $\dfrac{1}{x}$, so $S(x)=\dfrac{\pi}{x^2}$, a continuous function on $[1\,;a]$. Thus:

   $$V(a)=\pi\left[-\dfrac{1}{x}\right]_1^a=\pi\left(1-\dfrac{1}{a}\right)$$

   As ~a~ tends to $+\infty$, $\dfrac{1}{a}$ tends to ~0~. **The volume of the whole horn is $\pi$ dm³: $\pi$ litres of paint are needed, that is about ~3.14~ litres.**

2. We have $f'(x)=-\dfrac{1}{x^2}$, so $1+(f'(x))^2=1+\dfrac{1}{x^4}$. For $x\geqslant1$, $0<\dfrac{1}{x^4}\leqslant1$. The square root function is increasing, so $1\leqslant\sqrt{1+(f'(x))^2}\leqslant\sqrt{2}$. We multiply by $\dfrac{1}{x}$, which is strictly positive:

   $$\dfrac{1}{x}\leqslant f(x)\sqrt{1+(f'(x))^2}\leqslant\dfrac{\sqrt{2}}{x}$$

   These inequalities hold for every ~x~ in $[1\,;a]$, with ~1<a~, and the functions are continuous: we may integrate from ~1~ to ~a~. Since $\displaystyle\int_1^a\dfrac{1}{x}\,\mathrm{d}x=\ln(a)$, we obtain, multiplying by $2\pi$: **$2\pi\ln(a)\leqslant A(a)\leqslant2\pi\sqrt{2}\ln(a)$**.

   Now $2\pi\ln(a)$ tends to $+\infty$ as ~a~ tends to $+\infty$. By comparison, **$A(a)$ tends to $+\infty$**.

   A coat of constant thickness needs a volume of paint proportional to the area, so an infinite one. When the horn is full, the coat inside does not have a constant thickness: it does not exceed the radius $\dfrac{1}{x}$, which tends to ~0~. **The paint is thinner and thinner, and a finite volume is enough. There is no contradiction**: an area and a volume cannot be compared.

3. The three functions are continuous and positive on $[1\,;a]$. Antiderivatives of $\dfrac{1}{x}$, $\dfrac{1}{x^2}$ and $\dfrac{1}{\sqrt{x}}$ are $\ln(x)$, $-\dfrac{1}{x}$ and $2\sqrt{x}$. The areas under the curves are, in the order ~f~, ~g~, ~h~:

   $$\begin{align*} \left[\ln(x)\right]_1^a &= \ln(a) \\ \left[-\dfrac{1}{x}\right]_1^a &= 1-\dfrac{1}{a} \\ \left[2\sqrt{x}\right]_1^a &= 2\sqrt{a}-2 \end{align*}$$

   The volume for ~f~ is that of question 1). For ~g~ then ~h~, the cross-sections have areas $\dfrac{\pi}{x^4}$ and $\dfrac{\pi}{x}$, with antiderivatives $-\dfrac{\pi}{3x^3}$ and $\pi\ln(x)$. The volumes are:

   $$\begin{align*} \left[-\dfrac{\pi}{3x^3}\right]_1^a &= \dfrac{\pi}{3}\left(1-\dfrac{1}{a^3}\right) \\ \left[\pi\ln(x)\right]_1^a &= \pi\ln(a) \end{align*}$$

   As ~a~ tends to $+\infty$, $\ln(a)$ and $\sqrt{a}$ tend to $+\infty$, while $\dfrac{1}{a}$ and $\dfrac{1}{a^3}$ tend to ~0~. Hence the limits:

   | function | limit of the area | limit of the volume |
   | --- | --- | --- |
   | $f$ | $+\infty$ | $\pi$ |
   | $g$ | $1$ | $\dfrac{\pi}{3}$ |
   | $h$ | $+\infty$ | $+\infty$ |

   **The three functions tend to ~0~, but not at the same speed.** For ~g~, the fastest, the area and the volume are finite. For ~h~, the slowest, they are infinite. **In between, ~f~ gives an infinite area and a finite volume.**
