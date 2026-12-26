Le logarithme décimal change les multiplications en additions. Sur ces trois échelles, ajouter une même quantité revient donc à multiplier la grandeur mesurée par un même nombre.

1.
   a. On utilise les propriétés de $\ln$ :

      $$\begin{align*} \log(ab) &= \dfrac{\ln(a)+\ln(b)}{\ln(10)} \\ &= \log(a)+\log(b) \end{align*}$$

      De même, $\ln\left(\dfrac{a}{b}\right)=\ln(a)-\ln(b)$. On divise par $\ln(10)$ : **$\log\left(\dfrac{a}{b}\right)=\log(a)-\log(b)$**.
   b. Comme $\ln(\mathrm{e}^X)=X$ pour tout réel ~X~ :

      $$\log(10^y)=\dfrac{\ln\left(\mathrm{e}^{y\ln(10)}\right)}{\ln(10)}=\dfrac{y\ln(10)}{\ln(10)}$$

      Donc **$\log(10^y)=y$**.

      Ainsi, si $x=10^y$, alors $\log(x)=y$. Réciproquement, si $\log(x)=y$, alors $\ln(x)=y\ln(10)$, donc $x=\mathrm{e}^{y\ln(10)}=10^y$. **L'équivalence est démontrée.**
   c. D'après les questions précédentes, $\log(10x)=\log(10)+\log(x)=1+\log(x)$. **Multiplier ~x~ par ~10~ ajoute ~1~ à son logarithme décimal.**

2.
   a. On a $\dfrac{I}{I_0}=\dfrac{10^{-2}}{10^{-12}}=10^{10}$, donc $L=10\times10=100$. **Le niveau sonore est de ~100~ dB.**
   b. Le nouveau niveau est :

      $$\begin{align*} 10\log\left(\dfrac{2I}{I_0}\right) &= 10\left(\log(2)+\log\left(\dfrac{I}{I_0}\right)\right) \\ &= 10\log(2)+L \end{align*}$$

      **Le niveau augmente de $10\log(2)\approx3.01$ dB**, quelle que soit la valeur de ~L~.
   c. **Non.** Les deux machines ont la même intensité, donc l'intensité totale est doublée. D'après la question précédente, le niveau est $80+10\log(2)$ : **environ ~83~ dB**.

      Un son de ~160~ dB aurait une intensité $10^8$ fois plus grande que celle d'une machine : il faudrait cent millions de machines.
   d. Soit ~n~ le nombre de voix. L'intensité est multipliée par ~n~, donc le niveau est $60+10\log(n)$. Il vaut ~80~ si et seulement si $\log(n)=2$, c'est-à-dire $n=10^2$. **Il faut ~100~ voix.**

      Soit ~k~ le nombre par lequel le bouchon divise l'intensité. Le niveau baisse de $10\log(k)$. Or $10\log(k)=30$ si et seulement si $k=10^3$. **Le bouchon divise l'intensité par $1\,000$.**

3.
   a. D'après la question 1) b), **$E=10^{4.8+1.5M}$**. On isole aussi ~M~ dans la relation : **$M=\dfrac{\log(E)-4.8}{1.5}$**.

      Pour ~M=6~, $4.8+1.5\times6=13.8$, donc $E=10^{13.8}\approx6.3\times10^{13}$. **L'énergie est d'environ $6.3\times10^{13}$ J.**
   b. Quand ~M~ augmente de ~1~, $\log(E)$ augmente de ~1.5~. L'énergie est donc multipliée par $10^{1.5}$, soit **environ ~31.6~**.

      Quand ~M~ augmente de ~2~, $\log(E)$ augmente de ~3~. L'énergie est multipliée par $10^3$, soit **exactement $1\,000$**.
   c. La magnitude augmente de ~3~, donc $\log(E)$ augmente de ~4.5~. Or $10^{4.5}\approx31\,623$. **Le séisme de magnitude ~9~ libère environ $31\,600$ fois plus d'énergie que celui de magnitude ~6~.**

4.
   a. $-\log(c)=7$ si et seulement si $\log(c)=-7$, c'est-à-dire **$c=10^{-7}$ mol/L**. Pour un pH de ~2~, la concentration est $10^{-2}$ mol/L. Or $\dfrac{10^{-2}}{10^{-7}}=10^5$ : **la solution de pH ~2~ est $100\,000$ fois plus concentrée.**
   b. Le nouveau pH est :

      $$-\log\left(\dfrac{c}{10}\right)=-\log(c)+\log(10)=-\log(c)+1$$

      **Le pH augmente de ~1~.**
   c. Les concentrations sont $10^{-3}$ et $10^{-5}$ mol/L. Les deux litres de mélange contiennent $10^{-3}+10^{-5}$ moles d'ions oxonium. La concentration est donc la moyenne des deux :

      $$c=\dfrac{10^{-3}+10^{-5}}{2}=5.05\times10^{-4}$$

      Alors $-\log(c)\approx3.30$. **Le pH du mélange est environ ~3.3~, et non ~4~.** La solution de pH ~3~ est ~100~ fois plus concentrée que l'autre : c'est elle qui décide presque seule. On fait la moyenne des concentrations, pas celle des pH.
   d. La concentration est passée de $10^{-8.2}$ à $10^{-8.1}$ mol/L. Elle a été multipliée par $\dfrac{10^{-8.1}}{10^{-8.2}}=10^{0.1}\approx1.26$. **Elle a augmenté d'environ ~26~ %** : une baisse de ~0.1~ seulement cache un changement important.
