*Aucune justification n'était demandée. Voici comment trouver chaque réponse.*

1. **Réponse a) : $\ln(x)$.**

   On dérive le produit $x\ln(x)$, puis $-x+1$. Pour tout $x>0$ :

   $$\begin{array}{rcl}f'(x)&=&1\times\ln(x)+x\times\dfrac{1}{x}-1\\
   &=&\ln(x)+1-1\\
   &=&\ln(x).\end{array}$$
2. **Réponse c).**

   Pour tout $x>0$, on développe : $g(x)=x^2-x^2\ln(x)$. On a $\lim\limits_{x\to0}x^2=0$ et, par croissances comparées, $\lim\limits_{x\to0}x^2\ln(x)=0$. Par différence :

   $$\lim\limits_{x\to0}g(x)=0.$$
3. **Réponse d) : 3 solutions.**

   On factorise par $x$ :

   $$f(x)=x\left(x^2-0{,}9x-0{,}1\right)$$

   Le discriminant du trinôme $x^2-0{,}9x-0{,}1$ est :

   $$\Delta=(-0{,}9)^2-4\times1\times(-0{,}1)=1{,}21$$

   Il est strictement positif et $\sqrt{1{,}21}=1{,}1$. Le trinôme a donc deux racines :

   $$\dfrac{0{,}9-1{,}1}{2}=-0{,}1\quad\text{et}\quad\dfrac{0{,}9+1{,}1}{2}=1$$

   Aucune des deux n'est nulle. L'équation $f(x)=0$ a donc trois solutions : $-0{,}1$, $0$ et $1$.
4. **Réponse c).**

   La dérivée de la fonction $x\mapsto H(2x)$ est $x\mapsto2H'(2x)$, c'est-à-dire $x\mapsto2h(2x)$. Il faut donc multiplier $H(2x)$ par $\dfrac{1}{2}$. Si $K(x)=\dfrac{1}{2}H(2x)$, alors :

   $$K'(x)=\dfrac{1}{2}\times2h(2x)=h(2x)=k(x).$$
5. **Réponse b) : $y=2\mathrm{e}x-\mathrm{e}$.**

   On dérive un produit : $f'(x)=1\times\mathrm{e}^{x}+x\mathrm{e}^{x}=(1+x)\mathrm{e}^{x}$. Donc $f'(1)=2\mathrm{e}$, et $f(1)=\mathrm{e}$. La tangente a pour équation $y=f'(1)(x-1)+f(1)$ :

   $$\begin{array}{rcl}y&=&2\mathrm{e}(x-1)+\mathrm{e}\\
   &=&2\mathrm{e}x-\mathrm{e}.\end{array}$$
6. **Réponse d) : $n\geqslant5$.**

   La fonction $\ln$ est strictement croissante, donc :

   $$\begin{array}{l}(0{,}2)^n<0{,}001\\
   \iff n\ln(0{,}2)<\ln(0{,}001)\\
   \iff n>\dfrac{\ln(0{,}001)}{\ln(0{,}2)}\end{array}$$

   Le sens change à la dernière ligne, car on divise par $\ln(0{,}2)$, qui est négatif.

   Or $\dfrac{\ln(0{,}001)}{\ln(0{,}2)}\approx4{,}3$. Les entiers solutions sont donc ceux qui vérifient $n\geqslant5$.

   *Vérification :* $0{,}2^4=0{,}0016$ est plus grand que $0{,}001$, et $0{,}2^5=0{,}00032$ est plus petit.
