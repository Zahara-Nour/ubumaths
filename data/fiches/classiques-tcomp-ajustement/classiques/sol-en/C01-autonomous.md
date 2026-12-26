From year to year, the number of transistors is multiplied, rather than increased by a fixed amount. The logarithm turns these multiplications into additions: it straightens the scatter plot.

1. The calculator gives **$y=881.4x-7\,587.8$** and **$r\approx0.652$**. Two reasons to reject this model:
   - for 1971 (~x=1~), it gives $881.4-7\,587.8=-6\,706.4$, a negative number of transistors;
   - the scatter plot does not have the shape of a line: it stays almost flat, then rises suddenly.

2. We obtain:

   | $x$ | $y$ | $z$ |
   | --- | --- | --- |
   | $1$ | $2.25$ | $0.81$ |
   | $4$ | $6$ | $1.79$ |
   | $8$ | $29$ | $3.37$ |
   | $12$ | $134$ | $4.90$ |
   | $15$ | $275$ | $5.62$ |
   | $19$ | $1\,180$ | $7.07$ |
   | $23$ | $3\,100$ | $8.04$ |
   | $27$ | $7\,500$ | $8.92$ |
   | $30$ | $42\,000$ | $10.65$ |

   The calculator gives **$z=0.325x+0.664$** and **$r\approx0.997$**.

   ```nuage
   titre: Scatter plot of (x, z) and its line
   nom x: x
   nom y: z
   x: 1 ; 4 ; 8 ; 12 ; 15 ; 19 ; 23 ; 27 ; 30
   y: 2.25 ; 6 ; 29 ; 134 ; 275 ; 1180 ; 3100 ; 7500 ; 42000
   ajustement: z = ln(y)
   nuage: z
   indicateurs: r
   description: The nine points lie almost on the increasing line.
   ```

   **The points $(x\,;z)$ are almost aligned: this model is better.** Moreover, $y=e^z$ is always positive. The value of ~r~, close to ~1~, does not prove that the model will remain valid later.

3. We have $\ln(y)=0.325x+0.664$, so:

   $$\begin{align*} y &= e^{0.664}\times e^{0.325x} \\ &\approx 1.94\,e^{0.325x} \end{align*}$$

   Every year, ~y~ is multiplied by $e^{0.325}\approx1.384$: **an increase of about ~38~% per year**. The doubling time ~T~ satisfies $e^{0.325T}=2$:

   $$T=\dfrac{\ln(2)}{0.325}\approx2.13$$

   **The number of transistors doubles about every ~2.13~ years.** This is close to the two years stated in 1975, and far from the yearly doubling of 1965.

4. In 2010, ~x=40~ and $z=13.664$:

   $$y=e^{13.664}\approx859\,000$$

   **The model predicts about ~0.86~ billion transistors.** The real processor has ~1.17~ billion: the order of magnitude is right.

   In 2024, ~x=54~ and $z=18.214$:

   $$y=e^{18.214}\approx81\,300\,000$$

   **The model predicts about ~81~ billion transistors**, almost three times as many as the M4 chip. It reached ~28~ billion, that is, $28\,000\,000$ thousand, for:

   $$x=\dfrac{\ln(28\,000\,000)-0.664}{0.325}\approx50.7$$

   Now $54-50.7=3.3$. **The 2024 chip is about ~3.3~ years behind the model.** Both predictions are extrapolations, and we are comparing chips with different sizes and uses: we must remain cautious.

5. The chip holds at most $10^{14}$ transistors, that is, $10^{11}$ thousand. We solve $0.325x+0.664=\ln(10^{11})$:

   $$x=\dfrac{\ln(10^{11})-0.664}{0.325}\approx75.9$$

   **The model reaches the limit around 2046.** So the doubling cannot last for ever. **Moore's "law" is an observed regularity, not a law of nature.**
