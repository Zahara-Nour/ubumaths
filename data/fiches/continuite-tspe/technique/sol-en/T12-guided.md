Method: we write $u_{n+1}=f(u_n)$, check that ~f~ is continuous at $\ell$, then solve the equation $f(\ell)=\ell$. Justification: $u_{n+1}$ tends to $\ell$; since ~f~ is continuous at $\ell$, $f(u_n)$ tends to $f(\ell)$; by uniqueness of the limit, $f(\ell)=\ell$.

1. $u_{n+1}=f(u_n)$ with ~f(x)=0.5x+3~, an affine function continuous on $\mathbb{R}$. So $\ell=0.5\ell+3$, that is $0.5\ell=3$, hence $\ell=6$.
2. $u_{n+1}=f(u_n)$ with $f(x)=\sqrt{x+6}$, continuous on $[-6\,;+\infty[$. Since $u_n\geqslant 0$ for every ~n~, the limit satisfies $\ell\geqslant 0$, and ~f~ is continuous at $\ell$. So

   $$\begin{align*}\ell=\sqrt{\ell+6}&\Rightarrow\ell^2=\ell+6\\&\Rightarrow\ell^2-\ell-6=0\\&\Rightarrow(\ell-3)(\ell+2)=0\end{align*}$$

   so $\ell=3$ or $\ell=-2$. Since $\ell\geqslant 0$, $\ell=3$. Check: $\sqrt{3+6}=3$.

3. $u_{n+1}=f(u_n)$ with $f(x)=\dfrac{4x}{x+1}$, continuous on $[1\,;+\infty[$. Since $u_n\geqslant 1$ for every ~n~, the limit satisfies $\ell\geqslant 1$, and ~f~ is continuous at $\ell$. So

   $$\begin{align*}\ell=\dfrac{4\ell}{\ell+1}&\Rightarrow\ell(\ell+1)=4\ell\\&\Rightarrow\ell^2-3\ell=0\\&\Rightarrow\ell(\ell-3)=0\end{align*}$$

   so $\ell=0$ or $\ell=3$. Since $\ell\geqslant 1$, $\ell=3$. Check: $\dfrac{4\times 3}{3+1}=3$.
