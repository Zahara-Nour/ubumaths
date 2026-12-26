An integer with ~n~ digits lies between two consecutive powers of ~10~. The common logarithm reads the exponent directly, and so the number of digits.

1.
   a. The smallest integer with ~n~ digits is $10^{n-1}$ (a ~1~ followed by ~n-1~ zeros). The smallest integer with ~n+1~ digits is $10^n$. So **$10^{n-1}\leqslant A<10^n$**.

      For every integer ~k~, $\log(10^k)=\dfrac{k\ln(10)}{\ln(10)}=k$. Moreover, $\ln$ is strictly increasing on $]0\,;+\infty[$ and $\ln(10)>0$, so $\log$ is also strictly increasing. We apply it to the three members, which are strictly positive: **$n-1\leqslant\log(A)<n$**.

      The greatest integer less than or equal to $\log(A)$ is therefore ~n-1~. **Thus ~n~ is the integer part of $\log(A)$, plus ~1~.**
   b. We have $\log(2^m)=\dfrac{m\ln(2)}{\ln(10)}$, so **$\log(2^m)=m\log(2)$**. For ~m=100~, $100\log(2)\approx30.103$, whose integer part is ~30~. **$2^{100}$ has ~31~ digits.**
   c. As long as ~A~ has at least two digits, we remove the last one and count one more:

      ```python
      def nb_chiffres(A):
          n = 1
          while A >= 10:
              A = A // 10
              n = n + 1
          return n
      ```

      `nb_chiffres(2**100)` returns ~31~: **this is the result given by the formula**.

2.
   a. The number ~2^m~ is not equal to ~1~, because $m\geqslant1$. The other powers of ~10~ (~10~, ~100~, $1\,000$…) end in ~0~: they are divisible by ~5~. Now ~2^m~ is a product of ~2~s, so it is not divisible by ~5~. **So ~2^m~ is not a power of ~10~.**

      Let ~n~ be the number of digits of ~2^m~. Then $10^{n-1}\leqslant2^m$, and equality is impossible: $10^{n-1}<2^m$. These are integers, so $10^{n-1}\leqslant2^m-1$. Moreover, $2^m-1<2^m<10^n$. **So the number ~2^m-1~ also has ~n~ digits.**
   b. We calculate:

      $$136\,279\,841\times0.30102999566\approx41\,024\,319.945$$

      The given value of $\log(2)$ is accurate to within $10^{-11}$: the error on the product is less than ~0.002~, and it does not change the integer part. **The number ~N~ has $41\,024\,320$ digits.**

      Next, $\dfrac{41\,024\,320}{3\,000}\approx13\,674.8$: **we need $13\,675$ pages**.
   c. $136\,279\,841\times0.301\approx41\,020\,232.1$. **The student finds $41\,020\,233$ digits**, that is $4\,087$ fewer. The error on $\log(2)$ is about ~0.00003~, but it is multiplied by more than ~136~ million. **Never round before the end.**

3.
   a. Let ~s~ be the decimal part of $\log\left(2^{136\,279\,841}\right)$. We have:

      $$\ln\left(2^{136\,279\,841}\right)=(41\,024\,319+s)\ln(10)$$

      We take the exponential: **$2^{136\,279\,841}=10^{41\,024\,319}\times10^s$**, where $s\approx0.945$.

      Now $10^s\approx8.8$. So the number $2^{136\,279\,841}$ is between $8\times10^{41\,024\,319}$ and $9\times10^{41\,024\,319}$: its leading digit is ~8~. Since it does not end in ~0~, subtracting ~1~ changes only its last digit. **The leading digit of ~N~ is ~8~.**
   b. The first powers of ~2~ are ~2~, ~4~, ~8~, ~16~, ~32~. The last digit of $2^{k+1}$ depends only on that of ~2^k~: the last digits ~2~, ~4~, ~8~, ~6~ therefore repeat with period ~4~.

      Now $136\,279\,841=4\times34\,069\,960+1$. So $2^{136\,279\,841}$ ends like ~2^1~, in ~2~. **The last digit of ~N~ is ~1~.**

4. From question 2) a), ~2^m-1~ has as many digits as ~2^m~. It has at least $10^8$ of them if and only if the integer part of $m\log(2)$ is at least $10^8-1$, that is:

   $$m\log(2)\geqslant99\,999\,999$$

   We divide by $\log(2)$, which is strictly positive: $m\geqslant\dfrac{99\,999\,999}{\log(2)}\approx332\,192\,806.2$. **We need $m\geqslant332\,192\,807$.** Having enough digits is not sufficient: ~2^m-1~ must also be prime, and that is the whole difficulty.

5. The exponent is $9^9=387\,420\,489$. As for the powers of ~2~:

   $$\begin{align*} \log\left(9^{(9^9)}\right) &= 387\,420\,489\times\log(9) \\ &\approx369\,693\,099.6 \end{align*}$$

   **This number has $369\,693\,100$ digits**: about nine times more than ~N~.
