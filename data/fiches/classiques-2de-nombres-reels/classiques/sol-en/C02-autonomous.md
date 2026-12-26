Moving the decimal point and then subtracting makes the repeating digits disappear; the other way round, it is the remainders of a division which force the digits to repeat.

1. **First explanation.** Let $x=0.999\ldots$ Then $10x=9.999\ldots=9+x$, so ~9x=9~ and **~x=1~**.

   **Second explanation.** Let $d=1-0.999\ldots$ be the distance between $0.999\ldots$ and ~1~. Since $0.999\ldots$ lies between ~0.9~ and ~1~, we have $0\leqslant d\leqslant0.1$. Similarly, with ~0.99~, then ~0.999~, we obtain $d\leqslant0.01$, then $d\leqslant0.001$, and so on.

   If ~d~ were strictly positive, its decimal form would have a first digit other than ~0~, in a certain place ~k~ after the decimal point. We would have $d\geqslant10^{-k}$. But $d\leqslant10^{-(k+1)}$, by taking ~k+1~ digits ~9~: this is a contradiction. So ~d=0~, that is, **$0.999\ldots=1$**.

   Another explanation is possible: we multiply the equality $\dfrac{1}{3}=0.333\ldots$ by ~3~.

2. We have:

   $$\begin{align*} 1000z &= 2045.45\;45\;45\ldots \\ 10z &= 20.45\;45\;45\ldots \end{align*}$$

   We subtract:

   $$\begin{align*} 990z &= 2045-20=2025 \\ z &= \dfrac{2025}{990}=\dfrac{45\times45}{45\times22}=\dfrac{45}{22} \end{align*}$$

   Since $45=3^2\times5$ and $22=2\times11$, the fraction is in its lowest terms: **$z=\dfrac{45}{22}$**.

   We have $1000t=249.999\ldots$ and $100t=24.999\ldots$ We subtract:

   $$\begin{align*} 900t &= 249-24=225 \\ t &= \dfrac{225}{900}=\dfrac{1}{4} \end{align*}$$

   So **$t=\dfrac{1}{4}$**. We notice that $\dfrac{1}{4}=0.25$: **the same number has two decimal forms, ~0.25~ and $0.24\,999\ldots$**

3.
   a. At the start, the remainder is ~1~. At each step, we multiply the remainder by ~10~, then we divide by ~13~:

      | step | digit | remainder |
      | :---: | :---: | :---: |
      | $10=0\times13+10$ | $0$ | $10$ |
      | $100=7\times13+9$ | $7$ | $9$ |
      | $90=6\times13+12$ | $6$ | $12$ |
      | $120=9\times13+3$ | $9$ | $3$ |
      | $30=2\times13+4$ | $2$ | $4$ |
      | $40=3\times13+1$ | $3$ | $1$ |

      We find the remainder ~1~ again: the same calculations start again. So **$\dfrac{1}{13}=0.076923\,076923\ldots$**, and the period, made of the digits ~0~, ~7~, ~6~, ~9~, ~2~ and ~3~, has **six digits**.

   b. In the division by ~q~, a remainder is an integer between ~0~ and ~q-1~. The remainder ~0~ never appears, because the division would stop. So there are only ~q-1~ possible remainders, from ~1~ to ~q-1~.

      Once the decimal point is placed, we write down the remainders one after the other. Among ~q~ consecutive remainders, at least two are equal. Between these two equal remainders, we have written at most ~q-1~ digits. After that, we always bring down zeros: starting from the same remainder, we do the same calculations again. **So this group of at most ~q-1~ digits repeats endlessly.**

4. We use a proof by contradiction: suppose that this number is rational. Its decimal form does not stop so, according to question 3) b), it ends up repeating. Let ~L~ be the number of digits of the period.

   The runs of zeros are longer and longer. So there is one, located in the part which repeats, which contains at least ~2L~ zeros. Among these ~2L~ consecutive digits, we find a whole period: it is made only of zeros.

   So there are only zeros from then on. But we always write new digits ~1~: this is a contradiction. **This number is not rational: it is irrational.**
