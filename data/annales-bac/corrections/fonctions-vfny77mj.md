1. On réduit au même dénominateur, avec $(x-1)^3(x+1)^3=(x^2-1)^3$ :

   $$\begin{align*}&\dfrac{1}{2(x-1)^3}-\dfrac{1}{2(x+1)^3}\\
   &=\dfrac{(x+1)^3-(x-1)^3}{2(x^2-1)^3}\end{align*}$$

   Or $(x+1)^3=x^3+3x^2+3x+1$ et $(x-1)^3=x^3-3x^2+3x-1$, donc le numérateur vaut $6x^2+2$. On obtient :

   $$\dfrac{6x^2+2}{2(x^2-1)^3}=\dfrac{3x^2+1}{(x^2-1)^3}=f(x).$$
2. Une primitive de $x\mapsto\dfrac{1}{(x-1)^3}$ est $x\mapsto-\dfrac{1}{2(x-1)^2}$, et de même avec ~x+1~. Une primitive de ~f~ est donc :

   $$\begin{align*}F(x)&=-\dfrac{1}{4(x-1)^2}+\dfrac{1}{4(x+1)^2}\\
   &=\dfrac{(x-1)^2-(x+1)^2}{4(x^2-1)^2}\\
   &=\dfrac{-4x}{4(x^2-1)^2}=\dfrac{-x}{(x^2-1)^2}\end{align*}$$

   Sur chacun des intervalles $\left]-\infty~;~-1\right[$, $\left]-1~;~1\right[$ et $\left]1~;~+\infty\right[$, les primitives de ~f~ sont les fonctions $x\mapsto\dfrac{-x}{(x^2-1)^2}+c$, où ~c~ est un réel.
