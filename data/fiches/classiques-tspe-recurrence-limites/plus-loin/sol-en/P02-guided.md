In the mean of a very large number of terms, the first terms hardly count any more: the later terms, close to the limit, impose their value.

1.
   a. $$\begin{align*} c_1 &= 1 \\ c_2 &= \dfrac{1}{2}\left(1+\dfrac{1}{2}\right)=\dfrac{3}{4} \\ c_3 &= \dfrac{1}{3}\left(\dfrac{3}{2}+\dfrac{1}{3}\right)=\dfrac{11}{18} \\ c_4 &= \dfrac{1}{4}\left(\dfrac{11}{6}+\dfrac{1}{4}\right)=\dfrac{25}{48} \end{align*}$$

   b. The terms of the sequence ~(u_n)~ are ~-1~, ~1~, ~-1~, ~1~… So ~c_1=-1~, ~c_2=0~, $c_3=-\dfrac{1}{3}$ and ~c_4=0~.

      **If ~n~ is even**, the terms can be grouped in pairs, and each pair adds up to ~-1+1=0~. The sum is zero, so ~c_n=0~.

      **If ~n~ is odd**, the sum of the first ~n-1~ terms is zero, which leaves the last term, equal to ~-1~. So $c_n=-\dfrac{1}{n}$.

      In both cases:

      $$-\dfrac{1}{n}\leqslant c_n\leqslant0$$

      Now $\lim\limits_{n \to +\infty} \left(-\dfrac{1}{n}\right)=0$. By the squeeze theorem, **the sequence ~(c_n)~ converges to ~0~**.

   c. **No.** The sequence with general term ~(-1)^n~ takes the values ~-1~ and ~1~ in turn: it has no limit. Yet the sequence of its means converges to ~0~.

2.
   a. We have $\dfrac{1}{n}<0.01$ if and only if ~n>100~: the first inequality is true **from ~n=101~ onwards**. Since $\dfrac{\epsilon}{2}=0.005$ and $\dfrac{1}{n}<0.005$ if and only if ~n>200~, the second is true **from ~n=201~ onwards**. If we ask for twice the accuracy, we wait longer, but we get there.

   b. On the one hand, $|3+(-5)+1|=|-1|=1$. On the other hand, $|3|+|-5|+|1|=9$. We do have $1\leqslant9$.

3.
   a. The number $\dfrac{\epsilon}{2}$ is strictly positive and ~(u_n)~ has limit ~0~. By the definition of a limit, $|u_n|<\dfrac{\epsilon}{2}$ from some value of ~n~ onwards. Let ~N~ be this value, with ~N>=1~: in particular, the inequality is true for every integer ~n>N~.

   b. Let ~n>N~. We apply the triangle inequality to the sum of the first ~n~ terms, then divide by ~n>0~:

      $$|c_n|\leqslant\dfrac{|u_1|+|u_2|+\ldots+|u_n|}{n}$$

      In the numerator, the first ~N~ terms add up to ~A~. The next ~n-N~ terms, from $|u_{N+1}|$ to $|u_n|$, are all less than $\dfrac{\epsilon}{2}$. So their sum is less than $(n-N)\times\dfrac{\epsilon}{2}$. Hence:

      $$|c_n|\leqslant\dfrac{A}{n}+\dfrac{n-N}{n}\times\dfrac{\epsilon}{2}$$

      Since $0<n-N\leqslant n$, we have $\dfrac{n-N}{n}\leqslant1$, so:

      $$|c_n|\leqslant\dfrac{A}{n}+\dfrac{\epsilon}{2}$$

   c. The number ~A~ is fixed, so $\lim\limits_{n \to +\infty} \dfrac{A}{n}=0$. Since $\dfrac{\epsilon}{2}>0$, we have $\dfrac{A}{n}<\dfrac{\epsilon}{2}$ from some value ~n=M~ onwards.

      For every integer ~n~ greater than both ~N~ and ~M~:

      $$|c_n|<\dfrac{\epsilon}{2}+\dfrac{\epsilon}{2}=\epsilon$$

      So $|c_n|<\epsilon$ from some value of ~n~ onwards. The number $\epsilon>0$ was arbitrary: **the sequence ~(c_n)~ has limit ~0~**.

4. The sequence ~(u_n)~ converges to $\ell$, so the sequence with general term $u_n-\ell$ has limit ~0~. By question 3), the sequence of its means also has limit ~0~. Now this mean is:

   $$\begin{align*} & \dfrac{(u_1-\ell)+\ldots+(u_n-\ell)}{n} \\ &= \dfrac{(u_1+\ldots+u_n)-n\ell}{n} \\ &= c_n-\ell \end{align*}$$

   So $\lim\limits_{n \to +\infty} (c_n-\ell)=0$ and, adding $\ell$, **$\lim\limits_{n \to +\infty} c_n=\ell$**.

