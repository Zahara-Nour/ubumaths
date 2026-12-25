In many lists of numbers (populations of towns, amounts of invoices, lengths of rivers…), the leading digit is ~1~ almost one time in three, and ~9~ less than one time in twenty. Why are the nine digits not equally frequent?

For ~x>0~, we define $\log(x)=\dfrac{\ln(x)}{\ln(10)}$: this is the **common logarithm**, or logarithm to base 10, of ~x~. **Benford's law** gives the probability that the leading digit is ~d~, for ~d~ an integer from ~1~ to ~9~:

$$p(d)=\log\left(1+\dfrac{1}{d}\right)$$

1. A probability distribution.
   a. Show that ~p(d)>0~, then that $p(d)=\log(d+1)-\log(d)$.
   b. Deduce that $p(1)+p(2)+\ldots+p(9)=1$.
   c. Calculate the nine probabilities, to the nearest ~0.001~.
2. A growing capital. A capital of €$1\,000$ increases by ~5~% per year: this is compound growth. After ~t~ years (~t~ a positive real number), it is worth $C(t)=1\,000\times1.05^t$ euros, where $1.05^t=\mathrm{e}^{t\ln(1.05)}$.
   a. Let ~d~ be an integer from ~1~ to ~10~. Show that the function ~C~ is strictly increasing, then that $C(t)=1\,000d$ if and only if $t=\dfrac{\ln(d)}{\ln(1.05)}$.
   b. For ~d~ from ~1~ to ~9~, deduce how long the leading digit of the capital is ~d~, as long as the capital is less than €$10\,000$. Calculate this time for ~d=1~ and for ~d=9~, to the nearest tenth of a year.
   c. How long does it take to go from €$1\,000$ to €$10\,000$? Show that the proportion of this time during which the leading digit is ~d~ is ~p(d)~. What happens with another rate?
3. The powers of ~2~. We write ~1~, ~2~, ~4~, ~8~, ~16~… up to $2^{999}$.
   a. Let ~n~ be an integer, $n\geqslant1$. Show that exactly one power of ~2~ has ~n~ digits and starts with ~1~.
   b. The number $2^{999}$ has ~301~ digits. Among the $1\,000$ powers from $2^0$ to $2^{999}$, how many start with ~1~? Compare with ~p(1)~.
   c. Complete the following program, which counts the leading digits of these $1\,000$ numbers (`A // 10` is the whole-number quotient of ~A~ by ~10~). Run it and compare with Benford's law.

      ```python
      def premier_chiffre(A):
          while A >= 10:
              A = .........
          return A

      compte = [0] * 10
      for k in range(1000):
          d = premier_chiffre(2 ** k)
          compte[d] = .........
      print(compte)
      ```

4. Suspicious accounts. An inspector records the leading digit of $1\,000$ amounts:

   | leading digit | frequency |
   | --- | --- |
   | $1$ | $120$ |
   | $2$ | $95$ |
   | $3$ | $100$ |
   | $4$ | $90$ |
   | $5$ | $175$ |
   | $6$ | $160$ |
   | $7$ | $140$ |
   | $8$ | $65$ |
   | $9$ | $55$ |

   a. Compare these frequencies with those predicted by Benford's law. What may the inspector suspect? Is this a proof?
   b. Would the heights, in centimetres, of $1\,000$ adults follow Benford's law?
