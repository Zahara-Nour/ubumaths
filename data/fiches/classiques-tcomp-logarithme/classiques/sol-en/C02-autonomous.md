The speed depends on the logarithm of the mass ratio: to gain the same speed again and again, this ratio must be multiplied each time. This is what makes rockets so heavy, and stages so useful.

1. We calculate:

   | $R$ | $3\ln(R)$ |
   | --- | --- |
   | $2$ | $2.08$ |
   | $4$ | $4.16$ |
   | $8$ | $6.24$ |

   We have $3\ln(2R)=3\ln(2)+3\ln(R)$. **Doubling ~R~ always adds the same speed, $3\ln(2)\approx2.08$ km/s.**

   The rocket goes faster than its gases if $3\ln(R)>3$, that is $\ln(R)>1$. The function $\ln$ is strictly increasing and $\ln(\mathrm{e})=1$. **So the condition is $R>\mathrm{e}\approx2.72$.**

   With $m_0=100$, the speed gained is $v(m)=3\ln\left(\dfrac{100}{m}\right)=3\ln(100)-3\ln(m)$, for ~m~ in $]0\,;100]$. So $v'(m)=-\dfrac{3}{m}$. The derivative is negative: the speed increases as the mass decreases.

   Burning one tonne gains about $\dfrac{3}{m}$ km/s. This is ~0.03~ km/s when the rocket has a mass of ~100~ tonnes, but ~0.3~ km/s when its mass is only ~10~ tonnes. **The propellant is more effective at the end, when the rocket is light.**

2. We solve $3\ln(R)=9.4$. We obtain $R=\mathrm{e}^{\frac{9.4}{3}}$, so **$R\approx22.95$**. The mass of propellant is $m_0-m_1$. Its proportion in the mass at launch is:

   $$\dfrac{m_0-m_1}{m_0}=1-\dfrac{1}{R}\approx0.956$$

   **The propellant makes up about ~95.6~% of the mass at launch.**

   For ~s~ tonnes of structure, there are ~9s~ tonnes of propellant. So $m_0=c+s+9s=c+10s$. When the engines stop, there is no propellant left: $m_1=c+s$. Thus:

   $$R=\dfrac{c+10s}{c+s}=\dfrac{10(c+s)-9c}{c+s}$$

   So **$R=10-\dfrac{9c}{c+s}$**. Since $\dfrac{9c}{c+s}>0$, we have **~R<10~**.

   The function $\ln$ is strictly increasing, so the final speed is less than $3\ln(10)\approx6.91$ km/s. Now ~6.91<9.4~. **We cannot reach orbit with a single stage, however big the rocket.** Adding propellant means adding structure.

   The figure shows the final speed for a payload of ~1~ tonne. The blue curve approaches the dashed line, with equation $y=3\ln(10)$, without reaching it. The orange line, with equation ~y=9.4~, is the speed needed.

   ```courbe
   x: 0 ; 40
   y: 0 ; 10
   grille: 5 ; 1
   axes: x = Structure (tonnes) ; y = Final speed (km/s)
   v(x) = 3*ln((1+10*x)/(1+x)) sur [0 ; 40]   bleu
   f(x) = 9.4   orange
   asymptotes: y=6.9078
   taille: grande
   description: The blue curve gives the final speed against the mass of the structure, for a payload of 1 tonne. It rises quickly, then approaches the dashed horizontal line at a height of about 6.91. The orange horizontal line, at height 9.4, is clearly above.
   ```

