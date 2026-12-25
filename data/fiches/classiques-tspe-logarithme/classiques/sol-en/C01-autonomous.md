We first prove that the common logarithm turns products into sums. Then, each time, we go back to the measured quantity (intensity, energy, concentration), the only one that can be added.

1. We use $\ln(ab)=\ln(a)+\ln(b)$:

   $$\log(ab)=\dfrac{\ln(a)+\ln(b)}{\ln(10)}=\log(a)+\log(b)$$

   Since $\ln(\mathrm{e}^X)=X$ for every real number ~X~:

   $$\log(10^y)=\dfrac{y\ln(10)}{\ln(10)}=y$$

   In particular, $\log(10)=1$, so $\log(10x)=1+\log(x)$. **Multiplying ~x~ by ~10~ adds ~1~ to its common logarithm.**

2. Suppose ~n~ identical machines are running. The intensity ~I~ of one machine is multiplied by ~n~:

   $$\begin{align*} 10\log\left(\dfrac{nI}{I_0}\right) &= 10\log(n)+10\log\left(\dfrac{I}{I_0}\right) \\ &= 10\log(n)+80 \end{align*}$$

   For ~n=2~, the level is $80+10\log(2)\approx83$. **Two machines produce about ~83~ dB, not ~160~ dB.**

   The level reaches ~90~ dB if and only if $\log(n)=1$. Then $\ln(n)=\ln(10)$, so ~n=10~. **We need ~10~ machines.**

3. Let $E_1$ and $M_1$ be the energy and magnitude of the first earthquake, $E_2$ and $M_2$ those of the second. We subtract the two relations: $\log(E_1)-\log(E_2)=1.5(M_1-M_2)$.

   If $E_1=1\,000E_2$, then $\log(E_1)=\log(10^3)+\log(E_2)$, so $\log(E_1)-\log(E_2)=3$. Thus $1.5(M_1-M_2)=3$. **The difference between the magnitudes is ~2~.**

   If $M_1=9$ and $M_2=6$, then $\log(E_1)-\log(E_2)=4.5$. So $\ln(E_1)=\ln(E_2)+4.5\ln(10)$. We take the exponential: $E_1=10^{4.5}\times E_2$. Now $10^{4.5}\approx31\,623$. **The earthquake of magnitude ~9~ radiates about $31\,600$ times more energy.**

4. If $-\log(c)=3$, then $\ln(c)=-3\ln(10)$, so $c=10^{-3}$. Similarly, a pH of ~5~ corresponds to $c=10^{-5}$. The two litres of mixture contain $10^{-3}+10^{-5}$ moles of oxonium ions, so:

   $$c=\dfrac{10^{-3}+10^{-5}}{2}=5.05\times10^{-4}$$

   Then $-\log(c)\approx3.30$. **The student is wrong: the pH of the mixture is about ~3.3~.** The student took the mean of the pH values, whereas it is the concentrations that must be averaged. The solution of pH ~3~, ~100~ times more concentrated than the other, decides almost alone.
