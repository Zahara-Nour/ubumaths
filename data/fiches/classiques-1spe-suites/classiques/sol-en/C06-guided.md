We translate the repayment into a recurrence relation, find an explicit formula thanks to a geometric sequence, then choose the annual payment so that nothing is owed after ~5~ years.

1.
   a. Increasing an amount by $5\%$ means multiplying it by ~1.05~. After one payment, ~u_1=1.05*12000-a=12600-a~.
   b. Each year, the amount owed ~u_n~ increases by $5\%$: it becomes ~1.05u_n~. Then the payment ~a~ is subtracted. So ~u_{n+1}=1.05u_n-a~.

2.
   a. For every natural number ~n~:

      $$\begin{align*} v_{n+1} &= u_{n+1}-20a \\ &= 1.05u_n-a-20a \\ &= 1.05u_n-21a \\ &= 1.05(u_n-20a) \\ &= 1.05v_n \end{align*}$$

      because ~1.05*20a=21a~. The sequence ~(v_n)~ is geometric with common ratio ~1.05~.

   b. ~v_0=u_0-20a=12000-20a~, so ~v_n=1.05^n(12000-20a)~. Since ~u_n=v_n+20a~:

      $$u_n=1.05^n(12000-20a)+20a$$

3.
   a. The loan is paid back after ~5~ payments: ~u_5=0~. So:

      $$1.05^5(12000-20a)+20a=0$$

      We expand and isolate ~a~:

      $$\begin{align*} 12000\times1.05^5 &= 20a\times1.05^5-20a \\ 12000\times1.05^5 &= 20a(1.05^5-1) \\ 600\times1.05^5 &= a(1.05^5-1) \end{align*}$$

      Since ~1.05^5-1~ is not zero, $a=\dfrac{600\times1.05^5}{1.05^5-1}$. With a calculator, **$a\approx2771.70$ euros**.

   b. The total amount paid is about ~5*2771.70=13858.50~ euros. So the loan costs about ~13858.50-12000=1858.50~ euros.

4.
   a. The interest is $5\%$ of the amount still owed, and the amount owed decreases by the part paid back.

      ```python
      a = 600 * 1.05**5 / (1.05**5 - 1)
      C = 12000
      for k in range(1, 6):
          interets = 0.05 * C
          rembourse = a - interets
          C = C - rembourse
          print(k, round(interets, 2),
                round(rembourse, 2), round(C, 2))
      ```

   b. The program gives, in euros:

      | Year | Interest | Paid back | Still owed |
      | ---- | -------- | -------------- | ----------- |
      | $1$ | $600.00$ | $2171.70$ | $9828.30$ |
      | $2$ | $491.42$ | $2280.28$ | $7548.02$ |
      | $3$ | $377.40$ | $2394.30$ | $5153.72$ |
      | $4$ | $257.69$ | $2514.01$ | $2639.71$ |
      | $5$ | $131.99$ | $2639.71$ | $0.00$ |

   c. **The share of interest goes down every year**, from €~600~ to €~131.99~. Indeed, the interest is proportional to the amount still owed, which decreases. The annual payment is constant, so the part that pays back the loan increases.

5. With ~a=2771.70~, the formula gives, for ~u_5~:

   $$1.05^5(12000-20\times2771.70)+20\times2771.70\approx-0.01$$

   The payment has been rounded up: about one cent too much is paid, which is negligible. In practice, the bank also rounds the interest to the nearest cent and adjusts the last payment if necessary.
