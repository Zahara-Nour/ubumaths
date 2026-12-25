On démontre d'abord que le logarithme décimal change les produits en sommes. Ensuite, on revient chaque fois à la grandeur mesurée (intensité, énergie, concentration), la seule que l'on puisse additionner.

1. On utilise $\ln(ab)=\ln(a)+\ln(b)$ :

   $$\log(ab)=\dfrac{\ln(a)+\ln(b)}{\ln(10)}=\log(a)+\log(b)$$

   Comme $\ln(\mathrm{e}^X)=X$ pour tout réel ~X~ :

   $$\log(10^y)=\dfrac{y\ln(10)}{\ln(10)}=y$$

   En particulier, $\log(10)=1$, donc $\log(10x)=1+\log(x)$. **Multiplier ~x~ par ~10~ ajoute ~1~ à son logarithme décimal.**

2. On fait fonctionner ~n~ machines identiques. L'intensité ~I~ d'une machine est multipliée par ~n~ :

   $$\begin{align*} 10\log\left(\dfrac{nI}{I_0}\right) &= 10\log(n)+10\log\left(\dfrac{I}{I_0}\right) \\ &= 10\log(n)+80 \end{align*}$$

   Pour ~n=2~, le niveau est $80+10\log(2)\approx83$. **Deux machines produisent environ ~83~ dB, pas ~160~ dB.**

   Le niveau atteint ~90~ dB si et seulement si $\log(n)=1$. Alors $\ln(n)=\ln(10)$, donc ~n=10~. **Il faut ~10~ machines.**

3. On note $E_1$ et $M_1$ l'énergie et la magnitude du premier séisme, $E_2$ et $M_2$ celles du second. On soustrait les deux relations : $\log(E_1)-\log(E_2)=1.5(M_1-M_2)$.

   Si $E_1=1\,000E_2$, alors $\log(E_1)=\log(10^3)+\log(E_2)$, donc $\log(E_1)-\log(E_2)=3$. Ainsi $1.5(M_1-M_2)=3$. **L'écart entre les magnitudes est ~2~.**

   Si $M_1=9$ et $M_2=6$, alors $\log(E_1)-\log(E_2)=4.5$. Donc $\ln(E_1)=\ln(E_2)+4.5\ln(10)$. On prend l'exponentielle : $E_1=10^{4.5}\times E_2$. Or $10^{4.5}\approx31\,623$. **Le séisme de magnitude ~9~ rayonne environ $31\,600$ fois plus d'énergie.**

4. Si $-\log(c)=3$, alors $\ln(c)=-3\ln(10)$, donc $c=10^{-3}$. De même, un pH de ~5~ correspond à $c=10^{-5}$. Les deux litres de mélange contiennent $10^{-3}+10^{-5}$ moles d'ions oxonium, donc :

   $$c=\dfrac{10^{-3}+10^{-5}}{2}=5.05\times10^{-4}$$

   Alors $-\log(c)\approx3.30$. **L'élève se trompe : le pH du mélange est environ ~3.3~.** Il a fait la moyenne des pH, alors que ce sont les concentrations dont on fait la moyenne. La solution de pH ~3~, ~100~ fois plus concentrée que l'autre, décide presque seule.
