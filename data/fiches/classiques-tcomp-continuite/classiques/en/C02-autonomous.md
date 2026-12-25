“Pay in instalments, only ~10~% extra!” What is the true rate of such a loan?

A sum of ~M~ euros is borrowed. It is paid back in ~n~ **monthly instalments** of ~m~ euros: ~m~ euros are paid each month, for the first time in one month. Here $n\geqslant1$, ~M>0~ and ~m>0~. Each month, the debt increases by ~t~ times itself: this is the interest. It then decreases by ~m~ euros. The **monthly rate** of the loan is the number ~t>0~ for which the debt is zero just after the last instalment. The **annual rate** ~T~ is the rate of increase, over ~12~ months, of a debt on which nothing is paid: this is how the rate shown in a loan agreement is calculated.

Let $D_k$ be the debt, in euros, just after instalment number ~k~, with $D_0=M$. Let ~q=1+t~ and $v=\dfrac{1}{q}$.

1. Express $D_1$, $D_2$ and $D_3$ in terms of ~q~, ~M~ and ~m~. We accept that the calculations go on in the same way until $D_n$. Show that ~t~ is the monthly rate of the loan if and only if:

   $$v+v^2+\ldots+v^n=\dfrac{M}{m}$$

2. Prove that this equation, with unknown ~v~, has a solution in $]0\,;1[$ if and only if ~nm>M~, and that this solution is then unique. Interpret the condition ~nm>M~.
3. Write a Python function `taux(M, n, m)` which returns the monthly rate and the annual rate of the loan. Use it for a €~1200~ purchase paid with “~10~% extra”, in ~6~ instalments of €~220~, in ~12~ instalments of €~110~, then in ~24~ instalments of €~55~.
4. A shop offers to let you pay for a €~400~ purchase in four parts: €~108~ on the day of the purchase (€~100~ and an ~8~-euro fee), then €~100~ in one month, in two months and in three months. “A fee of only ~2~%!” Calculate the annual rate of this loan. Does the percentage of the fee allow us to compare two loans?
