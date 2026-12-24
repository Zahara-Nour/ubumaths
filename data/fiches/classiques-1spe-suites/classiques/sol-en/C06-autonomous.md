We find an explicit formula thanks to a geometric sequence, then choose the annual payment so that nothing is owed after ~5~ years.

1. Each year, the amount owed is multiplied by ~1.05~, then ~a~ is subtracted: ~u_{n+1}=1.05u_n-a~, with ~u_0=12000~.

   Let ~v_n=u_n-20a~. Since ~21a=1.05*20a~:

   $$\begin{align*} v_{n+1} &= 1.05u_n-a-20a \\ &= 1.05u_n-21a \\ &= 1.05(u_n-20a) \\ &= 1.05v_n \end{align*}$$

   The sequence ~(v_n)~ is geometric with common ratio ~1.05~ and ~v_0=12000-20a~. So ~v_n=1.05^n(12000-20a)~ and:

   $$u_n=1.05^n(12000-20a)+20a$$

2. The loan is paid back after ~5~ payments: ~u_5=0~.

   $$1.05^5(12000-20a)+20a=0$$

   We expand and isolate ~a~:

   $$\begin{align*} 20a(1.05^5-1) &= 12000\times1.05^5 \\ a &= \dfrac{600\times1.05^5}{1.05^5-1} \end{align*}$$

   So **$a\approx2771.70$ euros**. The total paid is about ~5*2771.70=13858.50~ euros: the loan costs about **€~1858.50~**.

3. The interest is $5\%$ of the amount still owed; the rest of the payment pays back the loan.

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

   We obtain, in euros:

   | Year | Interest | Paid back | Still owed |
   | ---- | -------- | -------------- | ----------- |
   | $1$ | $600.00$ | $2171.70$ | $9828.30$ |
   | $2$ | $491.42$ | $2280.28$ | $7548.02$ |
   | $3$ | $377.40$ | $2394.30$ | $5153.72$ |
   | $4$ | $257.69$ | $2514.01$ | $2639.71$ |
   | $5$ | $131.99$ | $2639.71$ | $0.00$ |

   **The share of interest goes down every year**, because the amount still owed decreases.
