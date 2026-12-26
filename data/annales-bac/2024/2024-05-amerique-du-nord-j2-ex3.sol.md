1. La fonction $g$ est un polynôme, donc elle est dérivable sur $[0\,;\,1]$. Pour tout $x$ de $[0\,;\,1]$ :

   $$g'(x)=2-2x=2(1-x)$$

   Pour tout $x$ de $[0\,;\,1[$, $1-x>0$, donc $g'(x)>0$. De plus, $g'$ s'annule seulement en $1$. La fonction $g$ est donc strictement croissante sur $[0\,;\,1]$.

   Enfin, $g(0)=0$ et $g(1)=2-1=1$.
2. On calcule les deux termes l'un après l'autre :

   $$u_1=g\left(\dfrac{1}{2}\right)=2\times\dfrac{1}{2}-\left(\dfrac{1}{2}\right)^2=\dfrac{3}{4}$$

   puis

   $$u_2=g\left(\dfrac{3}{4}\right)=2\times\dfrac{3}{4}-\left(\dfrac{3}{4}\right)^2=\dfrac{15}{16}.$$
3. On note $\mathcal{P}(n)$ la propriété : $0<u_n<u_{n+1}<1$.
   - **Initialisation.** $u_0=\dfrac{1}{2}$ et $u_1=\dfrac{3}{4}$. On a bien $0<\dfrac{1}{2}<\dfrac{3}{4}<1$ : $\mathcal{P}(0)$ est vraie.
   - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $0<u_n<u_{n+1}<1$. La fonction $g$ est strictement croissante sur $[0\,;\,1]$, donc :

     $$g(0)<g(u_n)<g(u_{n+1})<g(1)$$

     Or $g(0)=0$, $g(1)=1$, $g(u_n)=u_{n+1}$ et $g(u_{n+1})=u_{n+2}$. Donc $0<u_{n+1}<u_{n+2}<1\,:$ $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel $n$, $0<u_n<u_{n+1}<1$.
4. D'après la question **3**, pour tout entier naturel $n$, $u_n<u_{n+1}$ et $u_n<1$. La suite $(u_n)$ est donc croissante et majorée par $1$. Toute suite croissante et majorée converge, donc $(u_n)$ est convergente.
5. Pour tout entier naturel $n$, $0<u_n<1$, donc $\ell$ appartient à $[0\,;\,1]$. La fonction $g$ est continue sur $[0\,;\,1]$ et $u_{n+1}=g(u_n)$, donc la limite $\ell$ vérifie $g(\ell)=\ell$ :

   $$\begin{array}{rcl}2\ell-\ell^2=\ell&\iff&\ell-\ell^2=0\\
   &\iff&\ell(1-\ell)=0\\
   &\iff&\ell=0\ \text{ou}\ \ell=1\end{array}$$

   La suite $(u_n)$ est croissante, donc $u_n\geqslant u_0=\dfrac{1}{2}$ pour tout $n$, et $\ell\geqslant\dfrac{1}{2}$. La valeur $0$ est exclue : $\ell=1$.
6. Soit $n$ un entier naturel. On calcule d'abord $1-u_{n+1}$ :

   $$\begin{array}{rcl}1-u_{n+1}&=&1-\left(2u_n-u_n^2\right)\\
   &=&1-2u_n+u_n^2\\
   &=&(1-u_n)^2\end{array}$$

   Comme $u_n<1$, le nombre $1-u_n$ est strictement positif. Donc :

   $$\begin{array}{rcl}v_{n+1}&=&\ln\left((1-u_n)^2\right)\\
   &=&2\ln(1-u_n)\\
   &=&2v_n\end{array}$$

   La suite $(v_n)$ est géométrique de raison $2$. Son premier terme est :

   $$v_0=\ln\left(1-\dfrac{1}{2}\right)=\ln\left(\dfrac{1}{2}\right)=-\ln(2).$$
7. Pour tout entier naturel $n$, $v_n=v_0\times2^n$, donc :

   $$v_n=-2^n\ln(2).$$
8. Soit $n$ un entier naturel. Comme $v_n=\ln(1-u_n)$, on a $1-u_n=\mathrm{e}^{v_n}$, donc :

   $$u_n=1-\mathrm{e}^{v_n}=1-\mathrm{e}^{-2^n\ln(2)}.$$

   **Limite.** Comme $2>1$, $\lim\limits_{n\to+\infty}2^n=+\infty$. Or $\ln(2)>0$, donc $\lim\limits_{n\to+\infty}\left(-2^n\ln(2)\right)=-\infty$. Comme $\lim\limits_{X\to-\infty}\mathrm{e}^{X}=0$, on obtient par composition $\lim\limits_{n\to+\infty}\mathrm{e}^{-2^n\ln(2)}=0$. Donc :

   $$\lim\limits_{n\to+\infty}u_n=1.$$

   On retrouve la limite de la question **5**.
9. À chaque tour, le rang augmente de $1$ et `u` prend la valeur du terme suivant, $g(u)=2u-u^2$.

   ```python
   def seuil():
       n=0
       u=0.5
       while u<0.95:
           n=n+1
           u=2*u-u**2
       return n
   ```

   *Remarque :* $u_2=0{,}9375$ et $u_3\approx0{,}996$, donc la fonction renvoie $3$.
