A path is encoded by a word made up of Ds and Hs: counting paths means choosing places in a word.

1.
   a. The path in the figure has the code **DHHDDHDDHD**. To go from ~O~ to ~B~, one must move ~6~ squares to the right and ~4~ upwards, without ever going back. So every path has exactly ~6~ steps D and ~4~ steps H, that is, ~10~ steps. Conversely, every word of ~10~ letters with ~6~ Ds gives one path from ~O~ to ~B~, and only one.
   b. Such a word is fixed as soon as we know the places of the ~4~ letters H among the ~10~ places. This is a combination:

      $$\dbinom{10}{4}=\dfrac{10\times9\times8\times7}{4\times3\times2\times1}=210$$

      **There are ~210~ paths from ~O~ to ~B~.**
   c. The code has ~a+b~ letters, of which ~a~ are the letter D. We choose the places of the Ds: **there are $\dbinom{a+b}{a}$ paths**.

2.
   a. A path that goes through ~A~ is made up of a path from ~O~ to ~A~, then a path from ~A~ to ~B~. From ~O~ to ~A~, there are ~4~ steps D and ~2~ steps H: $\dbinom{6}{2}=15$ paths. From ~A~ to ~B~, there are ~2~ steps D and ~2~ steps H: $\dbinom{4}{2}=6$ paths. By the multiplication principle, **$15\times6=90$ paths go through ~A~**.
   b. The others avoid ~A~: **there are $210-90=120$ of them**.

3.
   a. We choose the places of the ~r~ upward steps among the ~m+n~ steps: **there are $\dbinom{m+n}{r}$ paths**.
   b. We choose ~k~ upward steps among the first ~m~ steps: $\dbinom{m}{k}$ choices. There remain ~r-k~ upward steps to be placed among the last ~n~ steps: $\dbinom{n}{r-k}$ choices. By the multiplication principle, **there are $\dbinom{m}{k}\dbinom{n}{r-k}$ paths**.
   c. The number ~k~ of upward steps among the first ~m~ is an integer from ~0~ to ~r~. The cases ~k=0~, ~k=1~, …, ~k=r~ are disjoint and cover all the paths. By the addition principle, we add up the numbers found in question 3) b), and the total is that of question 3) a):

      $$\begin{align*} \dbinom{m+n}{r} &= \dbinom{m}{0}\dbinom{n}{r}+\dbinom{m}{1}\dbinom{n}{r-1} \\ &+\ldots+\dbinom{m}{r}\dbinom{n}{0} \end{align*}$$

      *Remark.* We get the same identity by choosing a committee of ~r~ people from a group of ~m~ women and ~n~ men, according to the number ~k~ of women on the committee.
   d. For ~m=6~, ~n=4~ and ~r=4~, the five terms of the right-hand side are $1\times1$, $6\times4$, $15\times6$, $20\times4$ and $15\times1$. Their sum is:

      $$1+24+90+80+15=210$$

      **This is indeed $\dbinom{10}{4}=210$.**

      We then apply the identity with ~m=n=r~, which is allowed. Its term number ~k~ is $\dbinom{n}{k}\dbinom{n}{n-k}$. By symmetry, $\dbinom{n}{n-k}=\dbinom{n}{k}$, so this term equals $\dbinom{n}{k}^2$. **We get:**

      $$\dbinom{2n}{n}=\dbinom{n}{0}^2+\dbinom{n}{1}^2+\ldots+\dbinom{n}{n}^2$$

