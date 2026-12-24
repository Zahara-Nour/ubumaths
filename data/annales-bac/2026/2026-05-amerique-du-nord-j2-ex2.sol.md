**Partie A : étude du sens de variation d'une fonction**

1. Soit $x$ un réel. Comme $\sqrt{1+x^2}$ n'est pas nul :

   $$\begin{array}{rcl}f(x)=x&\iff&2x=x\sqrt{1+x^2}\\
   &\iff&x\left(2-\sqrt{1+x^2}\right)=0\end{array}$$

   Un produit est nul lorsque l'un de ses facteurs est nul : $x=0$ ou $\sqrt{1+x^2}=2$.

   L'égalité $\sqrt{1+x^2}=2$ équivaut à $1+x^2=4$, car les deux membres sont positifs, donc à $x^2=3$. Elle a pour solutions $-\sqrt{3}$ et $\sqrt{3}$.

   L'équation $f(x)=x$ a donc trois solutions : $-\sqrt{3}$, $0$ et $\sqrt{3}$.
2.
   1. La fonction $f$ est un quotient $\dfrac{u}{v}$, avec $u(x)=2x$ et $v(x)=\sqrt{1+x^2}$. On a $u'(x)=2$ et, en dérivant une racine carrée de fonction :

      $$v'(x)=\dfrac{2x}{2\sqrt{1+x^2}}=\dfrac{x}{\sqrt{1+x^2}}$$

      On calcule d'abord le numérateur de $f'(x)$ :

      $$\begin{array}{rcl}u'v-uv'&=&2\sqrt{1+x^2}-\dfrac{2x^2}{\sqrt{1+x^2}}\\
      \;\\
      &=&\dfrac{2\left(1+x^2\right)-2x^2}{\sqrt{1+x^2}}\\
      \;\\
      &=&\dfrac{2}{\sqrt{1+x^2}}\end{array}$$

      On divise par $v(x)^2=1+x^2$ :

      $$f'(x)=\dfrac{2}{\left(1+x^2\right)\sqrt{1+x^2}}.$$
   2. Pour tout réel $x$, $1+x^2>0$ et $\sqrt{1+x^2}>0$, donc $f'(x)>0$. La fonction $f$ est strictement croissante sur $\mathbb{R}$.

**Partie B : étude de la convergence d'une suite récurrente**

1. On note $\mathcal{P}(n)$ la propriété : $1\leqslant u_n\leqslant u_{n+1}<\sqrt{3}$.
   - **Initialisation.** $u_0=1$ et $u_1=f(1)=\dfrac{2}{\sqrt{2}}=\sqrt{2}$. Comme $1\leqslant1\leqslant\sqrt{2}<\sqrt{3}$, $\mathcal{P}(0)$ est vraie.
   - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $1\leqslant u_n\leqslant u_{n+1}<\sqrt{3}$. La fonction $f$ est strictement croissante sur $\mathbb{R}$, donc :

     $$f(1)\leqslant f(u_n)\leqslant f(u_{n+1})<f\left(\sqrt{3}\right)$$

     Or $f(1)=\sqrt{2}$ et, d'après la question 1 de la partie A, $f\left(\sqrt{3}\right)=\sqrt{3}$. On obtient $1\leqslant\sqrt{2}\leqslant u_{n+1}\leqslant u_{n+2}<\sqrt{3}$ : $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel $n$, $1\leqslant u_n\leqslant u_{n+1}<\sqrt{3}$.
2. D'après la question précédente, la suite $(u_n)$ est croissante et majorée par $\sqrt{3}$ : elle converge. On note $\ell$ sa limite.

   Pour tout entier naturel $n$, $1\leqslant u_n<\sqrt{3}$, donc $1\leqslant\ell\leqslant\sqrt{3}$. La fonction $f$ est dérivable sur $\mathbb{R}$, donc continue. Comme $u_{n+1}=f(u_n)$, la limite vérifie $f(\ell)=\ell$.

   D'après la question 1 de la partie A, $\ell$ vaut $-\sqrt{3}$, $0$ ou $\sqrt{3}$. Seul $\sqrt{3}$ est supérieur ou égal à $1$, donc :

   $$\lim\limits_{n\to+\infty}u_n=\sqrt{3}.$$