5.
   a. In the sum, all the intermediate terms cancel out in pairs:

      $$\begin{align*} & u_1+u_2+\ldots+u_n \\ &= (x_1-x_0)+(x_2-x_1)+\ldots+(x_n-x_{n-1}) \\ &= x_n-x_0 \end{align*}$$

   b. The sequence with general term ~x_{n+1}-x_n~ has limit $\ell$. The sequence ~(u_n)~ contains the same terms, shifted by one place: it also has limit $\ell$. By Cesàro's theorem, the sequence of its means converges to $\ell$:

      $$\lim\limits_{n \to +\infty} \dfrac{x_n-x_0}{n}=\ell$$

      Now, for every integer ~n>=1~:

      $$\dfrac{x_n}{n}=\dfrac{x_n-x_0}{n}+\dfrac{x_0}{n}$$

      The number ~x_0~ is fixed, so $\dfrac{x_0}{n}$ has limit ~0~. By the sum of limits, **$\lim\limits_{n \to +\infty} \dfrac{x_n}{n}=\ell$**.

6.
   a. For every natural number ~n~, let ~P(n)~ be the statement "~y_n>0~".

      **Base case.** ~y_0=1>0~: ~P(0)~ is true.

      **Inductive step.** Let ~n~ be a natural number such that ~P(n)~ is true, that is, ~y_n>0~. Then ~1+y_n+y_n^2>0~. The number ~y_{n+1}~ is the quotient of two strictly positive numbers, so ~y_{n+1}>0~: ~P(n+1)~ is true.

      **Conclusion.** The statement is true for ~n=0~ and passes from each integer to the next: **~y_n>0~ for every natural number ~n~**.

      Since ~y_n>0~, we have ~1+y_n+y_n^2>1~. Dividing the strictly positive number ~y_n~ by a number greater than ~1~ gives a smaller number: ~y_{n+1}<y_n~. The sequence ~(y_n)~ is **decreasing**.

   b. The sequence ~(y_n)~ is decreasing and bounded below by ~0~, so **it converges** to a real number ~L~. Taking limits in ~y_n>0~, we get ~L>=0~.

      The recurrence relation can be written:

      $$y_{n+1}(1+y_n+y_n^2)=y_n$$

      The sequences ~(y_n)~ and ~(y_{n+1})~ have the same limit ~L~. By the sum and product of limits, the left-hand side tends to ~L(1+L+L^2)~; the right-hand side tends to ~L~. Since a limit is unique:

      $$\begin{align*} L(1+L+L^2) &= L \\ L+L^2+L^3 &= L \\ L^2(1+L) &= 0 \end{align*}$$

      Since ~L>=0~, we have ~1+L>0~. So ~L^2=0~, that is, **~L=0~**.

   c. All the terms are non-zero, so we can take reciprocals:

      $$\begin{align*} \dfrac{1}{y_{n+1}} &= \dfrac{1+y_n+y_n^2}{y_n} \\ &= \dfrac{1}{y_n}+1+y_n \end{align*}$$

      So we do have $\dfrac{1}{y_{n+1}}-\dfrac{1}{y_n}=1+y_n$.

   d. Let $x_n=\dfrac{1}{y_n}$. By question 6) c), ~x_{n+1}-x_n=1+y_n~. Now ~(y_n)~ has limit ~0~, so:

      $$\lim\limits_{n \to +\infty} (x_{n+1}-x_n)=1$$

      By question 5) b), with $\ell=1$, the sequence with general term $\dfrac{x_n}{n}=\dfrac{1}{n\times y_n}$ has limit ~1~. This limit is not zero: taking reciprocals, **$\lim\limits_{n \to +\infty} n\times y_n=1$**.

   e. We replace ~y~ by the next term, ~n~ times:

      ```python
      def produit(n):
          y = 1
          for k in range(n):
              y = y / (1 + y + y ** 2)
          return n * y
      ```

      We obtain about ~0.746~ for ~n=10~, ~0.948~ for ~n=100~ and ~0.992~ for ~n=1000~. These values get closer to ~1~, as expected. So, for large ~n~, ~y_n~ is close to $\dfrac{1}{n}$: Cesàro's theorem gives the speed at which the sequence tends to ~0~, even though we have no simple formula for ~y_n~.