4.
   a. Alice's choice is forced only if she has already taken ~n~ steps to the right, or ~n~ steps upwards. This requires at least ~n~ steps. **So her first ~n~ choices are free**, and so are Bob's, for the same reason.

      Each of Alice's steps increases the sum of her coordinates by ~1~, starting from ~0~. After ~n~ minutes, this sum equals ~n~. For Bob, the sum starts from ~2n~ and decreases by ~1~ at each step: after ~n~ minutes, it equals $2n-n=n$.

      After ~t~ minutes, even if ~t~ is not an integer, the sum equals ~t~ for Alice and ~2n-t~ for Bob. If they are at the same point, then ~t=2n-t~, so ~t=n~. **They can only meet at time ~n~.**
   b. For Alice, there are $2^n$ sequences of ~n~ choices. They are equally likely, because each choice is made by tossing a coin, independently of the others. Alice is at the point $(k\,;n-k)$ if she has taken exactly ~k~ steps to the right: this is the case for $\dbinom{n}{k}$ sequences. **The probability is $\dfrac{1}{2^n}\dbinom{n}{k}$.**

      Bob starts from $(n\,;n)$. He is at the point $(k\,;n-k)$ if he has taken ~n-k~ steps to the left and ~k~ steps downwards: this is again the case for $\dbinom{n}{k}$ sequences, out of $2^n$. **The probability is the same.**
   c. Alice's and Bob's choices are independent. They meet at the point $(k\,;n-k)$ with probability:

      $$\dfrac{1}{2^n}\dbinom{n}{k}\times\dfrac{1}{2^n}\dbinom{n}{k}=\dfrac{1}{4^n}\dbinom{n}{k}^2$$

      These events, for ~k~ from ~0~ to ~n~, are disjoint: we add their probabilities. From question 3) d):

      $$\begin{align*} p(n) &= \dfrac{1}{4^n}\left(\dbinom{n}{0}^2+\ldots+\dbinom{n}{n}^2\right) \\ &= \dfrac{1}{4^n}\dbinom{2n}{n} \end{align*}$$

      **For ~n=4~, $p(4)=\dfrac{70}{256}\approx0.273$.**

5.
   a. We have $\dbinom{2n}{n}=\dfrac{(2n)!}{n!\times n!}$. Going from ~n~ to ~n+1~:

      $$\begin{align*} \dbinom{2n+2}{n+1} &= \dfrac{(2n+2)(2n+1)\times(2n)!}{(n+1)^2\times n!\times n!} \\ &= \dfrac{2(2n+1)}{n+1}\dbinom{2n}{n} \end{align*}$$

      We divide by $4^{n+1}=4\times4^n$:

      $$p(n+1)=\dfrac{2(2n+1)}{4(n+1)}\,p(n)=\dfrac{2n+1}{2n+2}\,p(n)$$

   b. We expand:

      $$\begin{align*} (2n+1)^2(n+2) &= (4n^2+4n+1)(n+2) \\ &= 4n^3+12n^2+9n+2 \end{align*}$$

      $$\begin{align*} 4(n+1)^3 &= 4(n^3+3n^2+3n+1) \\ &= 4n^3+12n^2+12n+4 \end{align*}$$

      The difference $4(n+1)^3-(2n+1)^2(n+2)$ equals ~3n+2~, which is positive. **So $(2n+1)^2(n+2)\leqslant4(n+1)^3$.** We divide by $4(n+1)^3(n+2)$, which is strictly positive:

      $$\dfrac{(2n+1)^2}{(2n+2)^2}\times\dfrac{1}{n+1}\leqslant\dfrac{1}{n+2}$$

      The square root function is increasing, so:

      $$\dfrac{2n+1}{2n+2}\times\dfrac{1}{\sqrt{n+1}}\leqslant\dfrac{1}{\sqrt{n+2}}$$

      **Base case.** We have $p(1)=\dfrac{1}{4}\dbinom{2}{1}=\dfrac{1}{2}$ and $\dfrac{1}{\sqrt{2}}\approx0.707$: the inequality is true for ~n=1~.

      **Inductive step.** Let $n\geqslant1$ be an integer such that $p(n)\leqslant\dfrac{1}{\sqrt{n+1}}$. We multiply by $\dfrac{2n+1}{2n+2}$, which is positive, then we use the previous inequality:

      $$p(n+1)\leqslant\dfrac{2n+1}{2n+2}\times\dfrac{1}{\sqrt{n+1}}\leqslant\dfrac{1}{\sqrt{n+2}}$$

      The inequality is true at rank ~n+1~.

      **Conclusion.** By induction, **$p(n)\leqslant\dfrac{1}{\sqrt{n+1}}$ for every integer $n\geqslant1$**.
   c. We have $0\leqslant p(n)\leqslant\dfrac{1}{\sqrt{n+1}}$ and $\dfrac{1}{\sqrt{n+1}}$ tends to ~0~. By the squeeze theorem, **$p(n)$ tends to ~0~**. The larger the grid, the less likely Alice and Bob are to meet, and this probability becomes as small as we like.
