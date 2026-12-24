Someone borrows €~12000~ at an annual interest rate of $5\%$. The loan is paid back over ~5~ years, by paying the same amount ~a~, in euros, at the end of each year; this amount is called the **annual payment**. Each year, the bank first adds the interest ($5\%$ of the amount still owed), then subtracts the annual payment.

For every natural number ~n~, let ~u_n~ be the amount still owed after ~n~ payments, using the same calculation rule even beyond ~5~ years. So ~u_0=12000~.

1. The amount still owed.
   a. Express ~u_1~ in terms of ~a~.
   b. Justify that, for every natural number ~n~, ~u_{n+1}=1.05u_n-a~.
2. For every natural number ~n~, let ~v_n=u_n-20a~.
   a. Show that the sequence ~(v_n)~ is geometric with common ratio ~1.05~.
   b. Express ~v_n~, then ~u_n~, in terms of ~n~ and ~a~.
3. The annual payment.
   a. What must ~u_5~ be equal to? Deduce that $a=\dfrac{600\times1.05^5}{1.05^5-1}$, then give ~a~ to the nearest cent.
   b. Work out the total amount paid, then the cost of the loan.
4. The following program displays, for each year, the interest, the part of the payment that pays back the loan and the amount still owed.

   ```python
   a = 600 * 1.05**5 / (1.05**5 - 1)
   C = 12000
   for k in range(1, 6):
       interets = .........
       rembourse = a - interets
       C = .........
       print(k, round(interets, 2),
             round(rembourse, 2), round(C, 2))
   ```

   a. Fill in the dotted gaps.
   b. Run the program and copy the values into a table.
   c. How does the share of interest in the annual payment change? Why?
5. The bank rounds the annual payment to the nearest cent. What does the formula of question 2) b) then give for ~u_5~? Interpret.
