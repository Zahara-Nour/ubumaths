1.
   1. On remplace successivement $n$ par $0$, $1$ et $2$ dans la relation de récurrence. D'abord :

      $$u_1=\dfrac{u_0}{1+u_0}=\dfrac{1}{1+1}=\dfrac{1}{2}$$

      Ensuite, $1+u_1=\dfrac{3}{2}$, donc :

      $$u_2=\dfrac{u_1}{1+u_1}=\dfrac{1}{2}\times\dfrac{2}{3}=\dfrac{1}{3}$$

      Enfin, $1+u_2=\dfrac{4}{3}$, donc :

      $$u_3=\dfrac{u_2}{1+u_2}=\dfrac{1}{3}\times\dfrac{3}{4}=\dfrac{1}{4}.$$
   2. À la ligne 3, `u` reçoit le premier terme $u_0=1$. À la ligne 6, une fois le terme ajouté à la liste, on calcule le terme suivant :

      ```python
      def liste(k):
          L = []
          u = 1  # ligne 3
          for i in range(0, k+1):
              L.append(u)
              u = u/(1+u)  # ligne 6
          return(L)
      ```
2. Soit $n$ un entier naturel. On étudie le signe de $u_{n+1}-u_n$ :

   $$\begin{array}{rcl}u_{n+1}-u_n&=&\dfrac{u_n}{1+u_n}-u_n\\
   \;\\
   &=&\dfrac{u_n-u_n(1+u_n)}{1+u_n}\\
   \;\\
   &=&\dfrac{-u_n^2}{1+u_n}\end{array}$$

   Comme $u_n>0$, on a $-u_n^2<0$ et $1+u_n>0$. Donc $u_{n+1}-u_n<0$ : la suite $(u_n)$ est strictement décroissante.
3. La suite $(u_n)$ est décroissante et, comme tous ses termes sont strictement positifs, elle est minorée par $0$. D'après le théorème de convergence monotone, elle converge.
4. On note $\ell$ la limite de la suite. Comme $u_n>0$ pour tout $n$, on a $\ell\geqslant0$, donc $1+\ell$ n'est pas nul.

   La suite $(u_{n+1})$ a aussi pour limite $\ell$. D'autre part, d'après les opérations sur les limites :

   $$\lim\limits_{n\to+\infty}\dfrac{u_n}{1+u_n}=\dfrac{\ell}{1+\ell}$$

   Par unicité de la limite, $\ell=\dfrac{\ell}{1+\ell}$. On résout cette équation :

   $$\begin{array}{rcl}\ell=\dfrac{\ell}{1+\ell}&\iff&\ell(1+\ell)=\ell\\
   &\iff&\ell+\ell^2=\ell\\
   &\iff&\ell^2=0\end{array}$$

   Donc $\ell=0$ : la suite $(u_n)$ converge vers $0$.
5.
   1. Les premiers termes sont $1$, $\dfrac{1}{2}$, $\dfrac{1}{3}$ et $\dfrac{1}{4}$. On conjecture que, pour tout entier naturel $n$ :

      $$u_n=\dfrac{1}{n+1}.$$
   2. On note $\mathcal{P}(n)$ la propriété : $u_n=\dfrac{1}{n+1}$.
      - **Initialisation.** $u_0=1$ et $\dfrac{1}{0+1}=1$ : $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $u_n=\dfrac{1}{n+1}$. Alors :

        $$1+u_n=\dfrac{n+1}{n+1}+\dfrac{1}{n+1}=\dfrac{n+2}{n+1}$$

        On en déduit :

        $$u_{n+1}=\dfrac{u_n}{1+u_n}=\dfrac{1}{n+1}\times\dfrac{n+1}{n+2}$$

        Après simplification :

        $$u_{n+1}=\dfrac{1}{n+2}=\dfrac{1}{(n+1)+1}$$

        Donc $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** On a $u_n=\dfrac{1}{n+1}$ pour tout entier naturel $n.$
