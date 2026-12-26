The Bienaymé-Chebyshev inequality gives, for all distributions, an upper bound for the probability of being far from the expected value. Can we do better, and say almost exactly what this probability is? Yes, when we add many independent random variables with the same distribution: a curve appears, always the same one.

1. **Centring and scaling.** Let ~S~ be a random variable with expected value $\mu$ and standard deviation $\sigma$, where $\sigma>0$. **Centring** ~S~ means subtracting $\mu$ from it: we get the deviation from the mean. **Scaling** then means dividing by $\sigma$: we count this deviation in numbers of standard deviations. So we let:

   $$Z=\dfrac{S-\mu}{\sigma}$$

   For example, if $\mu=10$ and $\sigma=2$, the value ~13~ of ~S~ gives the value ~1.5~ of ~Z~: it is one and a half standard deviations above the mean.

   a. Prove that $E(Z)=0$ and that $V(Z)=1$.
   b. Let ~t~ be a strictly positive real number. Using the Bienaymé-Chebyshev inequality, show that $P(|Z|\geqslant t)\leqslant\dfrac{1}{t^2}$.
   c. Deduce a lower bound for $P(|Z|<t)$ for ~t=1~, ~t=2~ and ~t=3~.
2. **A drawing for a coin.** Let ~m~ be an integer, $m\geqslant1$. We toss a fair coin ~2m~ times, independently, and ~S~ is the number of heads. Again, let $\mu$ be its expected value, $\sigma$ its standard deviation and ~Z~ the centred and scaled variable of question 1).

   We draw the distribution of ~Z~. When ~S~ takes the value ~k~, ~Z~ takes the value $\dfrac{k-\mu}{\sigma}$. For each integer ~k~ from ~0~ to ~2m~, we draw a rectangle standing on the horizontal axis, centred at the abscissa $\dfrac{k-\mu}{\sigma}$, with width $\dfrac{1}{\sigma}$ and area $P(S=k)$. **On this drawing, a probability is an area**: the probability that ~Z~ takes one of several values is the sum of the areas of the corresponding rectangles.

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

   a. Give the distribution of ~S~. Show that $\mu=m$ and that $m=2\sigma^2$.
   b. Explain why two neighbouring rectangles touch without overlapping, why the height of rectangle number ~k~ is $\sigma P(S=k)$, and why the total area of the rectangles is ~1~.
   c. We toss the coin ~100~ times. Calculate $\sigma$. For ~k=50~, ~k=55~ and ~k=60~, give the abscissa of the centre of the rectangle and, with a calculator, its height (round to within $10^{-4}$).
3. **From one rectangle to the next.** Let ~j~ be an integer such that $-m\leqslant j\leqslant m-1$.
   a. Show that:

      $$\dfrac{P(S=m+j+1)}{P(S=m+j)}=\dfrac{m-j}{m+j+1}$$

   b. When a height goes from $y_1$ to $y_2$, its **relative change** is $\dfrac{y_2-y_1}{y_1}$. Show that between the rectangle for the value ~m+j~ and the next one, the relative change in height is $-\dfrac{2j+1}{m+j+1}$.
   c. Let $z=\dfrac{j}{\sigma}$ be the abscissa of the centre of the rectangle for the value ~m+j~. The **step**, that is, the distance between two neighbouring centres, is $\dfrac{1}{\sigma}$. Show that the relative change, divided by the step, is equal to:

      $$-\dfrac{\sigma(2z\sigma+1)}{2\sigma^2+z\sigma+1}$$

   d. The real number ~z~ is now fixed. Find the limit of this expression as $\sigma$ tends to $+\infty$.
