We place an integer between two consecutive powers of ~10~: its common logarithm then gives its number of digits, and even its leading digit.

1. The smallest integer with ~n~ digits is $10^{n-1}$ and the smallest integer with ~n+1~ digits is $10^n$. So $10^{n-1}\leqslant A<10^n$.

   For every integer ~k~, $\log(10^k)=\dfrac{k\ln(10)}{\ln(10)}=k$. Moreover, $\ln$ is strictly increasing on $]0\,;+\infty[$ and $\ln(10)>0$, so $\log$ is strictly increasing. We apply it to the three members, which are strictly positive: **$n-1\leqslant\log(A)<n$**. Thus ~n-1~ is the greatest integer less than or equal to $\log(A)$.

   Now $\log\left(2^{100}\right)=\dfrac{100\ln(2)}{\ln(10)}=100\log(2)\approx30.103$, so ~n-1=30~. **$2^{100}$ has ~31~ digits.**

2. Let ~n~ be the number of digits of ~2^m~: $10^{n-1}\leqslant2^m<10^n$. Equality on the left is impossible. Indeed, $2^m\ne1$ because $m\geqslant1$, and the other powers of ~10~ are divisible by ~5~, which is not the case for ~2^m~. So $10^{n-1}<2^m$. These are integers: $10^{n-1}\leqslant2^m-1<10^n$. **The numbers ~2^m~ and ~2^m-1~ have the same number of digits.**

   So the number ~N~ has as many digits as $2^{136\,279\,841}$, whose common logarithm is:

   $$136\,279\,841\times\log(2)\approx41\,024\,319.945$$

   The given value of $\log(2)$ is accurate to within $10^{-11}$: the error on the product is less than ~0.002~. **The number ~N~ has $41\,024\,320$ digits.**

   With ~0.301~, we find $41\,020\,232.1$, so $41\,020\,233$ digits: **$4\,087$ are missing**. The small rounding error is multiplied by more than ~136~ million.

3. **The leading digit.** We have $\log\left(2^{136\,279\,841}\right)=41\,024\,319+s$, with $s\approx0.945$. We multiply by $\ln(10)$, then take the exponential:

   $$2^{136\,279\,841}=10^{41\,024\,319}\times10^s$$

   Now $10^s\approx8.8$: this number is between $8\times10^{41\,024\,319}$ and $9\times10^{41\,024\,319}$, so its leading digit is ~8~. It does not end in ~0~, so subtracting ~1~ changes only its last digit. **The leading digit of ~N~ is ~8~.**

   **The last digit.** The powers ~2~, ~4~, ~8~, ~16~, ~32~ end in ~2~, ~4~, ~8~, ~6~, ~2~. The last digit of $2^{k+1}$ depends only on that of ~2^k~: the list ~2~, ~4~, ~8~, ~6~ repeats with period ~4~. Since $136\,279\,841=4\times34\,069\,960+1$, the number $2^{136\,279\,841}$ ends in ~2~. **The last digit of ~N~ is ~1~.**

4. From question 2), ~2^m-1~ has as many digits as ~2^m~. It has at least $10^8$ of them if and only if $2^m\geqslant10^{99\,999\,999}$. Since $\log$ is strictly increasing, this is equivalent to:

   $$m\log(2)\geqslant99\,999\,999$$

   We divide by $\log(2)$, which is strictly positive: $m\geqslant\dfrac{99\,999\,999}{\log(2)}\approx332\,192\,806.2$. **We need $m\geqslant332\,192\,807$.** It is also necessary for ~2^m-1~ to be prime, and that is the whole difficulty.
