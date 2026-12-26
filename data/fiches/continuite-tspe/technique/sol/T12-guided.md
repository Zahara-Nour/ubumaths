Méthode : on écrit $u_{n+1}=f(u_n)$, on vérifie que ~f~ est continue en $\ell$, puis on résout l'équation $f(\ell)=\ell$. Justification : $u_{n+1}$ tend vers $\ell$ ; par continuité de ~f~ en $\ell$, $f(u_n)$ tend vers $f(\ell)$ ; par unicité de la limite, $f(\ell)=\ell$.

1. $u_{n+1}=f(u_n)$ avec ~f(x)=0.5x+3~, fonction affine continue sur $\mathbb{R}$. Donc $\ell=0.5\ell+3$, soit $0.5\ell=3$, d'où $\ell=6$.
2. $u_{n+1}=f(u_n)$ avec $f(x)=\sqrt{x+6}$, continue sur $[-6\,;+\infty[$. Comme $u_n\geqslant 0$ pour tout ~n~, la limite vérifie $\ell\geqslant 0$, et ~f~ est continue en $\ell$. Donc

   $$\begin{align*}\ell=\sqrt{\ell+6}&\Rightarrow\ell^2=\ell+6\\&\Rightarrow\ell^2-\ell-6=0\\&\Rightarrow(\ell-3)(\ell+2)=0\end{align*}$$

   donc $\ell=3$ ou $\ell=-2$. Comme $\ell\geqslant 0$, $\ell=3$. Vérification : $\sqrt{3+6}=3$.

3. $u_{n+1}=f(u_n)$ avec $f(x)=\dfrac{4x}{x+1}$, continue sur $[1\,;+\infty[$. Comme $u_n\geqslant 1$ pour tout ~n~, la limite vérifie $\ell\geqslant 1$, et ~f~ est continue en $\ell$. Donc

   $$\begin{align*}\ell=\dfrac{4\ell}{\ell+1}&\Rightarrow\ell(\ell+1)=4\ell\\&\Rightarrow\ell^2-3\ell=0\\&\Rightarrow\ell(\ell-3)=0\end{align*}$$

   donc $\ell=0$ ou $\ell=3$. Comme $\ell\geqslant 1$, $\ell=3$. Vérification : $\dfrac{4\times 3}{3+1}=3$.
