**Partie A**

1. Augmenter de $60\,\%$ revient à multiplier par $1+\dfrac{60}{100}=1{,}6$. Pour tout entier naturel $n$, on a donc $u_{n+1}=1{,}6\,u_n$ : la suite $(u_n)$ est géométrique, de raison $1{,}6$ et de premier terme $u_0=0{,}1$. Donc, pour tout entier naturel $n$ :

   $$u_n=0{,}1\times1{,}6^n.$$
2. Comme $1{,}6>1$, $\lim\limits_{n\to+\infty}1{,}6^n=+\infty$. On multiplie par $0{,}1$, qui est positif :

   $$\lim\limits_{n\to+\infty}u_n=+\infty.$$
3. On résout l'inéquation, en utilisant la croissance de la fonction $\ln$ :

   $$\begin{array}{rcl}u_n>0{,}4&\iff&1{,}6^n>4\\
   &\iff&n\ln(1{,}6)>\ln(4)\\
   &\iff&n>\dfrac{\ln(4)}{\ln(1{,}6)}\end{array}$$

   Le sens ne change pas à la dernière ligne, car $\ln(1{,}6)$ est positif.

   Or $\dfrac{\ln(4)}{\ln(1{,}6)}\approx2{,}95$. Le plus petit entier cherché est donc $n=3$.
4. D'après la question 3, $u_3>0{,}4$ : au bout de trois mois, il y aurait plus de $400\,000$ insectes. Selon ce modèle, **l'équilibre du milieu naturel ne serait pas préservé**.

**Partie B**

1. Avec $v_0=0{,}1$ :

   $$v_1=1{,}6\times0{,}1-1{,}6\times0{,}1^2=0{,}144$$

   Au bout d'un mois, il y a $144\,000$ insectes.
2.
   1. On met tous les termes du même côté, puis on factorise :

      $$\begin{array}{rcl}f(x)=x&\iff&0{,}6x-1{,}6x^2=0\\
      &\iff&x(0{,}6-1{,}6x)=0\end{array}$$

      Un produit est nul si et seulement si l'un de ses facteurs est nul : $x=0$ ou $x=\dfrac{0{,}6}{1{,}6}=0{,}375$.

      Ces deux nombres appartiennent à $\left[0\,;\,\dfrac{1}{2}\right]$ : les solutions sont $0$ et $0{,}375$.
   2. La fonction $f$ est dérivable sur $\left[0\,;\,\dfrac{1}{2}\right]$, et pour tout $x$ de cet intervalle :

      $$f'(x)=1{,}6-3{,}2x=3{,}2\left(\dfrac{1}{2}-x\right)$$

      Comme $x\leqslant\dfrac{1}{2}$, on a $f'(x)\geqslant0$. La fonction $f$ est croissante sur $\left[0\,;\,\dfrac{1}{2}\right]$.
3.
   1. On remarque que $v_{n+1}=f(v_n)$. On note $\mathcal{P}(n)$ la propriété : $0\leqslant v_n\leqslant v_{n+1}\leqslant\dfrac{1}{2}$.
      - **Initialisation.** $v_0=0{,}1$ et $v_1=0{,}144$, donc $0\leqslant v_0\leqslant v_1\leqslant\dfrac{1}{2}$ : $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie. La fonction $f$ est croissante sur $\left[0\,;\,\dfrac{1}{2}\right]$, donc :

        $$f(0)\leqslant f(v_n)\leqslant f(v_{n+1})\leqslant f\left(\dfrac{1}{2}\right)$$

        Or $f(0)=0$ et $f\left(\dfrac{1}{2}\right)=0{,}8-0{,}4=0{,}4$, donc :

        $$0\leqslant v_{n+1}\leqslant v_{n+2}\leqslant0{,}4\leqslant\dfrac{1}{2}$$

        Donc $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** On a $0\leqslant v_n\leqslant v_{n+1}\leqslant\dfrac{1}{2}$ pour tout entier naturel $n.$
   2. D'après la question précédente, la suite $(v_n)$ est croissante et majorée par $\dfrac{1}{2}$. D'après le théorème de la limite monotone, elle est convergente.
   3. Les solutions de l'équation $f(x)=x$ sont $0$ et $0{,}375$, donc $\ell$ est l'un de ces deux nombres. La suite est croissante, donc tous ses termes sont supérieurs ou égaux à $v_0=0{,}1$, et sa limite aussi : $\ell\geqslant0{,}1$. Donc $\ell$ n'est pas nul, et on conclut que $\ell=0{,}375.$

      La suite $(v_n)$ est croissante et converge vers $0{,}375$ : tous ses termes sont inférieurs ou égaux à $0{,}375$. Le nombre d'insectes ne dépasse donc jamais $375\,000$, qui est inférieur à $400\,000$. Selon ce modèle, **l'équilibre du milieu naturel sera préservé**.
4.
   1. La boucle continue tant que $v<0{,}4$. Or $v_n\leqslant0{,}375$ pour tout entier naturel $n$, donc cette condition est toujours vraie. **Le programme ne s'arrête jamais** et ne renvoie rien.
   2. La valeur renvoyée est le plus petit entier $n$ tel que $v_n\geqslant0{,}35$. À la calculatrice :

      $$v_5\approx0{,}338\quad\text{et}\quad v_6\approx0{,}358$$

      Comme la suite est croissante, `seuil(0.35)` renvoie $6$.

      **Interprétation :** selon ce modèle, c'est au bout de six mois que la population atteint ou dépasse pour la première fois $350\,000$ insectes.
