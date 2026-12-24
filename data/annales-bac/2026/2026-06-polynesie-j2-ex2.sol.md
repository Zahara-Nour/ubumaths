**Partie A**

1. La fonction $f$ est de la forme $\ln(u)$, avec $u(x)=8x^3-1$. Sur $[4\,;\,10]$, $u(x)>0$. Comme $u'(x)=24x^2$, on a :

   $$f'(x)=\dfrac{u'(x)}{u(x)}=\dfrac{24x^2}{8x^3-1}$$

   Il reste à factoriser le dénominateur. On développe le produit proposé :

   $$\begin{array}{l}(2x-1)\left(4x^2+2x+1\right)\\
   \quad=8x^3+4x^2+2x-4x^2-2x-1\\
   \quad=8x^3-1\end{array}$$

   Donc, pour tout $x\in[4\,;\,10]$ :

   $$f'(x)=\dfrac{24x^2}{(2x-1)\left(4x^2+2x+1\right)}.$$
2.
   1. Soit $x\in[4\,;\,10]$. Alors $24x^2>0$, $2x-1\geqslant7>0$ et $4x^2+2x+1>0$ comme somme de nombres positifs. Donc $f'(x)>0$ : la fonction $f$ est croissante sur $[4\,;\,10]$.
   2. La fonction $f$ est croissante sur $[4\,;\,10]$, donc pour tout $x$ de cet intervalle, $f(4)\leqslant f(x)\leqslant f(10)$. Or :

      $$\begin{array}{l}f(4)=\ln(511)\approx6{,}24\\
      f(10)=\ln(7\,999)\approx8{,}99\end{array}$$

      Donc $4\leqslant f(4)\leqslant f(x)\leqslant f(10)\leqslant10$, ce qui donne bien $4\leqslant f(x)\leqslant10$.
3.
   1. La fonction $g$ est dérivable sur $[4\,;\,10]$, comme différence de fonctions dérivables, donc elle est continue sur cet intervalle. Elle y est strictement décroissante. De plus :

      $$\begin{array}{l}g(4)=\ln(511)-4\approx2{,}24\\
      g(10)=\ln(7\,999)-10\approx-1{,}01\end{array}$$

      Le nombre $0$ est compris entre $g(10)$ et $g(4)$. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $g(x)=0$ admet une unique solution $\alpha$ sur $[4\,;\,10]$.
   2. À la calculatrice, par balayage :

      $$\begin{array}{l}g(8{,}499)\approx0{,}000\,08>0\\
      g(8{,}500)\approx-0{,}000\,56<0\end{array}$$

      Donc $8{,}499<\alpha<8{,}500$.

**Partie B**

*Remarque :* l'énoncé annonce des parties indépendantes, mais cette partie utilise des résultats de la partie A, qu'on peut admettre.

1. $u_1=f(5)=\ln\left(8\times5^3-1\right)=\ln(999)$, donc $u_1\approx6{,}9$.
2.
   1. On note $\mathcal{P}(n)$ la propriété : $4\leqslant u_n\leqslant u_{n+1}\leqslant10$.
      - **Initialisation.** $u_0=5$ et $u_1\approx6{,}9$. On a bien $4\leqslant u_0\leqslant u_1\leqslant10$ : $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $4\leqslant u_n\leqslant u_{n+1}\leqslant10$. La fonction $f$ est croissante sur $[4\,;\,10]$, donc :

        $$f(4)\leqslant f(u_n)\leqslant f(u_{n+1})\leqslant f(10)$$

        Or $f(u_n)=u_{n+1}$ et $f(u_{n+1})=u_{n+2}$. D'après la question A.2.b, $f(4)\geqslant4$ et $f(10)\leqslant10$. Donc $4\leqslant u_{n+1}\leqslant u_{n+2}\leqslant10$. La propriété $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout $n\in\mathbb{N}$, $4\leqslant u_n\leqslant u_{n+1}\leqslant10$.
   2. D'après la question précédente, pour tout $n\in\mathbb{N}$, $u_n\leqslant u_{n+1}$ et $u_n\leqslant10$. La suite $(u_n)$ est croissante et majorée par $10$ : elle converge.
3. On note $\ell$ la limite de la suite $(u_n)$. Comme $4\leqslant u_n\leqslant10$ pour tout $n$, on a, par passage à la limite, $4\leqslant\ell\leqslant10$.

   La fonction $f$ est dérivable, donc continue sur $[4\,;\,10]$. La suite $(f(u_n))$ converge donc vers $f(\ell)$. Or $f(u_n)=u_{n+1}$, et la suite $(u_{n+1})$ converge vers $\ell$. Par unicité de la limite, $f(\ell)=\ell$, c'est-à-dire $g(\ell)=0$.

   Or $\alpha$ est l'unique solution de l'équation $g(x)=0$ sur $[4\,;\,10]$. Donc $\ell=\alpha$ : la suite $(u_n)$ converge vers $\alpha$.

**Partie C**

1. La boucle calcule les termes de la suite $(u_n)$ tant qu'ils sont strictement inférieurs à $a$. La valeur renvoyée est donc le plus petit entier $n$ tel que $u_n\geqslant a$.

   Ici, $u_{10}<8{,}499$ et $u_{11}\geqslant8{,}499$. Comme la suite est croissante, tous les termes à partir de $u_{11}$ sont supérieurs ou égaux à $8{,}499$.

   *Remarque :* la suite est croissante et converge vers $\alpha$, donc $u_{11}\leqslant\alpha\leqslant8{,}5$. Ainsi, $u_{11}$ est une valeur approchée de $\alpha$ à $10^{-3}$ près.
2. La suite $(u_n)$ est croissante et converge vers $\alpha$, donc tous ses termes sont inférieurs ou égaux à $\alpha$. Pour tout entier naturel $n$ :

   $$u_n\leqslant\alpha\leqslant8{,}5<8{,}6$$

   Lors de l'exécution de `alpha(8.6)`, la condition `u < a` est donc toujours vraie. La boucle `while` ne s'arrête jamais, et l'instruction `return n` n'est jamais atteinte : aucune valeur n'est renvoyée.
