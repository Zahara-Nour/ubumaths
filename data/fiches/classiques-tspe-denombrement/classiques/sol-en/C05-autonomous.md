A path is encoded by a word made up of Ds (for a step to the right) and Hs (for a step upwards): counting paths means choosing places in a word.

1. A path from ~O~ to the point $(a\,;b)$ has exactly ~a~ steps D and ~b~ steps H, in any order. So its code is a word of ~a+b~ letters, of which ~a~ are the letter D, and each word of this type gives only one path. The word is fixed as soon as we know the places of the Ds: this is a combination of ~a~ places out of ~a+b~. **There are $\dbinom{a+b}{a}$ paths.**

   **From ~O~ to ~B~**, there are therefore $\dbinom{10}{6}=\dbinom{10}{4}=210$ paths.

   **Through ~A~.** There are $\dbinom{6}{4}=15$ paths from ~O~ to ~A~. From ~A~ to ~B~, there remain ~2~ steps D and ~2~ steps H: $\dbinom{4}{2}=6$ paths. By the multiplication principle, $15\times6=90$ paths go through ~A~.

   **The others**, of which there are $210-90=120$, avoid ~A~.

2.
   a. **First way.** We choose the places of the ~r~ upward steps among the ~m+n~ steps: $\dbinom{m+n}{r}$ paths.

      **Second way.** Let ~k~ be the number of upward steps among the first ~m~ steps: it is an integer from ~0~ to ~r~. For a fixed ~k~, we choose these ~k~ steps out of ~m~, then the ~r-k~ other upward steps among the last ~n~: $\dbinom{m}{k}\dbinom{n}{r-k}$ paths (multiplication principle). The cases ~k=0~, ~k=1~, …, ~k=r~ are disjoint and cover everything: we add (addition principle).

      Both ways count the same paths, so:

      $$\begin{align*} \dbinom{m+n}{r} &= \dbinom{m}{0}\dbinom{n}{r}+\dbinom{m}{1}\dbinom{n}{r-1} \\ &+\ldots+\dbinom{m}{r}\dbinom{n}{0} \end{align*}$$

   b. We take ~m=n=r~. The term number ~k~ is $\dbinom{n}{k}\dbinom{n}{n-k}$. By symmetry, $\dbinom{n}{n-k}=\dbinom{n}{k}$, so this term equals $\dbinom{n}{k}^2$. **We get:**

      $$\dbinom{n}{0}^2+\dbinom{n}{1}^2+\ldots+\dbinom{n}{n}^2=\dbinom{2n}{n}$$

3.
   a. The sum of Alice's coordinates starts from ~0~ and increases by ~1~ per minute. Bob's starts from ~2n~ and decreases by ~1~ per minute. After ~t~ minutes, they equal ~t~ and ~2n-t~. If they are at the same point, then ~t=2n-t~, so ~t=n~. **They can only meet after ~n~ minutes.**

      A choice of Alice's is forced only if she has already taken ~n~ steps in the same direction: so her first ~n~ choices are free. The same goes for Bob. For each of them, the $2^n$ sequences of ~n~ choices are equally likely, since the coin tosses are independent.

      After ~n~ minutes, Alice is at the point $(k\,;n-k)$ if she has taken ~k~ steps to the right: this is the case for $\dbinom{n}{k}$ sequences. Bob is there if he has taken ~k~ steps downwards and ~n-k~ to the left: again $\dbinom{n}{k}$ sequences. Their choices are independent, so they are both at this point with probability:

      $$\dfrac{1}{2^n}\dbinom{n}{k}\times\dfrac{1}{2^n}\dbinom{n}{k}=\dfrac{1}{4^n}\dbinom{n}{k}^2$$

      These events, for ~k~ from ~0~ to ~n~, are disjoint: we add their probabilities. From question 2) b):

      $$p(n)=\dfrac{1}{4^n}\dbinom{2n}{n}$$

      **For ~n=4~, $p(4)=\dfrac{70}{256}\approx0.273$.**
   b. We have $\dbinom{2n}{n}=\dfrac{(2n)!}{n!\times n!}$. Going from ~n~ to ~n+1~, the numerator is multiplied by $(2n+1)(2n+2)$, the denominator by $(n+1)^2$, and $4^n$ by ~4~:

      $$\dfrac{p(n+1)}{p(n)}=\dfrac{(2n+1)(2n+2)}{4(n+1)^2}=\dfrac{2n+1}{2n+2}$$

      We prove the inequality by induction.

      **Base case.** We have $p(1)=\dfrac{1}{4}\dbinom{2}{1}=\dfrac{1}{2}$ and $\dfrac{1}{\sqrt{2}}\approx0.707$: it is true for ~n=1~.

      **Inductive step.** Let $n\geqslant1$ be an integer such that $p(n)\leqslant\dfrac{1}{\sqrt{n+1}}$. Then:

      $$p(n+1)\leqslant\dfrac{2n+1}{2n+2}\times\dfrac{1}{\sqrt{n+1}}$$

      It is enough to show that this upper bound is less than or equal to $\dfrac{1}{\sqrt{n+2}}$. Everything is positive: we compare the squares, which amounts to showing that $(2n+1)^2(n+2)\leqslant4(n+1)^3$. We expand:

      $$\begin{align*} (2n+1)^2(n+2) &= 4n^3+12n^2+9n+2 \\ 4(n+1)^3 &= 4n^3+12n^2+12n+4 \end{align*}$$

      The difference equals ~3n+2~, which is positive: the inequality is true. So $p(n+1)\leqslant\dfrac{1}{\sqrt{n+2}}$.

      **Conclusion.** By induction, **$p(n)\leqslant\dfrac{1}{\sqrt{n+1}}$ for every integer $n\geqslant1$**.

      Since $0\leqslant p(n)$ and $\dfrac{1}{\sqrt{n+1}}$ tends to ~0~, the squeeze theorem gives: **$p(n)$ tends to ~0~**. The larger the grid, the less likely Alice and Bob are to meet, and this probability becomes as small as we like.