4. **The equation of the curve.** As the number of tosses increases, the rectangles become very narrow. We accept that their tops approach the curve of a function ~f~, differentiable and strictly positive on $\mathbb{R}$. A change in height divided by the step is a rate of change: it approaches $f'(z)$. By question 3) d), the quotient $\dfrac{f'(z)}{f(z)}$ must therefore be equal to $-z$. We thus accept that, for every real number ~z~:

   $$f'(z)=-zf(z)$$

   a. For every real number ~z~, let $g(z)=f(z)e^{\frac{z^2}{2}}$. Show that the function ~g~ is constant.
   b. Deduce that there is a real number ~C>0~ such that, for every real number ~z~, $f(z)=Ce^{-\frac{z^2}{2}}$.
   c. The rectangles have a total area equal to ~1~. We accept that the total area under the curve of ~f~ is also ~1~, and that this forces $C=\dfrac{1}{\sqrt{2\pi}}$. Calculate $f(0)$, $f(1)$ and $f(2)$ to within $10^{-4}$, and compare with question 2) c).
   d. Study the parity of ~f~, its limits and its variations. Show that $f''(z)=(z^2-1)f(z)$, deduce the points of inflection, then sketch the curve of ~f~.
5. **The central limit theorem.** This curve, called the **bell curve**, is not only useful for coins. Let $X_1$, $X_2$, …, $X_n$ be a sample from any distribution with a non-zero standard deviation. Let $S_n$ be the sum of these variables, $\mu_n$ its expected value, $\sigma_n$ its standard deviation, and $Z_n=\dfrac{S_n-\mu_n}{\sigma_n}$. We accept the **central limit theorem**: for all real numbers ~a~ and ~b~ such that ~a<b~,

   $$\lim\limits_{n \to +\infty} P(a\leqslant Z_n\leqslant b)=\int_a^b f(z)\,dz$$

   In other words, when ~n~ is large, this probability is almost equal to the area under the curve of ~f~ between ~a~ and ~b~. Whether we add dice, coins or answers to a poll, the curve is the same.

   No antiderivative of ~f~ can be written with the functions we know (we accept this). So we calculate the area by cutting it into ~10000~ rectangles of the same width.

   a. Complete this function, which returns an approximate value of the area under the curve of ~f~ between `a` and `b`.

      ```python
      from math import exp, pi, sqrt

      def f(z):
          return exp(-z**2/2) / sqrt(2*pi)

      def area(a, b):
          width = .........
          total = 0
          for i in range(10000):
              z = a + i*width
              total = total + .........
          return total
      ```

   b. Give to within $10^{-4}$ the area between $-t$ and ~t~ for ~t=1~, ~t=1.96~, ~t=2~ and ~t=3~. Compare with the lower bounds in question 1) c).
6. **Two applications.** In this question, ~n~ is large, and we replace the probabilities about $Z_n$ with areas under the curve of ~f~. We get approximate values.
   a. We roll ~100~ fair dice, independently, and let $S_{100}$ be the total obtained. Calculate its expected value and its standard deviation.
   b. Find an upper bound for $P(|S_{100}-350|\geqslant30)$ with the Bienaymé-Chebyshev inequality.
   c. Give an approximate value of this probability with the central limit theorem. The exact value, calculated by a program, is about ~0.084~. Compare.
   d. For a poll, we question ~n~ people at random in a very large population. Each one is in favour of a project with probability ~p~, where ~0<p<1~, independently of the others. The number $S_n$ of people in favour is a sum of ~n~ independent variables with the same distribution, and $F_n=\dfrac{S_n}{n}$ is the observed frequency. Show that:

      $$Z_n=\dfrac{F_n-p}{\sqrt{\dfrac{p(1-p)}{n}}}$$

   e. Let $\delta>0$ be the precision we want. We want $P(|F_n-p|\leqslant\delta)$ to be at least ~0.95~, approximately. Show that $p(1-p)\leqslant\dfrac{1}{4}$. Deduce, with question 5) b), that it is enough to have $n\geqslant\left(\dfrac{0.98}{\delta}\right)^2$.
   f. How many people is it enough to question for $\delta=0.03$? Compare with the number given by the Bienaymé-Chebyshev inequality for a risk of ~5~%.
