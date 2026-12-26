In the 19th century, Ernst Weber noticed that the smallest perceptible difference between two weights is not fixed: it is proportional to the weight. In 1860, Gustav Fechner deduced from this a law of **sensation**, that is, of what we feel. What causes the sensation (a weight, a light) is called the **stimulus**.

Here we take a simplified value, ~5~%. Starting from an object of mass ~x~, we notice an addition if it is at least equal to $0.05x$. This number is the **threshold**. Masses are in grams.

1. We add ~60~ g to a bag. Do we notice it if the bag has a mass of ~2~ kg? If it has a mass of ~500~ g? Next, let $m_0=100$ and, for every natural number ~n~, let $m_{n+1}$ be the smallest mass that we can tell is heavier than $m_n$. We say that $m_n$ is at step ~n~. Express $m_n$ in terms of ~n~. What is the first step at which the mass reaches or exceeds ~200~ g?
2. We extend the scale to all masses ~x>=100~: the **level of sensation**, in steps, is $E(x)=\dfrac{\ln\left(\frac{x}{100}\right)}{\ln(1.05)}$.
   a. Check that $E(m_n)=n$. Let ~c>=1~: show that ~E(cx)-E(x)~ depends only on ~c~. Deduce the effect on the sensation of multiplying the stimulus by a given number: this is Fechner's law.
   b. Study the variations of ~E~ on $[100\,;+\infty[$ and whether it is convex or concave. Compare $E'(100)$ and $E'(1\,000)$, then interpret.
   c. Which mass is at step ~60~? Round to the nearest gram.
3. In ancient times, the stars visible to the naked eye were sorted into six classes, from **magnitude** ~1~, the brightest, to magnitude ~6~, barely visible. Today, magnitude is defined by a calculation, and it is extended to all real numbers. The brightness ~y>0~ of a celestial body is the light energy that we receive from it. Let $y_0$ be the brightness of a star of magnitude ~0~. The magnitude of a celestial body of brightness ~y~ is:

   $$M(y)=-\dfrac{5}{\ln(100)}\ln\left(\dfrac{y}{y_0}\right)$$

   a. What happens to the magnitude when the brightness is divided by ~100~?
   b. The star Sirius has magnitude ~-1.46~, the Sun ~-26.7~ and the full Moon ~-12.7~. How many times brighter is Sirius than a star of magnitude ~6~? How many times brighter is the Sun than the full Moon?
   c. Two stars of magnitude ~3~ are so close that the eye sees them as one: their brightnesses add up. What is the magnitude of the pair?
4. In the 20th century, Stanley Stevens proposed another law. According to him, a stimulus ~x>0~ gives the sensation $F(x)=k\,x^a$, where ~k>0~ and ~a>0~ are constants. We define $x^a=\mathrm{e}^{a\ln(x)}$. Volunteers rated their sensation. The data are fictitious.

   | Stimulus $x$ | Sensation |
   | --- | --- |
   | $1$ | $10$ |
   | $2$ | $13.2$ |
   | $4$ | $17.4$ |
   | $8$ | $23.0$ |
   | $16$ | $30.3$ |

   Which law fits these data best, Fechner's or Stevens's? Find ~k~, then an approximate value of ~a~ to the nearest hundredth. What sensation do we predict, to the nearest whole number, for a stimulus of ~32~? Show that $\ln(F(x))$ is a linear function of $\ln(x)$, and say how to see this on a graph.
