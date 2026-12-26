We do not know $p$, but $F$ is almost always close to it: so we start from the observed frequency, and look for $p$ around it.

1. From the accepted result, $p-\dfrac{1}{\sqrt{n}}\leqslant F\leqslant p+\dfrac{1}{\sqrt{n}}$ with a probability of at least ~0.95~. We isolate $p$ in each inequality:

   $$\begin{align*} F-\dfrac{1}{\sqrt{n}}\leqslant p &\iff F\leqslant p+\dfrac{1}{\sqrt{n}} \\ p\leqslant F+\dfrac{1}{\sqrt{n}} &\iff p-\dfrac{1}{\sqrt{n}}\leqslant F \end{align*}$$

   So $F$ differs from $p$ by at most $\dfrac{1}{\sqrt{n}}$ if and only if $F-\dfrac{1}{\sqrt{n}}\leqslant p\leqslant F+\dfrac{1}{\sqrt{n}}$, that is, if the interval contains $p$. It is the same event. **So its probability is at least ~0.95~.**

   **The interval is random**: its bounds depend on $F$, and therefore on the people chosen. Another poll would give another interval. The number $p$ is unknown, but fixed.

2.
   a. The margin of error is $\dfrac{1}{\sqrt{1\,000}}\approx0.0316$. The bounds are $0.52-0.0316=0.4884$ and $0.52+0.0316=0.5516$. The confidence interval is approximately **$[0.488\,;0.552]$**.

      It contains numbers less than ~0.5~, such as ~0.49~: this poll is compatible with a defeat for A. **We cannot state that A is ahead.** Nor can we state the opposite.

   b. Once the interval has been calculated, nothing is random any more: $p$ is a fixed number and the bounds are fixed numbers. Either $p$ is in this interval, or it is not. We simply do not know which of the two cases is true. The randomness was in the choice of the people, before the calculation.

      **Correct sentence: “The method that gave this interval succeeds, on average, at least ~95~ times out of ~100~.”**

   c. The lower bound must be greater than ~0.5~. The numbers compared are strictly positive, so:

      $$\begin{align*} 0.52-\dfrac{1}{\sqrt{n}}>0.5 &\iff \dfrac{1}{\sqrt{n}}<0.02 \\ &\iff \sqrt{n}>50 \\ &\iff n>2\,500 \end{align*}$$

      **At least $2\,501$ people must be questioned.** A lead of two points over ~0.5~ can only be seen with a large poll.

