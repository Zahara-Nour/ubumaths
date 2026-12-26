**Partie A : étude d'une fonction**

1.
   1. La fonction $x\mapsto\ln\left(x^2+1\right)$ est de la forme $\ln\circ\,u$, avec $u(x)=x^2+1>0$ et $u'(x)=2x$. Sa dérivée est $\dfrac{u'}{u}$. Pour tout réel $x$ :

      $$f'(x)=1-\dfrac{2x}{x^2+1}=\dfrac{x^2+1-2x}{x^2+1}$$

      On reconnaît au numérateur l'identité remarquable $(x-1)^2=x^2-2x+1$. On obtient :

      $$f'(x)=\dfrac{(x-1)^2}{x^2+1}.$$
   2. Pour tout réel $x$, $(x-1)^2\geqslant0$ et $x^2+1>0$, donc $f'(x)\geqslant0$. De plus, $f'(x)$ ne s'annule qu'en $x=1$. La fonction $f$ est donc strictement croissante sur $\mathbb{R}$.
2. Soit $x>0$. On factorise par $x^2$ dans le logarithme :

   $$x^2+1=x^2\left(1+\dfrac{1}{x^2}\right)$$

   Les deux facteurs sont strictement positifs, donc le logarithme du produit est la somme des logarithmes :

   $$\ln\left(x^2+1\right)=\ln\left(x^2\right)+\ln\left(1+\dfrac{1}{x^2}\right)$$

   Comme $x>0$, $\ln\left(x^2\right)=2\ln(x)$. On obtient bien :

   $$f(x)=x-2\ln(x)-\ln\left(1+\dfrac{1}{x^2}\right).$$
3. L'expression $x-2\ln(x)$ est une forme indéterminée en $+\infty$. Pour $x>0$, on factorise par $x$ :

   $$x-2\ln(x)=x\left(1-2\,\dfrac{\ln(x)}{x}\right)$$

   Par croissances comparées, $\lim\limits_{x\to+\infty}\dfrac{\ln(x)}{x}=0$, donc la parenthèse tend vers $1$. On en déduit, par produit :

   $$\lim\limits_{x\to+\infty}\left(x-2\ln(x)\right)=+\infty$$

   D'autre part, $\lim\limits_{x\to+\infty}\left(1+\dfrac{1}{x^2}\right)=1$ et la fonction $\ln$ est continue en $1$, donc :

   $$\lim\limits_{x\to+\infty}\ln\left(1+\dfrac{1}{x^2}\right)=\ln(1)=0$$

   Par différence, d'après la question **2** :

   $$\lim\limits_{x\to+\infty}f(x)=+\infty.$$

**Partie B : étude d'une suite**

1. On note $\mathcal{P}(n)$ la propriété : $u_n\geqslant0$.
   - **Initialisation.** $u_0=7$ et $7\geqslant0$, donc $\mathcal{P}(0)$ est vraie.
   - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $u_n\geqslant0$. La fonction $f$ est croissante sur $\mathbb{R}$, donc $f(u_n)\geqslant f(0)$. Or $f(u_n)=u_{n+1}$ et $f(0)=0-\ln(1)=0$. Donc $u_{n+1}\geqslant0$ : $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel $n$, $u_n\geqslant0$.
2. Pour tout entier naturel $n$ :

   $$u_{n+1}-u_n=-\ln\left(u_n^2+1\right)$$

   Or $u_n^2+1\geqslant1$ et la fonction $\ln$ est croissante, donc $\ln\left(u_n^2+1\right)\geqslant\ln(1)=0$. Ainsi $u_{n+1}-u_n\leqslant0$ : la suite $(u_n)$ est décroissante.
3. La suite $(u_n)$ est décroissante et minorée par $0$, donc elle converge.
4. La fonction $f$ est continue sur $\mathbb{R}$, car elle est dérivable. La suite $(u_n)$ converge vers $\ell$ et vérifie $u_{n+1}=f(u_n)$, donc $\ell=f(\ell)$ :

   $$\begin{array}{rcl}\ell=\ell-\ln\left(\ell^2+1\right)&\iff&\ln\left(\ell^2+1\right)=0\\
   &\iff&\ell^2+1=1\\
   &\iff&\ell=0\end{array}$$

   La suite $(u_n)$ converge donc vers $0$.
5.
   1. La boucle doit continuer tant que $u_n>h$, et chaque passage calcule le terme suivant de la suite :

      ```python
      from math import log as ln

      def seuil(h):
          n = 0
          u = 7
          while u > h :
              n = n + 1
              u = u - ln(u**2 + 1)
          return n
      ```
   2. L'appel `seuil(0.01)` renvoie le plus petit entier $n$ tel que $u_n\leqslant0{,}01$. À la calculatrice, $u_{96}\approx0{,}010\,03$ et $u_{97}\approx0{,}009\,93$.

      La suite est décroissante. Donc, pour tout entier $n\leqslant96$, $u_n\geqslant u_{96}>0{,}01$, alors que $u_{97}\leqslant0{,}01$. La valeur renvoyée est **97**.

**Partie C : calcul intégral**

1. La fonction $f$ est strictement croissante sur $[0\,;\,+\infty[$ et $f(0)=0$. Donc $f$ s'annule en $0$, et $f(x)>0$ pour tout $x>0$ : la fonction $f$ est positive sur $[0\,;\,+\infty[$.
2. La fonction $f$ est continue et positive sur $[2\,;\,4]$. L'intégrale $I$ est donc l'aire, en unités d'aire, du domaine délimité par la courbe représentative de $f$, l'axe des abscisses et les droites d'équation $x=2$ et $x=4$.
3. On intègre l'encadrement entre $2$ et $4$. Comme $2\leqslant4$, l'intégration conserve l'ordre et on obtient :

   $$\int_2^4(0{,}5x-1)\,\mathrm{d}x\leqslant I$$

   et

   $$I\leqslant\int_2^4(0{,}25x+0{,}25)\,\mathrm{d}x$$

   On calcule la première intégrale :

   $$\begin{array}{rcl}\displaystyle\int_2^4(0{,}5x-1)\,\mathrm{d}x&=&\left[0{,}25x^2-x\right]_2^4\\
   &=&(4-4)-(1-2)\\
   &=&1\end{array}$$

   puis la seconde, en cherchant d'abord une primitive : $x\mapsto0{,}125x^2+0{,}25x$ convient. Sa valeur en $4$ est $2+1=3$ et sa valeur en $2$ est $0{,}5+0{,}5=1$. L'intégrale vaut donc $3-1=2$.

   On obtient bien :

   $$1\leqslant I\leqslant2.$$
