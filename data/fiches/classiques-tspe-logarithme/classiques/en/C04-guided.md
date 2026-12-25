A prime number is an integer greater than or equal to ~2~ that is divisible only by ~1~ and by itself. In December 2026, the largest known prime is $N=2^{136\,279\,841}-1$, discovered in October 2024. No calculator can display it. How many digits does it have?

For ~x>0~, we define $\log(x)=\dfrac{\ln(x)}{\ln(10)}$: this is the **common logarithm**, or logarithm to base 10, of ~x~. For every real number ~y~, we define $10^y=\mathrm{e}^{y\ln(10)}$. The **integer part** of a positive real number is the greatest integer less than or equal to it: that of ~3.7~ is ~3~.

1. Counting digits.
   a. Let $A\geqslant1$ be an integer written with ~n~ digits. Explain why $10^{n-1}\leqslant A<10^n$. Deduce that $n-1\leqslant\log(A)<n$, then that ~n~ is the integer part of $\log(A)$, plus ~1~.
   b. Let ~m~ be a natural number. Show that $\log(2^m)=m\log(2)$. How many digits does $2^{100}$ have?
   c. The Python function below counts the digits of ~A~ by dividing by ~10~ as many times as necessary. Complete it (`A // 10` is the whole-number quotient of ~A~ by ~10~), then check the result of the previous question.

      ```python
      def nb_chiffres(A):
          n = 1
          while .........:
              A = A // 10
              n = .........
          return n
      ```

2. The number of digits of ~N~.
   a. Let ~m~ be an integer, $m\geqslant1$. Why is ~2^m~ not a power of ~10~? Deduce that ~2^m~ and ~2^m-1~ have the same number of digits.
   b. We are given $\log(2)\approx0.30102999566$. How many digits does ~N~ have? How many pages are needed to print it, with $3\,000$ digits per page?
   c. A student used $\log(2)\approx0.301$. How many digits does this give? Where does the difference come from?
3. The leading digit and the last digit of ~N~.
   a. Show that $2^{136\,279\,841}=10^{41\,024\,319}\times10^s$, where $s\approx0.945$. Deduce the leading digit of ~N~.
   b. Observe the last digit of ~2~, ~2^2~, ~2^3~, ~2^4~, ~2^5~… Deduce that of ~N~.
4. A prize is promised to whoever finds a prime number with at least one hundred million digits. We look for a number of the form ~2^m-1~. From which integer ~m~ onwards does it have enough digits?
5. With three digits ~9~, we can write $9^{(9^9)}$. How many digits does this number have? We are given $\log(9)\approx0.95424250944$.