3. Let $R$ be the number of intervals that miss the true proportion. Each interval has two outcomes: it misses the true proportion (success, with probability ~0.05~) or it contains it. This trial is repeated ~20~ times, identically and independently, and $R$ counts the successes. So $R$ follows the distribution $\mathcal{B}(20\,;0.05)$, and:

   $$E(R)=20\times0.05=1$$

   $$\begin{align*} P(R\geqslant1) &= 1-P(R=0) \\ &= 1-0.95^{20} \\ &\approx 0.64 \end{align*}$$

   **On average, one interval out of the ~20~ misses the true proportion. The probability that at least one misses it is about ~0.64~.** When ~20~ polls are published, it is therefore normal for one of them to be wrong, even if they are all carried out properly.

   The drawing shows the intervals of ~20~ simulated polls, with $n=1\,000$ and $p=0.52$. Here, only one interval, in orange, misses $p$.

   ```figure
   fenetre: 43.5 ; 58.5 ; -0.3 ; 9.3
   taille: moyenne
   description: Twenty horizontal segments, one for each simulated poll, and a vertical line for p = 0.52. Nineteen segments cross the vertical line. The thirteenth, in orange, stops to the left of the line.
   ---
   segment(point(52, 0, visible=faux), point(52, 8.4, visible=faux), couleur="noir")
   texte(52, 8.85, "p = 0.52")
   segment(point(50.84, 8.0, visible=faux), point(57.16, 8.0, visible=faux), couleur="bleu")
   segment(point(47.04, 7.6, visible=faux), point(53.36, 7.6, visible=faux), couleur="bleu")
   segment(point(50.34, 7.2, visible=faux), point(56.66, 7.2, visible=faux), couleur="bleu")
   segment(point(48.34, 6.8, visible=faux), point(54.66, 6.8, visible=faux), couleur="bleu")
   segment(point(49.84, 6.4, visible=faux), point(56.16, 6.4, visible=faux), couleur="bleu")
   segment(point(50.24, 6.0, visible=faux), point(56.56, 6.0, visible=faux), couleur="bleu")
   segment(point(47.94, 5.6, visible=faux), point(54.26, 5.6, visible=faux), couleur="bleu")
   segment(point(51.24, 5.2, visible=faux), point(57.56, 5.2, visible=faux), couleur="bleu")
   segment(point(49.84, 4.8, visible=faux), point(56.16, 4.8, visible=faux), couleur="bleu")
   segment(point(50.64, 4.4, visible=faux), point(56.96, 4.4, visible=faux), couleur="bleu")
   segment(point(49.34, 4.0, visible=faux), point(55.66, 4.0, visible=faux), couleur="bleu")
   segment(point(51.54, 3.6, visible=faux), point(57.86, 3.6, visible=faux), couleur="bleu")
   segment(point(44.04, 3.2, visible=faux), point(50.36, 3.2, visible=faux), couleur="orange", epaisseur=3)
   segment(point(49.94, 2.8, visible=faux), point(56.26, 2.8, visible=faux), couleur="bleu")
   segment(point(48.04, 2.4, visible=faux), point(54.36, 2.4, visible=faux), couleur="bleu")
   segment(point(51.14, 2.0, visible=faux), point(57.46, 2.0, visible=faux), couleur="bleu")
   segment(point(48.14, 1.6, visible=faux), point(54.46, 1.6, visible=faux), couleur="bleu")
   segment(point(51.54, 1.2, visible=faux), point(57.86, 1.2, visible=faux), couleur="bleu")
   segment(point(48.54, 0.8, visible=faux), point(54.86, 0.8, visible=faux), couleur="bleu")
   segment(point(49.44, 0.4, visible=faux), point(55.76, 0.4, visible=faux), couleur="bleu")
   ```

4. With the margin $\dfrac{1}{\sqrt{1\,000}}\approx0.0316$, we obtain approximately $[-0.002\,;0.062]$. **This interval is absurd**: a proportion is never negative.

   The new margin is:

   $$1.96\sqrt{\dfrac{0.03\times0.97}{1\,000}}\approx0.0106$$

   It gives approximately **$[0.019\,;0.041]$**. This interval is three times narrower and contains no negative number.

   The new margin depends on the product $f(1-f)$. The function $x\mapsto x(1-x)$ has maximum $\dfrac{1}{4}$, reached at $\dfrac{1}{2}$, and it is zero at ~0~ and at ~1~.

   For $f=0.52$, the product is ~0.2496~: it is almost at its maximum. The new margin is then close to $1.96\sqrt{\dfrac{1}{4n}}=\dfrac{0.98}{\sqrt{n}}$, and so to $\dfrac{1}{\sqrt{n}}$.

   For $f=0.03$, the product is only ~0.0291~: the new margin is much smaller. **The margin $\dfrac{1}{\sqrt{n}}$ works for every value of $p$, but it is too wide when $p$ is close to ~0~ or to ~1~.**

5. We find $\dfrac{1}{\sqrt{1\,000\,000}}=\dfrac{1}{1\,000}=0.001$. This margin is tiny, but here it is meaningless: **the calculation assumes that people are chosen at random**. Yet the visitors to the website do not represent the whole population, and those who answer decided to do so themselves.

   **No, this result is not more reliable**: it may be very far from the truth. The margin of error only measures the randomness of the draw. It does not take into account a badly chosen population, answers from volunteers, or insincere answers. Questioning more people does not correct these defects.
