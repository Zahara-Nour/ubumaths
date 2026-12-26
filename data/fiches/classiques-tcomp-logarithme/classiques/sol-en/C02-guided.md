The speed depends on the logarithm of the mass ratio: to gain the same speed again and again, this ratio must be multiplied each time. This is what makes rockets so heavy, and stages so useful.

1.
   a. We calculate:

      | $R$ | $3\ln(R)$ |
      | --- | --- |
      | $2$ | $2.08$ |
      | $4$ | $4.16$ |
      | $8$ | $6.24$ |

      We have $3\ln(2R)=3\ln(2)+3\ln(R)$. **Doubling ~R~ always adds the same speed, $3\ln(2)\approx2.08$ km/s.**

   b. Since ~w>0~, $w\ln(R)>w$ is equivalent to $\ln(R)>1$. The function $\ln$ is strictly increasing and $\ln(\mathrm{e})=1$, so this is equivalent to $R>\mathrm{e}$. **Yes: the rocket goes faster than its gases as soon as $R>\mathrm{e}\approx2.72$.**
   c. We write $v(m)=3\ln(100)-3\ln(m)$. So **$v'(m)=-\dfrac{3}{m}$**. Thus:

      $$v'(100)=-0.03\text{ and }v'(10)=-0.3$$

      The derivative is negative: the speed increases as the mass decreases. When the rocket has a mass of ~100~ tonnes, burning one tonne gains about ~0.03~ km/s. When its mass is only ~10~ tonnes, it gains about ~0.3~ km/s, ten times more. **The propellant is most effective at the end, when the rocket is light.**

2.
   a. We solve $3\ln(R)=9.4$:

      $$\ln(R)=\dfrac{9.4}{3}\iff R=\mathrm{e}^{\frac{9.4}{3}}$$

      **We need $R\approx22.95$**: the rocket must be about ~23~ times heavier at launch than when the engines stop.

   b. The mass of propellant is $m_0-m_1$. Its proportion in the mass at launch is:

      $$\dfrac{m_0-m_1}{m_0}=1-\dfrac{m_1}{m_0}=1-\dfrac{1}{R}$$

      With $R=\mathrm{e}^{\frac{9.4}{3}}$, we find about ~0.956~. **The propellant makes up about ~95.6~% of the mass at launch.** Less than ~5~% is left for everything else.

   c. For a final speed ~v~, the ratio is $\mathrm{e}^{\frac{v}{3}}$. For ~1~ km/s more, it becomes:

      $$\mathrm{e}^{\frac{v+1}{3}}=\mathrm{e}^{\frac{v}{3}}\times\mathrm{e}^{\frac{1}{3}}$$

      **We must multiply ~R~ by $\mathrm{e}^{\frac{1}{3}}\approx1.40$**, whatever the speed already reached.

   d. We now have $R=\mathrm{e}^{\frac{9.4}{4.4}}$, so **$R\approx8.47$**. The proportion of propellant is $1-\dfrac{1}{R}\approx0.882$, that is **about ~88.2~%**. Faster gases greatly reduce the ratio needed.

