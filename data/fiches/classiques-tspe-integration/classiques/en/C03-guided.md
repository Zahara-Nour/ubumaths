In the 17th century, Torricelli studies an astonishing, infinitely long solid: **Gabriel's horn**. Let ~f~ be the function defined on $[1\,;+\infty[$ by $f(x)=\dfrac{1}{x}$. Its curve is rotated about the ~x~-axis. The figure shows the profile of the horn, from ~x=1~ to ~x=8~. One unit represents ~1~ dm.

```courbe
x: -1 ; 8
y: -2 ; 2
grille: 1 ; 1
f(x) = 1/x sur [1 ; 20]   bleu
g(x) = -1/x sur [1 ; 20]   bleu
aire: f ; g ; 1 ; 8
taille: moyenne
description: Profile of the horn: the curves y = 1/x and y = -1/x for x from 1 to 8, symmetrical about the x-axis. The region between them, shaded, gets thinner and thinner to the right.
```

**The volume of such a solid of revolution.** We cut it into thin slices, perpendicular to the ~x~-axis. At ~x~, a slice of very small thickness $\Delta x$ has a volume of about $S(x)\times\Delta x$, where $S(x)$ is the area of the cross-section. As with the rectangles under a curve, we accept that the volume between ~1~ and ~a~ on the ~x~-axis, with ~a>1~, is:

$$V(a)=\displaystyle\int_1^a S(x)\,\mathrm{d}x$$

1. The volume of the horn.
   a. What is the cross-section at ~x~? Show that $V(a)=\pi\left(1-\dfrac{1}{a}\right)$.
   b. The volume of the whole horn is the limit of $V(a)$ as ~a~ tends to $+\infty$. Calculate it. Are ~3.15~ litres of paint enough to fill it?
2. The surface of the horn. We accept that the area of its surface between ~1~ and ~a~ on the horizontal axis is:

   $$A(a)=2\pi\displaystyle\int_1^a f(x)\sqrt{1+(f'(x))^2}\,\mathrm{d}x$$

   a. Show that, for every $x\geqslant1$, $1\leqslant\sqrt{1+(f'(x))^2}\leqslant\sqrt{2}$.
   b. Deduce that $2\pi\ln(a)\leqslant A(a)\leqslant2\pi\sqrt{2}\ln(a)$, then the limit of $A(a)$ as ~a~ tends to $+\infty$.
3. The painter's paradox. The horn can be filled with a few litres of paint, but no amount of paint is enough to cover its surface with a coat of constant thickness. And yet a full horn is painted on the inside! Explain.
4. An infinite surface, but a very slow one.
   a. The horn is cut off at $a=10^{28}$: it is longer than the diameter of the observable Universe, about $9\times10^{27}$ dm. Show that the area of its surface is between ~405~ and ~573~ dm². Is this more than ~6~ m²?
   b. Find an integer ~n~ such that, for $a=10^n$, the area is certain to exceed ~100~ m².
5. What about other functions? Let $g(x)=\dfrac{1}{x^2}$ and $h(x)=\dfrac{1}{\sqrt{x}}$. Copy and complete the table, then give the limit of each result as ~a~ tends to $+\infty$. What do you notice?

   | function | area under the curve from $1$ to $a$ | volume of the solid from $1$ to $a$ |
   | --- | --- | --- |
   | $f$ | … | $\pi\left(1-\dfrac{1}{a}\right)$ |
   | $g$ | … | … |
   | $h$ | … | … |
