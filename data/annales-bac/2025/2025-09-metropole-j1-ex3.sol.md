**Partie A**

1. **Sens de variation.** Pour tout $x\geqslant2$, $3x-2\geqslant4>0$. La fonction $f$ est donc dérivable sur $[2\,;\,+\infty[$ et :

   $$f'(x)=\dfrac{3}{2\sqrt{3x-2}}$$

   Ce nombre est strictement positif : $f$ est strictement croissante sur $[2\,;\,+\infty[$.

   **Valeur en 2.** $f(2)=\sqrt{3\times2-2}=\sqrt{4}=2$.

   **Limite en $+\infty$.** On a $\lim\limits_{x\to+\infty}(3x-2)=+\infty$ et $\lim\limits_{X\to+\infty}\sqrt{X}=+\infty$. Par composition, $\lim\limits_{x\to+\infty}f(x)=+\infty$.
2.
   1. On note $\mathcal{P}(n)$ la propriété : $2\leqslant u_{n+1}\leqslant u_n\leqslant6$.
      - **Initialisation.** $u_0=6$ et $u_1=\sqrt{3\times6-2}=\sqrt{16}=4$. Comme $2\leqslant4\leqslant6\leqslant6$, $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie : $2\leqslant u_{n+1}\leqslant u_n\leqslant6$. La fonction $f$ est croissante sur $[2\,;\,+\infty[$, donc elle conserve l'ordre :

        $$f(2)\leqslant f(u_{n+1})\leqslant f(u_n)\leqslant f(6)$$

        Or $f(2)=2$ et $f(6)=4$, donc $2\leqslant u_{n+2}\leqslant u_{n+1}\leqslant4\leqslant6$ : $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout entier naturel $n,$ $2\leqslant u_{n+1}\leqslant u_n\leqslant6$.
   2. D'après la question précédente, la suite $(u_n)$ est décroissante, car $u_{n+1}\leqslant u_n$, et minorée par $2$. Toute suite décroissante et minorée converge : $(u_n)$ converge.
3. La limite $\ell$ vérifie $\sqrt{3\ell-2}=\ell$. On élève au carré :

   $$3\ell-2=\ell^2,\ \text{ donc }\ \ell^2-3\ell+2=0$$

   Le discriminant est $\Delta=(-3)^2-4\times1\times2=1$. Les solutions de cette équation sont $\dfrac{3-1}{2}=1$ et $\dfrac{3+1}{2}=2$.

   Or $u_n\geqslant2$ pour tout $n$, donc $\ell\geqslant2$. On en déduit $\ell=2$.
4.
   1. La boucle calcule les termes de la suite $(u_n)$ tant que $u_n\geqslant a$, avec ici $a=2{,}000001$.

      La suite $(u_n)$ converge vers $2$ et $2<2{,}000001$. À partir d'un certain rang, on a donc $u_n<2{,}000001$. La boucle s'arrête et la fonction renvoie une valeur.
   2. **Si $a>2$ :** comme $(u_n)$ converge vers $2$, on a $u_n<a$ à partir d'un certain rang. La boucle s'arrête.

      **Si $a\leqslant2$ :** pour tout $n$, $u_n\geqslant2\geqslant a$. La condition de la boucle est toujours vraie : la boucle ne s'arrête jamais.

      L'instruction `rang(a)` renvoie donc un résultat pour les valeurs de `a` strictement supérieures à $2$.

**Partie B**

1. $v_1=3-\dfrac{2}{v_0}=3-\dfrac{2}{6}=\dfrac{8}{3}$.
2.
   1. Soit $n$ un entier naturel. On remplace $v_{n+1}$ par $3-\dfrac{2}{v_n}$ :

      $$w_{n+1}=\dfrac{v_{n+1}-1}{v_{n+1}-2}=\dfrac{2-\dfrac{2}{v_n}}{1-\dfrac{2}{v_n}}$$

      On multiplie le numérateur et le dénominateur par $v_n$ :

      $$w_{n+1}=\dfrac{2v_n-2}{v_n-2}=2\times\dfrac{v_n-1}{v_n-2}=2w_n$$

      La suite $(w_n)$ est donc géométrique de raison $2$. Son premier terme est :

      $$w_0=\dfrac{6-1}{6-2}=\dfrac{5}{4}=1{,}25.$$
   2. La suite $(w_n)$ est géométrique, donc $w_n=1{,}25\times2^n$ pour tout entier naturel $n$. L'égalité admise s'écrit alors :

      $$\dfrac{1}{v_n-2}=1{,}25\times2^n-1$$

      On prend l'inverse de chaque membre :

      $$v_n-2=\dfrac{1}{1{,}25\times2^n-1}$$

      Donc $v_n=2+\dfrac{1}{1{,}25\times2^n-1}$.
   3. Comme $2>1$, $\lim\limits_{n\to+\infty}2^n=+\infty$, donc $\lim\limits_{n\to+\infty}(1{,}25\times2^n-1)=+\infty$. Par passage à l'inverse, puis par somme :

      $$\lim\limits_{n\to+\infty}v_n=2.$$
3. D'après la question **2.b**, $v_n<2{,}01$ équivaut à :

   $$\dfrac{1}{1{,}25\times2^n-1}<0{,}01$$

   Pour tout $n$, $1{,}25\times2^n-1>0$. La fonction inverse est strictement décroissante sur $]0\,;\,+\infty[$, donc :

   $$\begin{array}{rcl}v_n<2{,}01&\iff&1{,}25\times2^n-1>100\\
   &\iff&2^n>80{,}8\\
   &\iff&n\ln(2)>\ln(80{,}8)\\
   &\iff&n>\dfrac{\ln(80{,}8)}{\ln(2)}\end{array}$$

   On a utilisé la stricte croissance de la fonction $\ln$, puis $\ln(2)>0$. Or $\dfrac{\ln(80{,}8)}{\ln(2)}\approx6{,}3$.

   Le plus petit entier cherché est donc $7$.

**Partie C**

**Pour la suite $(v_n)$.** D'après la partie B, $v_n>2$ pour tout $n$, et $v_n<2{,}01$ si et seulement si $n\geqslant7$. Donc $v_n$ appartient à $]1{,}99\,;\,2{,}01[$ si et seulement si $n\geqslant7$.

**Pour la suite $(u_n)$.** D'après la partie A, $u_n\geqslant2$ pour tout $n$. On cherche donc le premier rang où $u_n<2{,}01$ : c'est la valeur renvoyée par `rang(2.01)`. À la calculatrice :

- $u_{16}\approx2{,}0116$, plus grand que $2{,}01$ ;
- $u_{17}\approx2{,}0087$, plus petit que $2{,}01$.

La suite $(u_n)$ est décroissante, donc $u_n<2{,}01$ si et seulement si $n\geqslant17$.

Les deux conditions sont réunies à partir du plus grand de ces deux rangs : $N=17$.