3.
   1. Soit $n$ un entier naturel. On calcule d'abord $u_{n+1}^2$ :

      $$u_{n+1}^2=\left(\dfrac{2u_n}{\sqrt{1+u_n^2}}\right)^2=\dfrac{4u_n^2}{1+u_n^2}$$

      On en déduit :

      $$\begin{array}{rcl}3-u_{n+1}^2&=&\dfrac{3\left(1+u_n^2\right)-4u_n^2}{1+u_n^2}\\
      \;\\
      &=&\dfrac{3-u_n^2}{1+u_n^2}\end{array}$$

      On divise la première expression par la seconde :

      $$\begin{array}{rcl}v_{n+1}&=&\dfrac{4u_n^2}{1+u_n^2}\times\dfrac{1+u_n^2}{3-u_n^2}\\
      \;\\
      &=&\dfrac{4u_n^2}{3-u_n^2}\\
      \;\\
      &=&4v_n\end{array}$$

      La suite $(v_n)$ est donc géométrique de raison $4$. Son premier terme est :

      $$v_0=\dfrac{u_0^2}{3-u_0^2}=\dfrac{1}{3-1}=0{,}5.$$
   2. Pour tout entier naturel $n$, $v_n=v_0\times4^n=0{,}5\times4^n$.

      On exprime maintenant $u_n^2$ en fonction de $v_n$ :

      $$\begin{array}{rcl}v_n=\dfrac{u_n^2}{3-u_n^2}&\iff&3v_n-v_nu_n^2=u_n^2\\
      &\iff&3v_n=(1+v_n)\,u_n^2\end{array}$$

      Comme $v_n>0$, le nombre $1+v_n$ n'est pas nul, donc :

      $$u_n^2=\dfrac{3v_n}{1+v_n}=\dfrac{1{,}5\times4^n}{1+0{,}5\times4^n}$$

      Or $u_n\geqslant1$, donc $u_n$ est positif. C'est la racine carrée de ce quotient :

      $$u_n=\sqrt{\dfrac{1{,}5\times4^n}{1+0{,}5\times4^n}}.$$
   3. Quand $n$ tend vers $+\infty$, le quotient est une forme indéterminée. On divise le numérateur et le dénominateur par $4^n$ :

      $$u_n=\sqrt{\dfrac{1{,}5}{\tfrac{1}{4^n}+0{,}5}}$$

      Comme $4>1$, $\lim\limits_{n\to+\infty}4^n=+\infty$, donc $\tfrac{1}{4^n}$ tend vers $0$. Le quotient tend vers $\tfrac{1{,}5}{0{,}5}=3$. La fonction racine carrée est continue en $3$, donc :

      $$\lim\limits_{n\to+\infty}u_n=\sqrt{3}.$$

      On retrouve le résultat de la question 2.

**Partie C : étude de la convergence de la somme de termes**

1. La variable `u` part de $u_0=1$. À chaque tour, on ajoute $u^2$ à la somme, puis on calcule le terme suivant de la suite $(u_n)$.

   ```python
   from math import *

   def termes(p):
       u = 1
       S = 0
       L = []
       for i in range(p):
           S = S + u**2
           u = 2*u/sqrt(1 + u**2)
           L.append(S)
       return L
   ```
2. Soit $k$ un entier naturel. On a $1\leqslant u_k\leqslant\sqrt{3}$. La fonction carré est croissante sur $[0\,;\,+\infty[,$ donc :

   $$1\leqslant u_k^2\leqslant3$$

   Soit $n$ un entier naturel non nul. La somme $S_n$ compte $n$ termes, de $u_0^2$ à $u_{n-1}^2$. On ajoute les $n$ encadrements, pour $k$ allant de $0$ à $n-1$ :

   $$n\times1\leqslant S_n\leqslant n\times3$$

   Donc $n\leqslant S_n\leqslant3n$.
3. **Première limite.** Pour tout $n\geqslant1$, $S_n\geqslant n$, et $\lim\limits_{n\to+\infty}n=+\infty$. Par comparaison :

   $$\lim\limits_{n\to+\infty}S_n=+\infty.$$

   **Seconde limite.** On divise l'encadrement $n\leqslant S_n\leqslant3n$ par $n^2$, qui est strictement positif :

   $$\dfrac{1}{n}\leqslant\dfrac{S_n}{n^2}\leqslant\dfrac{3}{n}$$

   Or $\lim\limits_{n\to+\infty}\dfrac{1}{n}=0$ et $\lim\limits_{n\to+\infty}\dfrac{3}{n}=0$. D'après le théorème des gendarmes :

   $$\lim\limits_{n\to+\infty}\dfrac{S_n}{n^2}=0.$$
