1. On applique la relation de récurrence avec $n=0$, puis avec $n=1$ :

   $$u_1=\dfrac{-0-4}{0+3}=-\dfrac{4}{3}$$

   Le numérateur de $u_2$ est $-u_1-4=\dfrac{4}{3}-4=-\dfrac{8}{3}$, et son dénominateur est $u_1+3=-\dfrac{4}{3}+3=\dfrac{5}{3}$. Donc :

   $$u_2=-\dfrac{8}{3}\times\dfrac{3}{5}=-\dfrac{8}{5}.$$
2. La variable `u` contient d'abord $u_0=0$. À chaque tour de boucle, on la remplace par le terme suivant. Il y a $n$ tours, donc `u` contient $u_n$ à la fin :

   ```python
   def terme(n):
       u = 0
       for i in range(n):
           u = (-u - 4)/(u + 3)
       return(u)
   ```
3. La fonction $f$ est dérivable sur $]{-}3\,;\,+\infty[$ comme quotient de fonctions dérivables dont le dénominateur ne s'annule pas. Pour tout réel $x>-3$ :

   $$f'(x)=\dfrac{-1\times(x+3)-(-x-4)\times1}{(x+3)^2}$$

   Le numérateur vaut $-x-3+x+4=1$, donc :

   $$f'(x)=\dfrac{1}{(x+3)^2}$$

   Ce nombre est strictement positif : $f$ est strictement croissante sur $]{-}3\,;\,+\infty[$.
4. On note $\mathcal{P}(n)$ la propriété : $-2<u_{n+1}\leqslant u_n$.
   - **Initialisation.** $u_0=0$ et $u_1=-\dfrac{4}{3}$. Comme $-2<-\dfrac{4}{3}\leqslant0$, $\mathcal{P}(0)$ est vraie.
   - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $-2<u_{n+1}\leqslant u_n$. Ces trois nombres sont dans l'intervalle $]{-}3\,;\,+\infty[$, où $f$ est strictement croissante. Donc :

     $$f(-2)<f(u_{n+1})\leqslant f(u_n)$$

     Or $f(-2)=\dfrac{2-4}{-2+3}=-2$, $f(u_{n+1})=u_{n+2}$ et $f(u_n)=u_{n+1}$. On obtient $-2<u_{n+2}\leqslant u_{n+1}$ : $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel $n$, $-2<u_{n+1}\leqslant u_n$.
5. D'après la question 4, $u_{n+1}\leqslant u_n$ pour tout entier naturel $n$ : la suite $(u_n)$ est décroissante. De plus, tous ses termes sont supérieurs à $-2$ : elle est minorée par $-2$. Or toute suite décroissante et minorée converge. Donc la suite $(u_n)$ est convergente.
6.
   1. $v_0=\dfrac{1}{u_0+2}=\dfrac{1}{2}$.
   2. Soit $n$ un entier naturel. On calcule d'abord $u_{n+1}+2$ :

      $$\begin{array}{rcl}u_{n+1}+2&=&\dfrac{-u_n-4+2(u_n+3)}{u_n+3}\\
      \;\\
      &=&\dfrac{u_n+2}{u_n+3}\end{array}$$

      On prend l'inverse, puis on écrit $u_n+3=(u_n+2)+1$ :

      $$\begin{array}{rcl}v_{n+1}&=&\dfrac{(u_n+2)+1}{u_n+2}\\
      \;\\
      &=&1+\dfrac{1}{u_n+2}\\
      \;\\
      &=&1+v_n\end{array}$$

      La suite $(v_n)$ est donc arithmétique de raison $1$.
   3. Le premier terme est $v_0=0{,}5$ et la raison est $1$. Pour tout entier naturel $n$ :

      $$v_n=v_0+n\times1=n+0{,}5$$

      Or $v_n=\dfrac{1}{u_n+2}$, donc $u_n+2=\dfrac{1}{v_n}$. On en déduit :

      $$u_n=\dfrac{1}{v_n}-2=\dfrac{1}{n+0{,}5}-2.$$
   4. Comme $\lim\limits_{n\to+\infty}(n+0{,}5)=+\infty$, on a $\lim\limits_{n\to+\infty}\dfrac{1}{n+0{,}5}=0$. Donc :

      $$\lim\limits_{n\to+\infty}u_n=-2.$$
