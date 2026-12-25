When a quantity is regularly multiplied, it stays between $1\,000$ and $2\,000$ for a long time, and between $9\,000$ and $10\,000$ for a short time: this is where Benford's law comes from.

1.
   a. Since $1+\dfrac{1}{d}>1$ and $\ln$ is strictly increasing, $\ln\left(1+\dfrac{1}{d}\right)>\ln(1)=0$. We divide by $\ln(10)$, which is strictly positive: **~p(d)>0~**.

      Moreover, $1+\dfrac{1}{d}=\dfrac{d+1}{d}$ and $\ln\left(\dfrac{d+1}{d}\right)=\ln(d+1)-\ln(d)$. We divide by $\ln(10)$: **$p(d)=\log(d+1)-\log(d)$**.
   b. We write the sum ~S~ with this formula:

      $$\begin{align*} S &= (\log(2)-\log(1))+(\log(3)-\log(2)) \\ &+\ldots+(\log(10)-\log(9)) \end{align*}$$

      Each term from $\log(2)$ to $\log(9)$ appears once with a plus sign and once with a minus sign. What remains is $\log(10)-\log(1)=1-0$. **The sum is equal to ~1~**: this is indeed a probability distribution.
   c. The calculator gives:

      | $d$ | $p(d)$ |
      | --- | --- |
      | $1$ | $0.301$ |
      | $2$ | $0.176$ |
      | $3$ | $0.125$ |
      | $4$ | $0.097$ |
      | $5$ | $0.079$ |
      | $6$ | $0.067$ |
      | $7$ | $0.058$ |
      | $8$ | $0.051$ |
      | $9$ | $0.046$ |

      ```barres
      titre: Benford's law
      axes: leading digit ; probability (in %)
      1 = 30.1 %
      2 = 17.6 %
      3 = 12.5 %
      4 = 9.7 %
      5 = 7.9 %
      6 = 6.7 %
      7 = 5.8 %
      8 = 5.1 %
      9 = 4.6 %
      valeurs: oui
      ```

2.
   a. For every $t\geqslant0$, $C'(t)=1\,000\ln(1.05)\,\mathrm{e}^{t\ln(1.05)}$. Since ~1.05>1~, $\ln(1.05)>0$, so $C'(t)>0$: **the function ~C~ is strictly increasing**.

      We divide by $1\,000$, then take the logarithm of two strictly positive numbers:

      $$\begin{align*} C(t)=1\,000d &\iff \mathrm{e}^{t\ln(1.05)}=d \\ &\iff t\ln(1.05)=\ln(d) \end{align*}$$

      Since $\ln(1.05)\ne0$, **this is equivalent to $t=\dfrac{\ln(d)}{\ln(1.05)}$**.
   b. The leading digit is ~d~ when $1\,000d\leqslant C(t)<1\,000(d+1)$. Since ~C~ is strictly increasing, this lasts from $t=\dfrac{\ln(d)}{\ln(1.05)}$ to $t=\dfrac{\ln(d+1)}{\ln(1.05)}$, that is for:

      $$\dfrac{\ln(d+1)-\ln(d)}{\ln(1.05)}=\dfrac{\ln\left(1+\frac{1}{d}\right)}{\ln(1.05)}$$

      For ~d=1~, we find $\dfrac{\ln(2)}{\ln(1.05)}\approx14.2$. For ~d=9~, we find $\dfrac{\ln(10/9)}{\ln(1.05)}\approx2.2$. **The leading digit is ~1~ for about ~14.2~ years, and ~9~ for only about ~2.2~ years.**
   c. We take ~d=10~ in question 2) a): we need $\dfrac{\ln(10)}{\ln(1.05)}\approx47.2$, that is **about ~47.2~ years**. The proportion of the time during which the leading digit is ~d~ is:

      $$\dfrac{\ln\left(1+\frac{1}{d}\right)}{\ln(1.05)}\times\dfrac{\ln(1.05)}{\ln(10)}=\dfrac{\ln\left(1+\frac{1}{d}\right)}{\ln(10)}$$

      **This is indeed ~p(d)~.** The number $\ln(1.05)$ has disappeared: with another growth rate, the times change, but **the proportions stay the same**. And from €$10\,000$ to €$100\,000$, everything starts again.

3.
   a. **For ~n=1~**, the powers with a single digit are ~1~, ~2~, ~4~ and ~8~. Only ~1~ starts with ~1~.

      **For $n\geqslant2$**, a number has ~n~ digits and starts with ~1~ when it is greater than or equal to $10^{n-1}$ and strictly less than $2\times10^{n-1}$. Since ~2^k~ tends to $+\infty$ as ~k~ tends to $+\infty$, there is a first power of ~2~ greater than or equal to $10^{n-1}$. We call it ~2^k~.

      The previous power satisfies $2^{k-1}<10^{n-1}$, so $2^k<2\times10^{n-1}$. Thus ~2^k~ has ~n~ digits and starts with ~1~.

      The smaller powers have fewer than ~n~ digits. The following ones are at least equal to $2^{k+1}\geqslant2\times10^{n-1}$: they are not suitable either. **So there is exactly one.**
   b. For each number of digits ~n~, from ~1~ to ~301~, there is only one power of ~2~ that starts with ~1~: the first one with ~n~ digits. It does not exceed $2^{999}$, which has ~301~ digits. **So there are ~301~ of them out of $1\,000$, that is ~30.1~%.** Benford's law predicts $p(1)\approx0.301$: the agreement is remarkable.
   c. We remove the last digit as long as at least two remain, then add ~1~ to the counter of the digit found:

      ```python
      def premier_chiffre(A):
          while A >= 10:
              A = A // 10
          return A

      compte = [0] * 10
      for k in range(1000):
          d = premier_chiffre(2 ** k)
          compte[d] = compte[d] + 1
      print(compte)
      ```

      The program prints `[0, 301, 176, 125, 97, 79, 69, 56, 52, 45]`. The first ~0~ is the counter of the digit ~0~, which never comes first. The law predicts ~301~, ~176~, ~125~, ~97~, ~79~, ~67~, ~58~, ~51~ and ~46~: **the differences do not exceed ~2~**.

4.
   a. Benford's law predicts $1\,000\times p(d)$ amounts starting with ~d~:

      | digit | recorded | predicted |
      | --- | --- | --- |
      | $1$ | $120$ | $301$ |
      | $2$ | $95$ | $176$ |
      | $3$ | $100$ | $125$ |
      | $4$ | $90$ | $97$ |
      | $5$ | $175$ | $79$ |
      | $6$ | $160$ | $67$ |
      | $7$ | $140$ | $58$ |
      | $8$ | $65$ | $51$ |
      | $9$ | $55$ | $46$ |

      There are ~475~ amounts starting with ~5~, ~6~ or ~7~, instead of the ~204~ predicted; those starting with ~1~ are far too rare. **The inspector may suspect that amounts were made up**: someone who invents numbers does not think of this law.

      **This is not a proof, only a clue.** There may be another reason, for example an item sold for €~59~ that comes up often. The difference shows where to look.
   b. **No.** Almost all adults are between ~100~ and ~199~ cm tall: almost all the heights start with ~1~. Benford's law is about numbers that spread over several powers of ~10~.
