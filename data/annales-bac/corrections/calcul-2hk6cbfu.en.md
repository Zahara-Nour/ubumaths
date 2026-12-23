The derivative of a sum is the sum of the derivatives: differentiate each term, where ~x~ is the variable and ~k~ a fixed integer. The constant terms (~k=0~) have derivative zero.

1. The derivative of $x^k$ is $kx^{k-1}$, so:

   $$f'(x)=\sum_{k=1}^{n}kx^{k-1}.$$
2. The term ~k=0~ makes no sense, because it would mean dividing by ~0~: the sum actually starts at ~k=1~. The derivative of $\dfrac{x^k}{k}$ is $\dfrac{kx^{k-1}}{k}=x^{k-1}$, so:

   $$f'(x)=\sum_{k=1}^{n}(-1)^{k+1}x^{k-1}.$$
3. For $k\geqslant1$, $k!=k\times(k-1)!$, so the derivative of $\dfrac{x^k}{k!}$ is $\dfrac{kx^{k-1}}{k!}=\dfrac{x^{k-1}}{(k-1)!}$:

   $$f'(x)=\sum_{k=1}^{n}\dfrac{x^{k-1}}{(k-1)!}=\sum_{k=0}^{n-1}\dfrac{x^k}{k!}.$$

   This is the same sum, without its last term.
4. The derivative of $x\mapsto(3x)^{2k}$ is $x\mapsto3\times2k\times(3x)^{2k-1}$ and, for $k\geqslant1$, $(2k)!=2k\times(2k-1)!$, so:

   $$\begin{align*}f'(x)&=\sum_{k=1}^{n}\dfrac{3\times2k\times(3x)^{2k-1}}{(2k)!}\\
   &=3\sum_{k=1}^{n}\dfrac{(3x)^{2k-1}}{(2k-1)!}\end{align*}$$
