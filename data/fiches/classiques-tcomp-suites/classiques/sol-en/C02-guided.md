We reduce the country population to a geometric sequence by measuring its gap from an equilibrium value.

1.
   a. In the first year, $0.08\times700=56$ thousand country dwellers move to town and $0.02\times300=6$ thousand town dwellers move to the country. So:

      $$\begin{align*} r_1 &= 700-56+6=650 \\ v_1 &= 300+56-6=350 \end{align*}$$

   b. Each year, ~92~% of country dwellers stay in the country and ~2~% of town dwellers arrive there, so $r_{n+1}=0.92r_n+0.02v_n$. The total is constant, so $v_n=1000-r_n$. We substitute:

      $$\begin{align*} r_{n+1} &= 0.92r_n+0.02(1000-r_n) \\ &= 0.92r_n+20-0.02r_n \\ &= 0.9r_n+20 \end{align*}$$

2.
   a. The constant sequence equal to ~c~ works if $c=0.9c+20$, that is $0.1c=20$. **We obtain ~c=200~.**
   b. For every natural number ~n~:

      $$\begin{align*} w_{n+1} &= r_{n+1}-200 \\ &= 0.9r_n+20-200 \\ &= 0.9r_n-180 \\ &= 0.9(r_n-200) \\ &= 0.9w_n \end{align*}$$

      **The sequence ~(w_n)~ is geometric, with common ratio ~0.9~ and first term** $w_0=700-200=500$.

   c. We deduce that $w_n=500\times0.9^n$. Since $r_n=w_n+200$, **for every natural number ~n~, $r_n=200+500\times0.9^n$**.

3.
   a. We study the sign of the difference between two consecutive terms:

      $$\begin{align*} r_{n+1}-r_n &= 500\times0.9^{n+1}-500\times0.9^n \\ &= 500\times0.9^n\times(0.9-1) \\ &= -50\times0.9^n \end{align*}$$

      This number is strictly negative, so **the sequence ~(r_n)~ is decreasing**.

   b. Since $0<0.9<1$, $\lim\limits_{n \to +\infty} 0.9^n=0$. So **$\lim\limits_{n \to +\infty} r_n=200$**. Since $v_n=1000-r_n$, **$\lim\limits_{n \to +\infty} v_n=800$**. In the long run, the region has about ~200~ thousand country dwellers and ~800~ thousand town dwellers: **the countryside loses inhabitants, but it does not empty out**.

4.
   a. Town dwellers outnumber country dwellers when $r_n<500$. We calculate the next terms:

      $$\begin{align*} r_2 &= 0.9\times650+20=605 \\ r_3 &= 0.9\times605+20=564.5 \\ r_4 &= 0.9\times564.5+20=528.05 \\ r_5 &= 0.9\times528.05+20=495.245 \end{align*}$$

      The sequence is decreasing, so ~r_n~ then stays below ~500~. **Town dwellers become more numerous after ~5~ years.**

   b. We calculate the terms as long as more than ~210~ thousand country dwellers are left.

      ```python
      n = 0
      r = 700
      while r > 210:
          r = 0.9 * r + 20
          n = n + 1
      print(n)
      ```

      **The program prints `38`**: $r_{37}\approx210.14$ and $r_{38}\approx209.12$.

5.
   a. At equilibrium, there are ~200~ thousand country dwellers and ~800~ thousand town dwellers. Each year, $0.08\times200=16$ thousand people leave the country and $0.02\times800=16$ thousand leave the town. **The exodus does not stop: sixteen thousand people move in each direction every year.** The departures balance out, so the populations no longer change.
   b. The recurrence relation is the same, so ~(w_n)~ is still geometric with common ratio ~0.9~. Only the first term changes: $w_0=50-200=-150$. So:

      $$r_n=200-150\times0.9^n$$

      Then $r_{n+1}-r_n=-150\times0.9^n\times(0.9-1)=15\times0.9^n>0$: the sequence is increasing. Since $0.9^n$ tends to ~0~, it still tends to ~200~. **This time the number of country dwellers increases, but it approaches the same value**: the equilibrium does not depend on the starting point.

6.
   a. Each year, ~92~% of country dwellers stay and a proportion ~t~ of town dwellers arrives:

      $$\begin{align*} r_{n+1} &= 0.92r_n+t(1000-r_n) \\ &= 0.92r_n+1000t-t\times r_n \\ &= (0.92-t)r_n+1000t \end{align*}$$

   b. The constant sequence equal to ~400~ works if:

      $$\begin{align*} 400 &= (0.92-t)\times400+1000t \\ 400 &= 368+600t \\ 600t &= 32 \\ t &= \dfrac{32}{600}=\dfrac{4}{75} \end{align*}$$

      **We need $t=\dfrac{4}{75}$, that is about ~5.3~% of town dwellers each year.** We find again that the departures balance out: ~8~% of ~400~ thousand country dwellers and a proportion ~t~ of ~600~ thousand town dwellers both make ~32~ thousand people.

   c. For this value, the coefficient of ~r_n~ is:

      $$0.92-t=\dfrac{69}{75}-\dfrac{4}{75}=\dfrac{65}{75}=\dfrac{13}{15}$$

      The sequence ~(r_n)~ and the constant sequence equal to ~400~ satisfy the same relation. Subtracting, $r_{n+1}-400=\dfrac{13}{15}(r_n-400)$. So the sequence with general term $r_n-400$ is geometric, with common ratio $\dfrac{13}{15}$ and first term $700-400=300$:

      $$r_n=400+300\times\left(\dfrac{13}{15}\right)^n$$

      Since $0<\dfrac{13}{15}<1$, **$\lim\limits_{n \to +\infty} r_n=400$**: the region's target is reached in the long run.
