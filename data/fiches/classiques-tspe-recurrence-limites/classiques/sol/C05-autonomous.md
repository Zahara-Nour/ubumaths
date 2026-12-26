On cherche d'abord la seule limite possible, puis on démontre que l'écart entre ~q_n~ et ce nombre est majoré par une suite géométrique qui tend vers ~0~.

1. L'équation ~x^2=x+1~ s'écrit ~x^2-x-1=0~. Son discriminant est ~5~ et ses solutions sont $\dfrac{1-\sqrt{5}}{2}<0$ et $\dfrac{1+\sqrt{5}}{2}>0$. Donc **$\Phi=\dfrac{1+\sqrt{5}}{2}$**.

   On a ~F_2-F_1=0~ et, pour tout entier ~n>=1~, ~F_{n+2}-F_{n+1}=F_n>0~. La suite ~(F_n)~ est donc croissante. Pour tout entier ~n>=1~, $F_{n+1}\geqslant F_n>0$, donc $q_n\geqslant1$. De plus :

   $$\begin{align*} q_{n+1} &= \dfrac{F_{n+1}+F_n}{F_{n+1}} \\ &= 1+\dfrac{F_n}{F_{n+1}} \\ &= 1+\dfrac{1}{q_n} \end{align*}$$

   Supposons que ~(q_n)~ converge vers un réel $\ell$. Comme $q_n\geqslant1$ pour tout ~n~, on a $\ell\geqslant1$ à la limite. La suite de terme général ~q_{n+1}~ tend aussi vers $\ell$, et $1+\dfrac{1}{q_n}$ tend vers $1+\dfrac{1}{\ell}$. Une suite n'a qu'une limite, donc $\ell=1+\dfrac{1}{\ell}$, puis $\ell^2=\ell+1$. La seule solution positive de cette équation est $\Phi$, donc $\ell=\Phi$.

   **Cela ne suffit pas** : on a supposé que la suite converge, on ne l'a pas démontré.

2. On a $\Phi^2=\Phi+1$. On divise par $\Phi$, qui n'est pas nul : $\Phi=1+\dfrac{1}{\Phi}$. Donc, pour tout entier ~n>=1~ :

   $$\begin{align*} q_{n+1}-\Phi &= \dfrac{1}{q_n}-\dfrac{1}{\Phi} \\ &= \dfrac{\Phi-q_n}{\Phi\times q_n} \end{align*}$$

   Comme $q_n\geqslant1$, on a $\Phi\times q_n\geqslant\Phi>0$. En prenant les valeurs absolues :

   $$\left|q_{n+1}-\Phi\right|=\dfrac{\left|q_n-\Phi\right|}{\Phi\times q_n}\leqslant\dfrac{1}{\Phi}\times\left|q_n-\Phi\right|$$

   Pour tout entier ~n>=1~, on note $P(n)$ la propriété : « $\left|q_n-\Phi\right|\leqslant\left(\dfrac{1}{\Phi}\right)^n$ ».

   **Initialisation.** ~q_1=1~ et $\Phi>1$, donc $\left|q_1-\Phi\right|=\Phi-1=\dfrac{1}{\Phi}$ : $P(1)$ est vraie.

   **Hérédité.** Soit ~n>=1~ un entier tel que $P(n)$ est vraie. Alors :

   $$\begin{align*} \left|q_{n+1}-\Phi\right| &\leqslant \dfrac{1}{\Phi}\times\left|q_n-\Phi\right| \\ &\leqslant \dfrac{1}{\Phi}\times\left(\dfrac{1}{\Phi}\right)^n \\ &\leqslant \left(\dfrac{1}{\Phi}\right)^{n+1} \end{align*}$$

   Donc $P(n+1)$ est vraie.

   **Conclusion.** Par récurrence, $P(n)$ est vraie pour tout entier ~n>=1~.

   Comme $0<\dfrac{1}{\Phi}<1$, $\left(\dfrac{1}{\Phi}\right)^n$ tend vers ~0~. Or $0\leqslant\left|q_n-\Phi\right|\leqslant\left(\dfrac{1}{\Phi}\right)^n$. D'après le théorème des gendarmes, $\left|q_n-\Phi\right|$ tend vers ~0~ : **la suite ~(q_n)~ converge vers le nombre d'or $\Phi$**.

3. L'égalité $q_{n+1}-\Phi=\dfrac{\Phi-q_n}{\Phi\times q_n}$, où $\Phi\times q_n>0$, montre que :

   - si $q_n<\Phi$, alors $q_{n+1}>\Phi$ ;
   - si $q_n>\Phi$, alors $q_{n+1}<\Phi$.

   Pour tout entier ~n>=1~, on note $R(n)$ la propriété : « $\Phi$ est strictement compris entre ~q_n~ et ~q_{n+1}~ ».

   **Initialisation.** ~q_1=1~, ~q_2=2~ et $1<\Phi<2$ : $R(1)$ est vraie.

   **Hérédité.** Soit ~n>=1~ un entier tel que $R(n)$ est vraie. Alors ~q_{n+1}~ est différent de $\Phi$. D'après la remarque précédente, ~q_{n+1}~ et ~q_{n+2}~ sont de part et d'autre de $\Phi$ : $R(n+1)$ est vraie.

   **Conclusion.** Par récurrence, **$\Phi$ est strictement compris entre ~q_n~ et ~q_{n+1}~ pour tout entier ~n>=1~**.

   Les termes de la suite de Fibonacci sont ~1~, ~1~, ~2~, ~3~, ~5~, ~8~, ~13~, ~21~, ~34~, ~55~, ~89~. Donc $q_9=\dfrac{55}{34}\approx1.61765$ et $q_{10}=\dfrac{89}{55}\approx1.61818$, d'où :

   $$\dfrac{55}{34}<\Phi<\dfrac{89}{55}$$

4. À la calculatrice, $\left(\dfrac{1}{\Phi}\right)^{28}\approx1.41\times10^{-6}$ et $\left(\dfrac{1}{\Phi}\right)^{29}\approx8.70\times10^{-7}$. La suite de terme général $\left(\dfrac{1}{\Phi}\right)^n$ est décroissante, donc la précision est garantie **à partir du rang ~29~**.

   ```python
   from math import sqrt

   phi = (1 + sqrt(5)) / 2
   n = 1
   a = 1
   b = 1
   while abs(b/a - phi) > 10**-6:
       a, b = b, a + b
       n = n + 1
   print(n)
   ```

   Dans ce programme, `a` contient ~F_n~ et `b` contient ~F_{n+1}~. Il affiche `16` : la précision est atteinte dès **le rang ~16~**.

   La majoration suffit pour démontrer la convergence, mais elle sous-estime sa vitesse. À chaque étape, l'écart est divisé par $\Phi\times q_n$, qui est proche de $\Phi^2\approx2.6$, alors qu'on a seulement utilisé $\Phi\approx1.6$.
