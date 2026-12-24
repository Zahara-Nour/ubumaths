1. Avec $u_0=\dfrac{1}{2}$ :

   $$u_1=f\left(\dfrac{1}{2}\right)=\dfrac{4\times0{,}5}{1+3\times0{,}5}=\dfrac{2}{2{,}5}=0{,}8.$$
2.
   1. On note $\mathcal{P}(n)$ la propriété : $\dfrac{1}{2}\leqslant u_n\leqslant u_{n+1}\leqslant2$.
      - **Initialisation.** $u_0=0{,}5$ et $u_1=0{,}8$. On a bien $0{,}5\leqslant0{,}5\leqslant0{,}8\leqslant2$ : $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie. La fonction $f$ est croissante sur un intervalle qui contient $[0{,}5\,;\,2]$, donc elle conserve l'ordre :

        $$f(0{,}5)\leqslant f(u_n)\leqslant f(u_{n+1})\leqslant f(2)$$

        Or $f(0{,}5)=0{,}8$ et $f(2)=\dfrac{8}{7}$. Donc :

        $$0{,}8\leqslant u_{n+1}\leqslant u_{n+2}\leqslant\dfrac{8}{7}$$

        Comme $\dfrac{1}{2}\leqslant0{,}8$ et $\dfrac{8}{7}\leqslant2$, on obtient $0{,}5\leqslant u_{n+1}\leqslant u_{n+2}\leqslant2$ : $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout entier naturel $n,$ $\dfrac{1}{2}\leqslant u_n\leqslant u_{n+1}\leqslant2$.
   2. D'après la question précédente, la suite $(u_n)$ est croissante (car $u_n\leqslant u_{n+1}$) et majorée par $2$. D'après le théorème de convergence des suites monotones, elle est convergente.
   3. Comme $0{,}5\leqslant u_n\leqslant2$ pour tout $n$, la limite vérifie $0{,}5\leqslant\ell\leqslant2$. La fonction $f$ est continue en $\ell$, comme quotient de fonctions continues, et $u_{n+1}=f(u_n)$. Donc $\ell$ est une solution de l'équation $f(x)=x$ :

      $$\begin{array}{rcl}f(\ell)=\ell&\iff&4\ell=\ell(1+3\ell)\\
      &\iff&3\ell-3\ell^2=0\\
      &\iff&3\ell(1-\ell)=0\end{array}$$

      Donc $\ell=0$ ou $\ell=1$. Or $\ell\geqslant0{,}5$, donc $\ell=1$.
3.
   1. La boucle doit continuer tant que la condition $1-u_n<E$ n'est pas réalisée, c'est-à-dire tant que $1-u_n\geqslant E$. À chaque passage, on calcule le terme suivant, $f(u_n)$.

      ```python
      def seuil(E):
          u = 0.5
          n = 0
          while 1 - u >= E:
              u = 4*u/(1 + 3*u)
              n = n + 1
          return n
      ```

      *Remarque :* le programme est prévu pour $E>0$. Si $E=0$, la boucle ne s'arrête jamais : la suite est croissante et tend vers $1$, donc $1-u_n\geqslant0$ pour tout $n.$
   2. Pour $E=10^{-4}$, le programme renvoie $7$.

      *Vérification à la calculatrice :* $1-u_6\approx0{,}00024$ est plus grand que $10^{-4}$, et $1-u_7\approx0{,}00006$ est plus petit que $10^{-4}$.
4.
   1. Soit $n$ un entier naturel. On calcule d'abord $1-u_{n+1}$ :

      $$1-u_{n+1}=\dfrac{1+3u_n-4u_n}{1+3u_n}=\dfrac{1-u_n}{1+3u_n}$$

      Si $1-u_n$ n'est pas nul, alors $1-u_{n+1}$ ne l'est pas non plus. Or $1-u_0=0{,}5$, qui n'est pas nul. Par récurrence, $1-u_n$ n'est donc jamais nul : la suite $(v_n)$ est bien définie.

      On a $v_{n+1}=\dfrac{u_{n+1}}{1-u_{n+1}}$, donc :

      $$v_{n+1}=\dfrac{4u_n}{1+3u_n}\times\dfrac{1+3u_n}{1-u_n}=\dfrac{4u_n}{1-u_n}$$

      On reconnaît $v_{n+1}=4v_n$ : la suite $(v_n)$ est géométrique de raison $4$.

      Son premier terme est $v_0=\dfrac{u_0}{1-u_0}=\dfrac{0{,}5}{0{,}5}=1$. Donc, pour tout entier naturel $n$ :

      $$v_n=v_0\times4^n=4^n.$$
   2. Soit $n$ un entier naturel. On part de la définition de $v_n$ :

      $$\begin{array}{rcl}v_n(1-u_n)&=&u_n\\
      v_n&=&u_n+v_n\,u_n\\
      v_n&=&u_n(1+v_n)\end{array}$$

      Comme $v_n=4^n>0$, le nombre $v_n+1$ n'est pas nul. On peut diviser :

      $$u_n=\dfrac{v_n}{v_n+1}.$$
   3. On remplace $v_n$ par $4^n$, puis on divise le numérateur et le dénominateur par $4^n$, qui n'est pas nul :

      $$u_n=\dfrac{4^n}{4^n+1}=\dfrac{1}{1+\frac{1}{4^n}}$$

      Or $\dfrac{1}{4^n}=\left(\dfrac{1}{4}\right)^n=0{,}25^n$, donc :

      $$u_n=\dfrac{1}{1+0{,}25^n}.$$

      **Limite.** Comme $-1<0{,}25<1$, on a $\lim\limits_{n\to+\infty}0{,}25^n=0$. Par somme et quotient :

      $$\lim\limits_{n\to+\infty}u_n=\dfrac{1}{1+0}=1.$$

      On retrouve la valeur de $\ell$.
