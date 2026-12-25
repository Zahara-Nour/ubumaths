We count the derangements step by step, then we compare their proportion with a fixed number: $\dfrac{1}{\mathrm{e}}$.

1.
   a. There are **$n!$ distributions**, because they are the permutations of the ~n~ numbers. They are equally likely, so:

      $$p(n)=\dfrac{D(n)}{n!}$$

   b. A single guest necessarily takes back their own hat: **$D(1)=0$**. Two guests must swap their hats: **$D(2)=1$**. For ~n=3~, we write in order the hats of guests ~1~, ~2~ and ~3~. The derangements are 231 and 312, so **$D(3)=2$**.
   c. The derangements in which guest ~1~ takes hat ~2~ are 2143, 2341 and 2413: there are ~3~ of them. The three hats ~2~, ~3~ and ~4~ play the same role for guest ~1~. The cases are disjoint, so, by the addition principle, **$D(4)=3\times3=9$** and $p(4)=\dfrac{9}{24}=0.375$.

2.
   a. Guest ~n~ takes a hat other than their own: **there are ~n-1~ possible values for ~k~**.
   b. Guests ~n~ and ~k~ have swapped their hats. The ~n-2~ other guests share their ~n-2~ hats, and none of them may have their own: **there are $D(n-2)$ derangements**.
   c. We set aside guest ~n~ and hat ~k~, which they took. There remain ~n-1~ guests, from ~1~ to ~n-1~, and ~n-1~ hats: all except hat ~k~. Each guest has exactly one forbidden hat: their own for the guests other than ~k~, and hat ~n~ for guest ~k~. If we change the number ~n~ of this hat into ~k~, we get exactly a derangement of ~n-1~ guests, and each one is obtained only once. **There are $D(n-1)$ of them.**
   d. For a fixed ~k~, cases b) and c) are disjoint and cover everything: by the addition principle, there are $D(n-1)+D(n-2)$ derangements. This number does not depend on ~k~, and there are ~n-1~ choices for ~k~. By the multiplication principle:

      $$D(n)=(n-1)\left(D(n-1)+D(n-2)\right)$$

      We calculate **$D(5)=4\times(9+2)=44$** and **$D(6)=5\times(44+9)=265$**.

3.
   a. **Base case.** For ~n=2~: $2D(1)+(-1)^2=0+1=1=D(2)$. The equality is true.

      **Inductive step.** Let $n\geqslant2$ be an integer such that $D(n)=nD(n-1)+(-1)^n$. Then $nD(n-1)=D(n)-(-1)^n$. We apply the relation of question 2) d) at rank ~n+1~, which is at least ~3~:

      $$\begin{align*} D(n+1) &= n\left(D(n)+D(n-1)\right) \\ &= nD(n)+nD(n-1) \\ &= nD(n)+D(n)-(-1)^n \\ &= (n+1)D(n)+(-1)^{n+1} \end{align*}$$

      The equality is true at rank ~n+1~.

      **Conclusion.** By induction, **$D(n)=nD(n-1)+(-1)^n$ for every integer $n\geqslant2$**.
   b. We divide by $n!=n\times(n-1)!$:

      $$\begin{align*} p(n) &= \dfrac{nD(n-1)}{n\times(n-1)!}+\dfrac{(-1)^n}{n!} \\ &= p(n-1)+\dfrac{(-1)^n}{n!} \end{align*}$$

      We find $p(5)=0.375-\dfrac{1}{120}\approx0.3667$ and $p(6)=p(5)+\dfrac{1}{720}\approx0.3681$. **The probabilities change less and less**: they seem to settle around ~0.368~.

