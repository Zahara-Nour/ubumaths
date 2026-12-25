A computer costs €~1200~. The seller offers to let you pay for it in ~12~ **monthly instalments** of €~110~: you pay €~110~ each month, for the first time in one month. “You pay €~1320~ instead of €~1200~,” he says, “so this is a ~10~% loan.” Is he right?

On the day of the purchase, you owe €~1200~. Each month, the debt increases by ~t~ times itself: this is the interest. It then decreases by €~110~. The **monthly rate** of the loan is the number ~t>0~ for which the debt is zero just after the last instalment. For example, ~t=0.02~ corresponds to ~2~% per month.

Let $D_n$ be the debt, in euros, just after instalment number ~n~, with $D_0=1200$. Let ~q=1+t~.

1. Follow the debt.
   a. Explain why $D_{n+1}=qD_n-110$ for every integer ~n~ from ~0~ to ~11~.
   b. Express $D_1$, $D_2$ and $D_3$ in terms of ~q~, in expanded form.
   c. We accept that the calculations go on in the same way until:

      $$D_{12}=1200q^{12}-110(q^{11}+q^{10}+\ldots+q+1)$$

      Let $v=\dfrac{1}{q}$ and $S(v)=v+v^2+\ldots+v^{12}$. Show that $D_{12}=0$ is equivalent to $S(v)=\dfrac{120}{11}$.
   d. A sum of $v^n$ euros is invested, and it increases each month by ~t~ times itself. How much is it worth after ~n~ months?
2. Only one rate. We study the function ~S~ on $[0\,;1]$.
   a. Show that ~S~ is strictly increasing on $[0\,;1]$.
   b. Prove that the equation $S(v)=\dfrac{120}{11}$ has a unique solution $\alpha$ in $]0\,;1[$.
   c. Express ~t~ in terms of ~v~. When ~v~ decreases, does the rate ~t~ increase or decrease?
3. Calculate the monthly rate. Here is a bisection program to complete:

   ```python
   def S(v):
       somme = 0
       for k in range(1, 13):
           somme = somme + v**k
       return somme

   a = 0.9
   b = 1
   i = 0
   while b - a > 10**(-6):
       c = (a + b) / 2
       if S(c) < 120/11:
           ...
       else:
           ...
       i = i + 1
   print(i, a, b)
   ```

   a. Calculate ~S(0.9)~ with a calculator. Deduce that $0.9<\alpha<1$.
   b. Complete the two dotted lines.
   c. Without running the program, find the value of `i` that it displays.
   d. Run the program. Deduce the monthly rate, as a percentage, rounded to two decimal places.
4. The annual rate. The **annual rate** ~T~ is the rate of increase, over ~12~ months, of a debt on which nothing is paid. This is how the rate shown in a loan agreement, the APR (annual percentage rate), is calculated.
   a. Show that $T=q^{12}-1$.
   b. Calculate ~T~, as a percentage, rounded to one decimal place. Compare it with the rate given by the seller.
   c. The interest on the whole loan amounts to €~120~. Show that $D_0+D_1+\ldots+D_{11}=\dfrac{120}{t}$.
   d. Deduce the average debt over the ~12~ months. Where is the seller's mistake?
5. Pay in four parts. A shop offers to let you pay for a €~400~ purchase in four parts: €~108~ on the day of the purchase (€~100~ and an ~8~-euro fee), then €~100~ in one month, in two months and in three months. “A fee of only ~2~%!” We keep the notations ~t~, ~q~, ~v~ and ~T~ for this loan.
   a. Explain why the debt is €~292~ just after the first payment. Deduce that ~v+v^2+v^3=2.92~.
   b. Show that this equation has a unique solution in $]0\,;1[$.
   c. Find two decimals ~0.0001~ apart between which this solution lies.
   d. Deduce an interval for the monthly rate ~t~, then for the annual rate ~T~. What do you think of the shop's argument?
