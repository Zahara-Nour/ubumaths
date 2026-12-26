In 1903, the Russian Konstantin Tsiolkovsky published the formula that gives the speed gained by a rocket. We use it here with simplified data.

A rocket is at rest in space, far from any star or planet. Its mass is $m_0$. It burns a fuel, the **propellant**, and ejects the gases produced at speed ~w~, measured relative to the rocket: this is the **exhaust velocity**. When its mass is only ~m~, it has gained the speed $v=w\ln\left(\dfrac{m_0}{m}\right)$. Masses are in tonnes and speeds in kilometres per second (km/s). Gravity and air resistance are neglected.

Let $m_1$ be the mass of the rocket when the engines stop, once all the propellant has been burnt, and let $R=\dfrac{m_0}{m_1}$. So the final speed is $v=w\ln(R)$. We take ~w=3~ km/s.

The rocket also includes tanks and engines: they form the **structure**. We assume that ~1~ tonne of structure is needed for ~9~ tonnes of propellant. Finally, it carries a **payload**, the object to be put into orbit.

For a low Earth orbit, we consider that the rocket must provide ~9.4~ km/s. This number takes gravity and air into account, so we can keep the formula.

1. Calculate the final speed, to the nearest ~0.01~ km/s, for ~R=2~, ~R=4~ and ~R=8~. What is gained each time ~R~ is doubled? For which values of ~R~ does the rocket go faster than the gases it ejects? We take $m_0=100$ tonnes: by studying the speed gained as a function of the remaining mass ~m~, say whether burning one tonne of propellant is more effective at the beginning or at the end.
2. A single stage. What ratio ~R~ is needed to reach low Earth orbit? What is then the proportion of propellant in the mass at launch? Let ~c>0~ be the mass of the payload and ~s>0~ that of the structure. Express ~R~ in terms of ~c~ and ~s~, and show that ~R<10~. Can we reach orbit with a single stage, by building a very big rocket?
3. Two stages. When the first stage has burnt all its propellant, it is jettisoned; the second stage is then ignited. The speeds gained add up. Let $R_1$ and $R_2$ be the ratios of the two stages: for each one, this is the quotient of the total mass at ignition by the total mass when its engines stop, just before it is jettisoned. Each stage has ~1~ tonne of structure for ~9~ tonnes of propellant. The load of the first stage is the second stage with its own load.
   a. Show that a stage pushing a load ~c~ with a ratio ~R~, where ~1<R<10~, has a mass at ignition of $\dfrac{9R}{10-R}\times c$.
   b. We choose $R_1=R_2$. What is the mass at launch, to the nearest tonne, to put ~10~ tonnes into orbit? What proportion of this mass is the payload?
4. The best split. We keep two stages and the target of ~9.4~ km/s, but $R_1$ and $R_2$ may be different. Let $k=\dfrac{9.4}{3}$ and $R_1=\mathrm{e}^x$. Let ~g~ be the function defined on $]-\infty\,;\ln(10)[$ by $g(x)=\ln\left(\dfrac{9\mathrm{e}^x}{10-\mathrm{e}^x}\right)$. Show that $g'(x)=\dfrac{10}{10-\mathrm{e}^x}$. Express in terms of ~g~, ~k~ and ~x~ the natural logarithm of the number by which the payload must be multiplied to obtain the mass at launch. Deduce that the equal split is the best one, then compare it with the case $R_1=3$.
