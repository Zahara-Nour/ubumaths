Musical intervals multiply frequencies. The logarithm turns them into additions: they can then be measured and compared.

1. Twelve semitones make one octave, so $q^{12}=2$. Since ~q>0~, we take the logarithm: $12\ln(q)=\ln(2)$. So **$q=\mathrm{e}^{\frac{\ln(2)}{12}}=2^{\frac{1}{12}}\approx1.0595$**.

   We have $\ln(q^n)=n\ln(q)=\dfrac{n\ln(2)}{12}$. Two strictly positive real numbers are equal if and only if their logarithms are equal:

   $$\begin{align*} q^n=r &\iff \dfrac{n\ln(2)}{12}=\ln(r) \\ &\iff n=\dfrac{12\ln(r)}{\ln(2)} \end{align*}$$

   For $r=\dfrac{3}{2}$, we find $n\approx7.020$. **The perfect fifth is about ~7.020~ semitones**: on a piano, it is replaced with ~7~ semitones.

2. The ratio between twelve perfect fifths and seven octaves is:

   $$\dfrac{(3/2)^{12}}{2^7}=\dfrac{3^{12}}{2^{19}}=\dfrac{531\,441}{524\,288}$$

   The difference is $\dfrac{12}{\ln(2)}\ln\left(\dfrac{531\,441}{524\,288}\right)\approx0.235$. **Twelve perfect fifths exceed seven octaves by about ~0.235~ of a semitone.**

   Suppose that ~a~ perfect fifths, with $a\geqslant1$, give a whole number ~b~ of octaves. Since we are going up, $b\geqslant0$. Then $\left(\dfrac{3}{2}\right)^a=2^b$, so $3^a=2^{a+b}$. Now ~3^a~ is odd, as a product of odd numbers, and $2^{a+b}$ is even, because $a+b\geqslant1$. This is impossible. **No number of perfect fifths gives a whole number of octaves.**

3.
   a. One step multiplies the frequency by $2^{\frac{1}{N}}$. The perfect fifth is ~x~ steps, where $2^{\frac{x}{N}}=\dfrac{3}{2}$. We take the logarithm: $\dfrac{x}{N}\ln(2)=\ln\left(\dfrac{3}{2}\right)$, so $\dfrac{x}{N}=\dfrac{\ln(3/2)}{\ln(2)}$. One step is $\dfrac{12}{N}$ semitones. The gap, in semitones, is therefore:

      $$\dfrac{12}{N}|k-x|=12\left|\dfrac{k}{N}-\dfrac{\ln(3/2)}{\ln(2)}\right|$$

      If it were zero, we would have $2^{\frac{k}{N}}=\dfrac{3}{2}$, so $2^k=\left(\dfrac{3}{2}\right)^N$: ~N~ perfect fifths would make ~k~ octaves. This is impossible, from question 2). **The gap is never zero.**
   b. We keep track of the best gap found so far:

      ```python
      from math import log

      quinte = log(3 / 2) / log(2)
      record = 12
      for N in range(1, 61):
          k = round(N * quinte)
          ecart = 12 * abs(k / N - quinte)
          if ecart < record:
              record = ecart
              print(N, k, round(ecart, 4))
      ```

      The program prints:

      | $N$ | $k$ | gap |
      | --- | --- | --- |
      | $1$ | $1$ | $4.9804$ |
      | $2$ | $1$ | $1.0196$ |
      | $3$ | $2$ | $0.9804$ |
      | $5$ | $3$ | $0.1804$ |
      | $7$ | $4$ | $0.1624$ |
      | $12$ | $7$ | $0.0196$ |
      | $29$ | $17$ | $0.0149$ |
      | $41$ | $24$ | $0.0048$ |
      | $53$ | $31$ | $0.0007$ |

      With ~12~ steps, the gap is eight times smaller than with ~7~. To do better, we need at least ~29~ steps. **The number ~12~ is an excellent compromise**: an almost exact fifth, with few keys.
