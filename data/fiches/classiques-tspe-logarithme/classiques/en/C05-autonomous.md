In many lists of numbers (populations of towns, amounts of invoices, lengths of rivers…), the leading digit is ~1~ almost one time in three. For ~x>0~, we define $\log(x)=\dfrac{\ln(x)}{\ln(10)}$: this is the **common logarithm**, or logarithm to base 10, of ~x~. **Benford's law** gives the probability that the leading digit is ~d~, for ~d~ an integer from ~1~ to ~9~:

$$p(d)=\log\left(1+\dfrac{1}{d}\right)$$

1. Show that this defines a probability distribution. Calculate ~p(1)~ and ~p(9)~, to the nearest ~0.001~.
2. A capital of €$1\,000$ increases by ~5~% per year: this is compound growth. After ~t~ years (~t~ a positive real number), it is worth $C(t)=1\,000\times1.05^t$ euros, where $1.05^t=\mathrm{e}^{t\ln(1.05)}$. We observe it while it goes from €$1\,000$ to €$10\,000$. Show that the proportion of this time during which its leading digit is ~d~ is ~p(d)~. Does the rate of ~5~% matter?
3. We write the $1\,000$ powers of ~2~ from $2^0$ to $2^{999}$.
   a. Let ~n~ be an integer, $n\geqslant1$. Show that exactly one power of ~2~ has ~n~ digits and starts with ~1~.
   b. The number $2^{999}$ has ~301~ digits. How many of these $1\,000$ powers start with ~1~? Compare with Benford's law.