4.
   a. We have $I(0)=\displaystyle\int_0^1\mathrm{e}^x\,\mathrm{d}x=\mathrm{e}-1$. For $n\geqslant1$, we integrate by parts. We differentiate $x\mapsto x^n$, with derivative $x\mapsto nx^{n-1}$, and as an antiderivative of $x\mapsto\mathrm{e}^x$ we take the function itself. These functions are differentiable, with continuous derivatives, on $[0\,;1]$:

      $$\begin{align*} I(n) &= \left[x^n\mathrm{e}^x\right]_0^1-\int_0^1 nx^{n-1}\mathrm{e}^x\,\mathrm{d}x \\ &= \mathrm{e}-nI(n-1) \end{align*}$$

      Indeed, $x^n\mathrm{e}^x$ equals $\mathrm{e}$ at ~1~ and ~0~ at ~0~, because $n\geqslant1$. So **$I(1)=\mathrm{e}-(\mathrm{e}-1)=1$**.
   b. **Base case.** For ~n=1~: $\dfrac{1}{\mathrm{e}}-\dfrac{I(1)}{\mathrm{e}\times1!}=\dfrac{1}{\mathrm{e}}-\dfrac{1}{\mathrm{e}}=0=p(1)$. The equality is true.

      **Inductive step.** Let $n\geqslant1$ be an integer for which the equality is true. From question 4) a), $I(n+1)=\mathrm{e}-(n+1)I(n)$, so $I(n)=\dfrac{\mathrm{e}-I(n+1)}{n+1}$. We substitute, with $(n+1)\times n!=(n+1)!$:

      $$\begin{align*} p(n) &= \dfrac{1}{\mathrm{e}}+\dfrac{(-1)^n(\mathrm{e}-I(n+1))}{\mathrm{e}\times(n+1)!} \\ &= \dfrac{1}{\mathrm{e}}+\dfrac{(-1)^n}{(n+1)!}+\dfrac{(-1)^{n+1}I(n+1)}{\mathrm{e}\times(n+1)!} \end{align*}$$

      Now $p(n+1)=p(n)+\dfrac{(-1)^{n+1}}{(n+1)!}$ from question 3) b). The second term cancels out:

      $$p(n+1)=\dfrac{1}{\mathrm{e}}+\dfrac{(-1)^{n+1}I(n+1)}{\mathrm{e}\times(n+1)!}$$

      The equality is true at rank ~n+1~.

      **Conclusion.** By induction, **the equality is true for every integer $n\geqslant1$**.
   c. For every ~x~ in $[0\,;1]$, $0\leqslant\mathrm{e}^x\leqslant\mathrm{e}$ and $x^n\geqslant0$, so $0\leqslant x^n\mathrm{e}^x\leqslant\mathrm{e}x^n$. Integration preserves the order:

      $$0\leqslant I(n)\leqslant\mathrm{e}\int_0^1x^n\,\mathrm{d}x=\dfrac{\mathrm{e}}{n+1}$$

      We deduce the distance between $p(n)$ and $\dfrac{1}{\mathrm{e}}$:

      $$\left|p(n)-\dfrac{1}{\mathrm{e}}\right|=\dfrac{I(n)}{\mathrm{e}\times n!}\leqslant\dfrac{1}{(n+1)\times n!}=\dfrac{1}{(n+1)!}$$

      This upper bound tends to ~0~. By the squeeze theorem, **$p(n)$ tends to $\dfrac{1}{\mathrm{e}}\approx0.3679$**. From ~10~ guests on, the difference is at most $\dfrac{1}{11!}$, which is less than $3\times10^{-8}$. **With ~10~ or $10\,000$ guests, the probability is practically the same**, about ~0.368~.
   d. We multiply the previous inequality by $n!$. Since $n!\times p(n)=D(n)$:

      $$\left|D(n)-\dfrac{n!}{\mathrm{e}}\right|\leqslant\dfrac{n!}{(n+1)!}=\dfrac{1}{n+1}$$

      For $n\geqslant2$, this distance is at most $\dfrac{1}{3}$, so less than $\dfrac{1}{2}$. **The integer $D(n)$ is therefore the integer nearest to $\dfrac{n!}{\mathrm{e}}$.** With a calculator, $\dfrac{10!}{\mathrm{e}}\approx1\,334\,960.92$, so **$D(10)=1\,334\,961$**.

5.
   a. If guest ~i~ has their own hat, the ~n-1~ other guests share the ~n-1~ other hats, with no constraint: there are $(n-1)!$ distributions. They are equally likely:

      $$P(X_i=1)=\dfrac{(n-1)!}{n!}=\dfrac{1}{n}$$

      So $E(X_i)=1\times\dfrac{1}{n}+0\times\left(1-\dfrac{1}{n}\right)=\dfrac{1}{n}$.
   b. Each guest who has their own hat adds ~1~ to the sum, the others add ~0~: $X=X_1+X_2+\ldots+X_n$. By linearity of expectation:

      $$E(X)=n\times\dfrac{1}{n}=1$$

      **On average, only one guest takes back their own hat, whatever the number of guests.**

6. We have a derangement if no number is in its own place. So we can return `True` only after checking all the guests.

   ```python
   from random import shuffle

   def derangement(n):
       chapeaux = list(range(n))
       shuffle(chapeaux)
       for i in range(n):
           if chapeaux[i] == i :
               return False
       return True

   def frequence(n, essais):
       total = 0
       for j in range(essais):
           if derangement(n):
               total = total + 1
       return total / essais
   ```

   The result changes with each run. With $10\,000$ trials, **the frequency is most often between ~0.36~ and ~0.38~**, which agrees with $\dfrac{1}{\mathrm{e}}\approx0.368$.