3.
   a. For ~s~ tonnes of structure, there are ~9s~ tonnes of propellant. So **$m_0=c+s+9s=c+10s$**. When the engines stop, there is no propellant left: **$m_1=c+s$**. Thus:

      $$R(s)=\dfrac{m_0}{m_1}=\dfrac{c+10s}{c+s}$$

      Now $c+10s=10(c+s)-9c$. We divide by ~c+s~: **$R(s)=10-\dfrac{9c}{c+s}$**.

   b. We differentiate, with ~c~ constant:

      $$R'(s)=\dfrac{9c}{(c+s)^2}$$

      This number is strictly positive: **~R~ is strictly increasing on $]0\,;+\infty[$**. As ~s~ tends to $+\infty$, $\dfrac{9c}{c+s}$ tends to ~0~: **$R(s)$ tends to ~10~**. Finally, $\dfrac{9c}{c+s}>0$, so **$R(s)<10$**.

   c. The function $\ln$ is strictly increasing, so $3\ln(R(s))<3\ln(10)$. Now $3\ln(10)\approx6.91$, and ~6.91<9.4~. **It is impossible, however big the rocket.** Adding propellant means adding structure.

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

   d. With a single stage, the final speed is $w\ln(R)$, with ~R<10~ as close to ~10~ as we like. So we need $w\ln(10)>9.4$. Since $\ln(10)>0$:

      $$w>\dfrac{9.4}{\ln(10)}\approx4.08$$

      **The gases must be ejected at more than about ~4.08~ km/s.** With ~w=3~, a single stage is not enough. With hydrogen, at ~4.4~ km/s, it would be enough in theory; but hydrogen takes up a lot of room: larger tanks are needed, and the structure weighs more than our assumption says.

4.
   a. We start from $R=\dfrac{c+10s}{c+s}$ and look for ~s~:

      $$\begin{align*} (c+s)R=c+10s &\iff cR-c=10s-sR \\ &\iff (R-1)c=(10-R)s \end{align*}$$

      Since ~R<10~, we can divide by ~10-R~: **$s=\dfrac{(R-1)c}{10-R}$**. The mass at ignition is $c+10s$:

      $$\begin{align*} c+10s &= \dfrac{(10-R)c+10(R-1)c}{10-R} \\ &= \dfrac{10-R+10R-10}{10-R}\times c \end{align*}$$

      **So the mass at ignition is $\dfrac{9R}{10-R}\times c$.**

   b. The speeds add up:

      $$3\ln(R_1)+3\ln(R_2)=3\ln(R_1R_2)$$

      With $R_1=R_2$, we want $3\ln(R_1^2)=9.4$, that is $6\ln(R_1)=9.4$. So:

      $$R_1=R_2=\mathrm{e}^{\frac{9.4}{6}}\approx4.79$$

      This ratio is less than ~10~: it is possible. Each stage multiplies the mass of its load by $\dfrac{9R_1}{10-R_1}\approx8.28$. The load of the first stage is the loaded second stage: we multiply twice. So the payload is multiplied by:

      $$\left(\dfrac{9R_1}{10-R_1}\right)^2\approx68.5$$

      **For ~10~ tonnes in orbit, about ~685~ tonnes are needed at launch.** The payload makes up $\dfrac{10}{685}\approx0.015$ of it, that is **about ~1.5~%**. What was impossible with one stage becomes possible with two, because the empty structure of the first one is no longer carried.

   c. With three stages of ratio ~R~, we want $9\ln(R)=9.4$. With four, we want $12\ln(R)=9.4$. We calculate, for ~10~ tonnes in orbit:

      | Stages | $R$ | Total factor | Mass (t) |
      | --- | --- | --- | --- |
      | $2$ | $4.79$ | $68.5$ | $685$ |
      | $3$ | $2.84$ | $45.6$ | $456$ |
      | $4$ | $2.19$ | $40.4$ | $404$ |

      The total factor is $\left(\dfrac{9R}{10-R}\right)^3$ for three stages and $\left(\dfrac{9R}{10-R}\right)^4$ for four. The third stage saves about ~229~ tonnes, the fourth only about ~52~. **Each extra stage makes the rocket lighter, but the gain becomes small.**

5.
   a. The target is $3\ln(R_1R_2)=9.4$, so $\ln(R_1)+\ln(R_2)=k$. Now $\ln(R_1)=x$, so $\ln(R_2)=k-x$ and **$R_2=\mathrm{e}^{k-x}$**.

      The condition $\mathrm{e}^x<10$ is equivalent to $x<\ln(10)$. The condition $\mathrm{e}^{k-x}<10$ is equivalent to $k-x<\ln(10)$, that is $x>k-\ln(10)$. **So ~x~ is in $I=\left]k-\ln(10)\,;\ln(10)\right[$**, approximately $]0.83\,;2.30[$.

   b. For $x<\ln(10)$, we have $10-\mathrm{e}^x>0$. So:

      $$\begin{align*} g(x) &= \ln(9)+\ln(\mathrm{e}^x)-\ln(10-\mathrm{e}^x) \\ &= \ln(9)+x-\ln(10-\mathrm{e}^x) \end{align*}$$

      The derivative of $\ln(u)$ is $\dfrac{u'}{u}$. Here, $u(x)=10-\mathrm{e}^x$ and $u'(x)=-\mathrm{e}^x$. So:

      $$\begin{align*} g'(x) &= 1+\dfrac{\mathrm{e}^x}{10-\mathrm{e}^x} \\ &= \dfrac{10-\mathrm{e}^x+\mathrm{e}^x}{10-\mathrm{e}^x} \end{align*}$$

      **We obtain $g'(x)=\dfrac{10}{10-\mathrm{e}^x}$.** As ~x~ increases, $10-\mathrm{e}^x$ decreases while remaining strictly positive, so its reciprocal increases: **~g'~ is strictly increasing**.

   c. A stage of ratio $\mathrm{e}^x$ multiplies the mass of its load by $\dfrac{9\mathrm{e}^x}{10-\mathrm{e}^x}=\mathrm{e}^{g(x)}$. The other stage multiplies it by $\mathrm{e}^{g(k-x)}$. The product of these two numbers is $\mathrm{e}^{h(x)}$. **So it is the number by which the payload must be multiplied to obtain the mass at launch.**

      The derivative of $x\mapsto g(k-x)$ is $x\mapsto-g'(k-x)$. So $h'(x)=g'(x)-g'(k-x)$. Since ~g'~ is strictly increasing:

      $$h'(x)>0\iff x>k-x\iff x>\dfrac{k}{2}$$

      Similarly, $h'(x)<0$ is equivalent to $x<\dfrac{k}{2}$. **The function ~h~ is decreasing on $\left]k-\ln(10)\,;\dfrac{k}{2}\right]$, then increasing on $\left[\dfrac{k}{2}\,;\ln(10)\right[$.** Its minimum is reached at $\dfrac{k}{2}$.

      The exponential function is increasing: $\mathrm{e}^{h(x)}$ is smallest when $h(x)$ is. For $x=\dfrac{k}{2}$, we have $R_1=\mathrm{e}^{\frac{k}{2}}=R_2$. **The rocket is lightest when both stages have the same ratio.**

   d. With $R_1=3$, we need $R_2=\dfrac{\mathrm{e}^k}{3}\approx7.65$. The payload is multiplied by:

      $$\dfrac{9R_1}{10-R_1}\times\dfrac{9R_2}{10-R_2}\approx113$$

      **About $1\,130$ tonnes would be needed at launch, instead of ~685~**: this unequal split is much worse.
