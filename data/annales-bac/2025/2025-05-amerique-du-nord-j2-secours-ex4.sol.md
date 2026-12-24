**Partie A : Conjecture**

1. On applique la relation $u_{n+2}=u_{n+1}-\dfrac{1}{4}u_n$ :

   | $n$   | 0   | 1              | 2              | 3              | 4              | 5               |
   | :---: | :-: | :------------: | :------------: | :------------: | :------------: | :-------------: |
   | $u_n$ | 0   | $\dfrac{1}{2}$ | $\dfrac{1}{2}$ | $\dfrac{3}{8}$ | $\dfrac{1}{4}$ | $\dfrac{5}{32}$ |

2. À partir du rang $2$, les termes calculés diminuent et restent positifs. À la calculatrice, les termes suivants se rapprochent de $0$ : par exemple, $u_{10}\approx0{,}0098$. On conjecture que la limite de la suite $(u_n)$ est $0$.

**Partie B : Étude d'une suite auxiliaire**

1. $w_0=u_1-\dfrac{1}{2}u_0=\dfrac{1}{2}-0=\dfrac{1}{2}$.
2. Soit $n$ un entier naturel. On remplace $u_{n+2}$ par son expression :

   $$\begin{array}{rcl}w_{n+1}&=&u_{n+2}-\dfrac{1}{2}u_{n+1}\\[8pt]
   &=&u_{n+1}-\dfrac{1}{4}u_n-\dfrac{1}{2}u_{n+1}\\[8pt]
   &=&\dfrac{1}{2}u_{n+1}-\dfrac{1}{4}u_n\end{array}$$

   On met $\dfrac{1}{2}$ en facteur :

   $$w_{n+1}=\dfrac{1}{2}\left(u_{n+1}-\dfrac{1}{2}u_n\right)=\dfrac{1}{2}w_n$$

   La suite $(w_n)$ est donc géométrique de raison $\dfrac{1}{2}$.
3. La suite $(w_n)$ est géométrique de premier terme $w_0=\dfrac{1}{2}$ et de raison $\dfrac{1}{2}$. Pour tout entier naturel $n$ :

   $$w_n=\dfrac{1}{2}\times\left(\dfrac{1}{2}\right)^n=\left(\dfrac{1}{2}\right)^{n+1}.$$
4. Par définition, $w_n=u_{n+1}-\dfrac{1}{2}u_n$, donc $u_{n+1}=w_n+\dfrac{1}{2}u_n$. En remplaçant $w_n$ par son expression :

   $$u_{n+1}=\left(\dfrac{1}{2}\right)^{n+1}+\dfrac{1}{2}u_n.$$
5. On note $\mathcal{P}(n)$ la propriété : $u_n=n\left(\dfrac{1}{2}\right)^n$.
   - **Initialisation.** $u_0=0$ et $0\times\left(\dfrac{1}{2}\right)^0=0$ : $\mathcal{P}(0)$ est vraie.
   - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $u_n=n\left(\dfrac{1}{2}\right)^n$. Alors :

     $$\dfrac{1}{2}u_n=n\times\dfrac{1}{2}\times\left(\dfrac{1}{2}\right)^n=n\left(\dfrac{1}{2}\right)^{n+1}$$

     D'après la question **4** :

     $$u_{n+1}=\left(\dfrac{1}{2}\right)^{n+1}+n\left(\dfrac{1}{2}\right)^{n+1}$$

     donc $u_{n+1}=(n+1)\left(\dfrac{1}{2}\right)^{n+1}$ : $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel $n$, $u_n=n\left(\dfrac{1}{2}\right)^n$.

**Partie C : Étude de la suite $(u_n)$**

1. Soit $n$ un entier naturel. On écrit $u_n$ avec la puissance $n+1$ :

   $$u_n=n\left(\dfrac{1}{2}\right)^n=2n\left(\dfrac{1}{2}\right)^{n+1}$$

   Donc :

   $$\begin{array}{rcl}u_{n+1}-u_n&=&(n+1-2n)\left(\dfrac{1}{2}\right)^{n+1}\\[8pt]
   &=&(1-n)\left(\dfrac{1}{2}\right)^{n+1}\end{array}$$

   Si $n\geqslant1$, alors $1-n\leqslant0$. Comme $\left(\dfrac{1}{2}\right)^{n+1}>0$, on a $u_{n+1}-u_n\leqslant0$. La suite $(u_n)$ est décroissante à partir du rang $1$.
2. Pour tout entier naturel $n$, $u_n=n\left(\dfrac{1}{2}\right)^n\geqslant0$ : la suite $(u_n)$ est minorée par $0$. Elle est aussi décroissante à partir du rang $1$. Or toute suite décroissante et minorée converge : $(u_n)$ est convergente.
3. La limite $\ell$ vérifie :

   $$\begin{array}{rcl}\ell=\ell-\dfrac{1}{4}\ell&\iff&0=-\dfrac{1}{4}\ell\\[8pt]
   &\iff&\ell=0\end{array}$$

   Donc $\lim\limits_{n\to+\infty}u_n=0$.
