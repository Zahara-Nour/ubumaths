The Bienaymé-Chebyshev inequality gives, for all distributions, an upper bound for the probability of being far from the expected value. Can we say almost exactly what this probability is? Yes, when we add many independent random variables with the same distribution: a curve appears, always the same one.

**Centring and scaling.** Let ~S~ be a random variable with expected value $\mu$ and standard deviation $\sigma>0$. We subtract $\mu$ from it (we **centre** it), then divide by $\sigma$ (we **scale** it):

$$Z=\dfrac{S-\mu}{\sigma}$$

~Z~ is the deviation from the mean, counted in numbers of standard deviations. For example, if $\mu=10$ and $\sigma=2$, the value ~13~ of ~S~ gives the value ~1.5~ of ~Z~.

**A drawing for a coin.** We toss a fair coin ~2m~ times, independently, and ~S~ is the number of heads. When ~S~ takes the value ~k~, ~Z~ takes the value $\dfrac{k-\mu}{\sigma}$. For each integer ~k~ from ~0~ to ~2m~, we draw a rectangle standing on the horizontal axis, centred at the abscissa $\dfrac{k-\mu}{\sigma}$, with width $\dfrac{1}{\sigma}$ and area $P(S=k)$. Two neighbouring rectangles touch, and **a probability is an area**: the probability that ~Z~ takes one of several values is the sum of the areas of the corresponding rectangles. The total area is ~1~.

For example, for ~4~ tosses, the standard deviation is ~1~. Here is the drawing; each rectangle is labelled with its area, and the abscissae are the values of ~Z~.

```figure
fenetre: -3.2 ; 3.2 ; -0.6 ; 2.9
taille: moyenne
description: Five rectangles side by side, of width 1, centred at the abscissae -2, -1, 0, 1 and 2. Their areas are 1/16, 1/4, 3/8, 1/4 and 1/16.
---
segment(point(-3.1, 0, visible=faux), point(3.1, 0, visible=faux), couleur="noir")
polygone(point(-2.5, 0, visible=faux), point(-1.5, 0, visible=faux), point(-1.5, 0.375, visible=faux), point(-2.5, 0.375, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25)
polygone(point(-1.5, 0, visible=faux), point(-0.5, 0, visible=faux), point(-0.5, 1.5, visible=faux), point(-1.5, 1.5, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25)
polygone(point(-0.5, 0, visible=faux), point(0.5, 0, visible=faux), point(0.5, 2.25, visible=faux), point(-0.5, 2.25, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25)
polygone(point(0.5, 0, visible=faux), point(1.5, 0, visible=faux), point(1.5, 1.5, visible=faux), point(0.5, 1.5, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25)
polygone(point(1.5, 0, visible=faux), point(2.5, 0, visible=faux), point(2.5, 0.375, visible=faux), point(1.5, 0.375, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25)
texte(-2, 0.675, "1/16", couleur="bleu")
texte(-2, -0.3, "-2")
texte(-1, 1.8, "1/4", couleur="bleu")
texte(-1, -0.3, "-1")
texte(0, 2.55, "3/8", couleur="bleu")
texte(0, -0.3, "0")
texte(1, 1.8, "1/4", couleur="bleu")
texte(1, -0.3, "1")
texte(2, 0.675, "1/16", couleur="bleu")
texte(2, -0.3, "2")
```

1. **The equation of the curve.** Express $\mu$ and $\sigma^2$ in terms of ~m~, and the height of the rectangle for the value ~k~ in terms of $\sigma$ and $P(S=k)$.

   We are given, for every integer ~j~ such that $-m\leqslant j\leqslant m-1$:

   $$\dfrac{P(S=m+j+1)}{P(S=m+j)}=\dfrac{m-j}{m+j+1}$$

   When a height goes from $y_1$ to $y_2$, its **relative change** is $\dfrac{y_2-y_1}{y_1}$. The **step** is the distance $\dfrac{1}{\sigma}$ between two neighbouring centres. Let $z=\dfrac{j}{\sigma}$ be the abscissa of the centre of the rectangle for the value ~m+j~. Express, in terms of ~z~ and $\sigma$ only, the relative change in height between this rectangle and the next one, divided by the step. Show that, for fixed ~z~, this expression tends to $-z$ as $\sigma$ tends to $+\infty$.
2. **The bell curve.** We accept that, as the number of tosses increases, the tops of the rectangles approach the curve of a function ~f~, differentiable and strictly positive on $\mathbb{R}$. A change in height divided by the step is a rate of change: it approaches $f'(z)$. So question 1) leads to this equality, which we accept for every real number ~z~:

   $$f'(z)=-zf(z)$$

   Find all the possible functions ~f~, using the function ~g~ defined by $g(z)=f(z)e^{\frac{z^2}{2}}$. We accept that the total area under the curve is ~1~, like that of the rectangles, and that this forces $f(0)=\dfrac{1}{\sqrt{2\pi}}$. Study ~f~ (parity, limits, variations, points of inflection) and sketch its curve. For ~100~ tosses, compare $f(0)$, $f(1)$ and $f(2)$ with the heights of the rectangles at the same abscissae.
3. **One hundred dice.** Let $X_1$, $X_2$, …, $X_n$ be a sample from any distribution with a non-zero standard deviation. Let $S_n$ be the sum of these variables, $\mu_n$ its expected value, $\sigma_n$ its standard deviation, and $Z_n=\dfrac{S_n-\mu_n}{\sigma_n}$. We accept the **central limit theorem**: for all real numbers ~a~ and ~b~ such that ~a<b~,

   $$\lim\limits_{n \to +\infty} P(a\leqslant Z_n\leqslant b)=\int_a^b f(z)\,dz$$

   So when ~n~ is large, this probability is almost equal to the area under the curve of ~f~ between ~a~ and ~b~, whatever the original distribution. No antiderivative of ~f~ can be written with the functions we know (we accept this).

   Write a Python function `area(a, b)` that calculates an approximate value of this area, by cutting it into ~10000~ rectangles of the same width. We roll ~100~ fair dice, independently. Estimate, with the theorem, the probability that the total is at least ~30~ away from ~350~. Compare with the Bienaymé-Chebyshev upper bound and with the exact value, which is about ~0.084~.
4. **The size of a poll.** We question ~n~ people at random in a very large population. Each one is in favour of a project with probability ~p~, where ~0<p<1~, independently of the others. Let $F_n$ be the frequency of people in favour. The area under the curve of ~f~ between ~-1.96~ and ~1.96~ is about ~0.95~. Assuming that ~n~ is large, find a number of people that is enough, whatever ~p~ is, for $F_n$ to be within ~0.03~ of ~p~ with a probability of at least ~0.95~, approximately. Compare with the number given by the Bienaymé-Chebyshev inequality.