3.
   a. As in question 2), $R=\dfrac{c+10s}{c+s}$, where ~s~ is the mass of the structure of the stage. We look for ~s~:

      $$\begin{align*} (c+s)R=c+10s &\iff cR-c=10s-sR \\ &\iff (R-1)c=(10-R)s \end{align*}$$

      Since ~R<10~, we can divide by ~10-R~: $s=\dfrac{(R-1)c}{10-R}$. The mass at ignition is $c+10s$:

      $$\begin{align*} c+10s &= \dfrac{(10-R)c+10(R-1)c}{10-R} \\ &= \dfrac{10-R+10R-10}{10-R}\times c \end{align*}$$

      **So the mass at ignition is $\dfrac{9R}{10-R}\times c$.**

   b. The speeds add up. With $R_1=R_2$, we want $3\ln(R_1)+3\ln(R_1)=9.4$, that is $6\ln(R_1)=9.4$. So:

      $$R_1=R_2=\mathrm{e}^{\frac{9.4}{6}}\approx4.79$$

      This ratio is less than ~10~: it is possible. Each stage multiplies the mass of its load by $\dfrac{9R_1}{10-R_1}\approx8.28$. The load of the first stage is the loaded second stage: we multiply twice. So the payload is multiplied by:

      $$\left(\dfrac{9R_1}{10-R_1}\right)^2\approx68.5$$

      **For ~10~ tonnes in orbit, about ~685~ tonnes are needed at launch.** The payload makes up $\dfrac{10}{685}\approx0.015$ of it, that is **about ~1.5~%**. What was impossible with one stage becomes possible with two, because the empty structure of the first one is no longer carried.

4. For $x<\ln(10)$, we have $10-\mathrm{e}^x>0$, so $g(x)=\ln(9)+x-\ln(10-\mathrm{e}^x)$. The derivative of $\ln(u)$ is $\dfrac{u'}{u}$, here with $u(x)=10-\mathrm{e}^x$ and $u'(x)=-\mathrm{e}^x$. So:

   $$\begin{align*} g'(x) &= 1+\dfrac{\mathrm{e}^x}{10-\mathrm{e}^x} \\ &= \dfrac{10-\mathrm{e}^x+\mathrm{e}^x}{10-\mathrm{e}^x} \end{align*}$$

   **We obtain $g'(x)=\dfrac{10}{10-\mathrm{e}^x}$.** As ~x~ increases, $10-\mathrm{e}^x$ decreases while remaining strictly positive, so its reciprocal increases: ~g'~ is strictly increasing.

   The target is $3\ln(R_1)+3\ln(R_2)=9.4$, so $\ln(R_1)+\ln(R_2)=k$. Now $\ln(R_1)=x$, so $R_2=\mathrm{e}^{k-x}$. Both ratios must be less than ~10~: we need $x<\ln(10)$ and $k-x<\ln(10)$. So ~x~ is in the interval $I=\left]k-\ln(10)\,;\ln(10)\right[$, approximately $]0.83\,;2.30[$.

   By question 3) a), the first stage multiplies the mass of its load by $\mathrm{e}^{g(x)}$ and the second by $\mathrm{e}^{g(k-x)}$. The payload is multiplied by the product of these two numbers. **The natural logarithm of this product is $h(x)=g(x)+g(k-x)$.**

   The derivative of $x\mapsto g(k-x)$ is $x\mapsto-g'(k-x)$. So $h'(x)=g'(x)-g'(k-x)$ on ~I~. Since ~g'~ is strictly increasing:

   $$h'(x)>0\iff x>k-x\iff x>\dfrac{k}{2}$$

   Similarly, $h'(x)<0$ is equivalent to $x<\dfrac{k}{2}$. The function ~h~ is decreasing on $\left]k-\ln(10)\,;\dfrac{k}{2}\right]$, then increasing on $\left[\dfrac{k}{2}\,;\ln(10)\right[$. Its minimum is reached at $\dfrac{k}{2}$.

   The exponential function is increasing: the mass at launch is smallest when $h(x)$ is. For $x=\dfrac{k}{2}$, we have $R_1=\mathrm{e}^{\frac{k}{2}}=R_2$. **The rocket is lightest when both stages have the same ratio.**

   With $R_1=3$, we need $R_2=\dfrac{\mathrm{e}^k}{3}\approx7.65$. The payload is multiplied by:

   $$\dfrac{9R_1}{10-R_1}\times\dfrac{9R_2}{10-R_2}\approx113$$

   **Instead of ~68.5~, this is clearly worse**: for ~10~ tonnes in orbit, about $1\,130$ tonnes would be needed at launch instead of ~685~.
