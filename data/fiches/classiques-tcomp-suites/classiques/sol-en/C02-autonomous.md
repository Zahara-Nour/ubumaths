We reduce the country population to a geometric sequence by measuring its gap from an equilibrium value.

1. Each year, ~92~% of country dwellers stay in the country and ~2~% of town dwellers arrive there. The total is constant, so $v_n=1000-r_n$:

   $$\begin{align*} r_{n+1} &= 0.92r_n+0.02(1000-r_n) \\ &= 0.9r_n+20 \end{align*}$$

   The constant sequence equal to ~c~ satisfies this relation if $c=0.9c+20$, that is $0.1c=20$, so ~c=200~. Let $w_n=r_n-200$:

   $$\begin{align*} w_{n+1} &= 0.9r_n+20-200 \\ &= 0.9(r_n-200) \\ &= 0.9w_n \end{align*}$$

   The sequence ~(w_n)~ is geometric, with common ratio ~0.9~ and first term $w_0=700-200=500$. So $w_n=500\times0.9^n$ and **$r_n=200+500\times0.9^n$**.

2. **Increasing or decreasing.** We calculate the difference between two consecutive terms:

   $$\begin{align*} r_{n+1}-r_n &= 500\times0.9^n\times(0.9-1) \\ &= -50\times0.9^n \end{align*}$$

   It is strictly negative: **the number of country dwellers decreases every year**, and the number of town dwellers, $1000-r_n$, increases.

   **Limits.** Since $0<0.9<1$, $\lim\limits_{n \to +\infty} 0.9^n=0$. So **$\lim\limits_{n \to +\infty} r_n=200$ and $\lim\limits_{n \to +\infty} v_n=800$**. The countryside loses inhabitants, but it does not empty out.

   **Majority.** Town dwellers are more numerous when $r_n<500$. Now $r_4=528.05$ and $r_5=495.245$, and the sequence is decreasing. **Town dwellers become more numerous after ~5~ years.**

   **The ~210~ thousand threshold.** We calculate the terms as long as they are greater than ~210~.

   ```python
   n = 0
   r = 700
   while r > 210:
       r = 0.9 * r + 20
       n = n + 1
   print(n)
   ```

   The program prints `38`: $r_{37}\approx210.14$ and $r_{38}\approx209.12$. **At most ~210~ thousand country dwellers are left after ~38~ years.**

3. At equilibrium, $0.08\times200=16$ thousand people leave the country each year, and $0.02\times800=16$ thousand leave the town. **The exodus is not over: sixteen thousand people move in each direction every year.** The departures balance out, so the populations no longer change.

   With ~r_0=50~, the sequence ~(w_n)~ is still geometric with common ratio ~0.9~, but $w_0=50-200=-150$. So $r_n=200-150\times0.9^n$. We have $r_{n+1}-r_n=15\times0.9^n>0$: the number of country dwellers increases. Its limit is still ~200~. **The long-run situation is the same: it does not depend on the starting point.**

4. Let ~t~ be the required proportion. The relation becomes:

   $$\begin{align*} r_{n+1} &= 0.92r_n+t(1000-r_n) \\ &= (0.92-t)r_n+1000t \end{align*}$$

   At equilibrium, the departures balance out. With ~400~ thousand country dwellers and ~600~ thousand town dwellers, we need $0.08\times400=t\times600$, so $t=\dfrac{32}{600}=\dfrac{4}{75}$. **The proportion must be $\dfrac{4}{75}$, that is about ~5.3~%.**

   Let us check the limit. The coefficient of ~r_n~ is $\dfrac{69}{75}-\dfrac{4}{75}=\dfrac{13}{15}$. The constant sequence equal to ~400~ satisfies the same relation as ~(r_n)~. Subtracting:

   $$r_{n+1}-400=\dfrac{13}{15}(r_n-400)$$

   So the sequence with general term $r_n-400$ is geometric with common ratio $\dfrac{13}{15}$. With ~r_0=700~, we obtain $r_n=400+300\times\left(\dfrac{13}{15}\right)^n$. Since $0<\dfrac{13}{15}<1$, **$\lim\limits_{n \to +\infty} r_n=400$**: the target is reached in the long run.
