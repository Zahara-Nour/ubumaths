In the 19th century, Ernst Weber noticed that the smallest perceptible difference between two weights is not fixed: it is proportional to the weight. In 1860, Gustav Fechner deduced from this a law of **sensation**, that is, of what we feel. What causes the sensation (a weight, a light) is called the **stimulus**.

Here we take a simplified value, ~5~%. Starting from an object of mass ~x~, we notice an addition if it is at least equal to $0.05x$. This number is the **threshold**. Masses are in grams.

1. The threshold.
   a. Calculate the threshold starting from ~100~ g, then starting from ~1~ kg.
   b. We add ~60~ g to a bag of ~2~ kg. Do we notice it? What if the bag has a mass of ~500~ g?
2. The scale of sensations. We start from $m_0=100$. For every natural number ~n~, $m_{n+1}$ is the smallest mass that we can tell is heavier than $m_n$. We say that $m_n$ is at step ~n~.
   a. Show that the sequence $(m_n)$ is geometric. Express $m_n$ in terms of ~n~.
   b. What is the first step at which the mass reaches or exceeds ~200~ g?
   c. We extend the scale to all masses: for ~x>=100~, let $E(x)=\dfrac{\ln\left(\frac{x}{100}\right)}{\ln(1.05)}$. Check that $E(m_n)=n$. The number ~E(x)~ is the **level of sensation**, in steps. How many steps are there, to the nearest ~0.1~, from ~100~ g to ~200~ g? From ~200~ g to ~400~ g? From ~100~ g to ~1~ kg?
3. Fechner's law. We study the function ~E~ on $[100\,;+\infty[$.
   a. Calculate ~E(100)~. Show that $E(1.05x)=E(x)+1$. Let ~c>=1~: show that ~E(cx)-E(x)~ depends only on ~c~. Complete the sentence: “Each time the stimulus is multiplied by the same number, the sensation…”
   b. Calculate $E'(x)$ and $E''(x)$. Deduce the variations of ~E~ and whether it is convex or concave. Interpret.
   c. Calculate $E'(100)$ and $E'(1\,000)$, to three significant figures. Compare and interpret.
   d. Which mass is at step ~60~? Round to the nearest gram.
4. The brightness of stars. In ancient times, the stars visible to the naked eye were sorted into six classes, from **magnitude** ~1~, the brightest, to magnitude ~6~, barely visible. This is a scale of sensations. Today, it is defined by a calculation, and it is extended to all real numbers. The brightness ~y>0~ of a celestial body is the light energy that we receive from it. Let $y_0$ be the brightness of a star of magnitude ~0~. The magnitude of a celestial body of brightness ~y~ is:

   $$M(y)=-\dfrac{5}{\ln(100)}\ln\left(\dfrac{y}{y_0}\right)$$

   a. What happens to the magnitude when the brightness is divided by ~100~? What is the meaning of the minus sign in the formula?
   b. The magnitude of a star is one less than that of another. By how much is its brightness multiplied, to the nearest hundredth?
   c. The star Sirius has magnitude ~-1.46~. How many times brighter is it than a star of magnitude ~6~?
   d. The Sun has magnitude ~-26.7~ and the full Moon ~-12.7~. How many times brighter is the Sun than the full Moon?
   e. Two stars of magnitude ~3~ are so close that the eye sees them as one: their brightnesses add up. A student says that the magnitude is ~6~. Is this correct?
5. A disputed law. In the 20th century, Stanley Stevens proposed another law. According to him, a stimulus ~x>0~ gives the sensation $F(x)=k\,x^a$, where ~k>0~ and ~a>0~ are constants. We define $x^a=\mathrm{e}^{a\ln(x)}$.
   a. Calculate the quotient of ~F(2x)~ by ~F(x)~. Does it depend on ~x~?
   b. Volunteers rated their sensation. The data are fictitious.

      | Stimulus $x$ | Sensation |
      | --- | --- |
      | $1$ | $10$ |
      | $2$ | $13.2$ |
      | $4$ | $17.4$ |
      | $8$ | $23.0$ |
      | $16$ | $30.3$ |

      Calculate the differences, then the quotients, between successive sensations. Which law fits best, Fechner's or Stevens's?
   c. Find ~k~, then an approximate value of ~a~ to the nearest hundredth. What sensation do we predict, to the nearest whole number, for a stimulus of ~32~?
   d. Express $\ln(F(x))$ in terms of $\ln(x)$. If we plot the points with first coordinate $\ln(x)$ and second coordinate $\ln(F(x))$, what do we notice?
