In 1903, the Russian Konstantin Tsiolkovsky published the formula that gives the speed gained by a rocket. We use it here with simplified data.

A rocket is at rest in space, far from any star or planet. Its mass is $m_0$. It burns a fuel, the **propellant**, and ejects the gases produced at speed ~w~, measured relative to the rocket: this is the **exhaust velocity**. When its mass is only ~m~, it has gained the speed $v=w\ln\left(\dfrac{m_0}{m}\right)$. Masses are in tonnes and speeds in kilometres per second (km/s). Gravity and air resistance are neglected.

Let $m_1$ be the mass of the rocket when the engines stop, once all the propellant has been burnt, and let $R=\dfrac{m_0}{m_1}$. So the final speed is $v=w\ln(R)$.

Unless otherwise stated, we take ~w=3~ km/s.

1. The formula.
   a. Calculate the final speed, to the nearest ~0.01~ km/s, for ~R=2~, ~R=4~ and ~R=8~. What is gained each time ~R~ is doubled?
   b. Can the rocket go faster than the gases it ejects, that is, can we have $v>w$? Under what condition on ~R~?
   c. We take $m_0=100$ tonnes. The speed gained is then a function of the remaining mass: $v(m)=3\ln\left(\dfrac{100}{m}\right)$, for ~m~ in $]0\,;100]$. Calculate $v'(m)$, then $v'(100)$ and $v'(10)$. When is burning one tonne of propellant most effective?
2. Reaching orbit. To place a load in low Earth orbit, we consider that the rocket must provide ~9.4~ km/s. This number takes gravity and air into account, so we can keep the formula.
   a. What ratio ~R~ is needed, to the nearest hundredth?
   b. Show that the proportion of propellant in the mass at launch is $1-\dfrac{1}{R}$. Calculate it as a percentage, to the nearest ~0.1~%.
   c. By how much must ~R~ be multiplied to obtain ~1~ km/s more?
   d. By burning hydrogen, we can reach ~w=4.4~ km/s. What do ~R~ and the proportion of propellant become?
3. Is a single stage enough? Tanks and engines are also needed: they form the **structure**. We assume that ~1~ tonne of structure is needed for ~9~ tonnes of propellant. The rocket carries a **payload**, the object to be put into orbit, of mass ~c>0~. Let ~s>0~ be the mass of the structure.
   a. Express $m_0$ and $m_1$ in terms of ~c~ and ~s~. Deduce that $R(s)=\dfrac{c+10s}{c+s}$, then that $R(s)=10-\dfrac{9c}{c+s}$.
   b. The payload ~c~ is fixed. Study the variations of ~R~ on $]0\,;+\infty[$ and its limit at $+\infty$. Show that $R(s)<10$.
   c. Can we reach ~9.4~ km/s with ~w=3~, by building a very big rocket?
   d. With a single stage, what exhaust velocity ~w~ must be exceeded to reach ~9.4~ km/s?
4. Two stages. We take ~w=3~ again. When the first stage has burnt all its propellant, it is jettisoned; the second stage is then ignited. The speeds gained add up. Let $R_1$ and $R_2$ be the ratios of the two stages: for each one, this is the quotient of the total mass at ignition by the total mass when its engines stop, just before it is jettisoned. Each stage has ~1~ tonne of structure for ~9~ tonnes of propellant.
   a. A stage must push a load ~c~ with a ratio ~R~, where ~1<R<10~. Using question 3) a), show that $s=\dfrac{(R-1)c}{10-R}$, then that the mass at ignition is $\dfrac{9R}{10-R}\times c$.
   b. Show that the final speed is $3\ln(R_1R_2)$. We choose $R_1=R_2$. What value must they have to reach ~9.4~ km/s? The load of the first stage is the second stage with its own load. What is the mass at launch, to the nearest tonne, to put ~10~ tonnes into orbit? What proportion of this mass is the payload?
   c. Calculate the mass at launch again with three stages of equal ratio, then with four. What do we notice?
5. Why share equally? We keep two stages and the target of ~9.4~ km/s. Let $k=\dfrac{9.4}{3}$ and $R_1=\mathrm{e}^x$.
   a. Show that $R_2=\mathrm{e}^{k-x}$. Both ratios must be less than ~10~: show that ~x~ is in the interval $I=\left]k-\ln(10)\,;\ln(10)\right[$.
   b. Let ~g~ be the function defined on $]-\infty\,;\ln(10)[$ by $g(x)=\ln\left(\dfrac{9\mathrm{e}^x}{10-\mathrm{e}^x}\right)$. Show that $g(x)=\ln(9)+x-\ln(10-\mathrm{e}^x)$, then that $g'(x)=\dfrac{10}{10-\mathrm{e}^x}$. Show that ~g'~ is strictly increasing.
   c. For ~x~ in ~I~, let $h(x)=g(x)+g(k-x)$. What does $\mathrm{e}^{h(x)}$ represent for the rocket? Study the variations of ~h~. Conclude.
   d. Check this result by calculating the mass at launch, for ~10~ tonnes in orbit, when $R_1=3$.
