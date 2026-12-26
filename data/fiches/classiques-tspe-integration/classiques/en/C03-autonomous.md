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

Here are two formulas that we accept, for ~a>1~.

**The volume between ~1~ and ~a~ on the horizontal axis.** We cut the solid into thin slices, perpendicular to the ~x~-axis. At ~x~, a slice of very small thickness $\Delta x$ has a volume of about $S(x)\times\Delta x$, where $S(x)$ is the area of the cross-section. As with the rectangles under a curve, the volume is:

$$V(a)=\displaystyle\int_1^a S(x)\,\mathrm{d}x$$

**The area of the surface between ~1~ and ~a~** is:

$$A(a)=2\pi\displaystyle\int_1^a f(x)\sqrt{1+(f'(x))^2}\,\mathrm{d}x$$

1. Calculate $V(a)$, then its limit as ~a~ tends to $+\infty$: this is the volume of the whole horn. How many litres of paint are needed to fill it?
2. Prove that $2\pi\ln(a)\leqslant A(a)\leqslant2\pi\sqrt{2}\ln(a)$. Deduce the limit of $A(a)$ as ~a~ tends to $+\infty$. So the horn can be filled with paint, but its surface cannot be covered with a coat of constant thickness: why is this not a contradiction?
3. Let $g(x)=\dfrac{1}{x^2}$ and $h(x)=\dfrac{1}{\sqrt{x}}$. For each of the functions ~f~, ~g~ and ~h~, study the limit, as ~a~ tends to $+\infty$, of the area under the curve between ~1~ and ~a~, then that of the volume of the solid obtained by rotating the curve. Compare.
