La dérivée d'une somme est la somme des dérivées : on dérive chaque terme, où ~x~ est la variable et ~k~ un entier fixé. Les termes constants (~k=0~) ont une dérivée nulle.

1. La dérivée de $x^k$ est $kx^{k-1}$, donc :

   $$f'(x)=\sum_{k=1}^{n}kx^{k-1}.$$
2. Le terme ~k=0~ n'a pas de sens, car on diviserait par ~0~ : la somme commence en fait à ~k=1~. La dérivée de $\dfrac{x^k}{k}$ est $\dfrac{kx^{k-1}}{k}=x^{k-1}$, donc :

   $$f'(x)=\sum_{k=1}^{n}(-1)^{k+1}x^{k-1}.$$
3. Pour $k\geqslant1$, $k!=k\times(k-1)!$, donc la dérivée de $\dfrac{x^k}{k!}$ est $\dfrac{kx^{k-1}}{k!}=\dfrac{x^{k-1}}{(k-1)!}$ :

   $$f'(x)=\sum_{k=1}^{n}\dfrac{x^{k-1}}{(k-1)!}=\sum_{k=0}^{n-1}\dfrac{x^k}{k!}.$$

   On retrouve la même somme, sans son dernier terme.
4. La dérivée de $x\mapsto(3x)^{2k}$ est $x\mapsto3\times2k\times(3x)^{2k-1}$ et, pour $k\geqslant1$, $(2k)!=2k\times(2k-1)!$, donc :

   $$\begin{align*}f'(x)&=\sum_{k=1}^{n}\dfrac{3\times2k\times(3x)^{2k-1}}{(2k)!}\\
   &=3\sum_{k=1}^{n}\dfrac{(3x)^{2k-1}}{(2k-1)!}\end{align*}$$
