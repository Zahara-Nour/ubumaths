1. **Affirmation 1 : fausse.**

   Le numérateur et le dénominateur tendent tous les deux vers $+\infty$ : c'est une forme indéterminée. On met $5^n$ en facteur au numérateur et $3^n$ au dénominateur :

   $$u_n=\dfrac{5^n\left(\dfrac{1}{5^n}+1\right)}{3^n\left(\dfrac{2}{3^n}+1\right)}$$

   Donc :

   $$u_n=\left(\dfrac{5}{3}\right)^n\times\dfrac{\dfrac{1}{5^n}+1}{\dfrac{2}{3^n}+1}$$

   Comme $5>1$ et $3>1$, $\lim\limits_{n\to+\infty}5^n=+\infty$ et $\lim\limits_{n\to+\infty}3^n=+\infty$. Le second facteur tend donc vers $\dfrac{0+1}{0+1}=1$.

   Comme $\dfrac{5}{3}>1$, $\lim\limits_{n\to+\infty}\left(\dfrac{5}{3}\right)^n=+\infty$. Par produit :

   $$\lim\limits_{n\to+\infty}u_n=+\infty$$

   La suite $(u_n)$ ne converge pas.
2. **Affirmation 2 : vraie.**

   On démontre par récurrence la propriété $\mathcal{P}(n)$ : $w_n\geqslant n$.
   - **Initialisation.** $w_0=0$, donc $w_0\geqslant0$ : $\mathcal{P}(0)$ est vraie.
   - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $w_n\geqslant n$. Alors $3w_n\geqslant3n$, donc :

     $$\begin{array}{rcl}w_{n+1}&=&3w_n-2n+3\\
     &\geqslant&3n-2n+3\\
     &=&n+3\end{array}$$

     Or $n+3\geqslant n+1$, donc $w_{n+1}\geqslant n+1$ : $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel $n$, $w_n\geqslant n$.
3. **Affirmation 3 : fausse.**

   La courbe d'une fonction dérivable et convexe sur un intervalle est au-dessus de toutes ses tangentes sur cet intervalle.

   Or, d'après le graphique, la courbe $\mathcal{C}_f$ est en dessous de sa tangente $T$ autour du point $A$, par exemple au point d'abscisse $4$. La fonction $f$ n'est donc pas convexe sur $]0\,;\,+\infty[$.
4. **Affirmation 4 : vraie.**

   On étudie la fonction $g$ définie sur $]0\,;\,+\infty[$ par $g(x)=\ln(x)-x+1$. Elle est dérivable et, pour tout $x>0$ :

   $$g'(x)=\dfrac{1}{x}-1=\dfrac{1-x}{x}$$

   Comme $x>0$, $g'(x)$ a le signe de $1-x$ : il est positif sur $]0\,;\,1]$ et négatif sur $[1\,;\,+\infty[$.

   La fonction $g$ est donc croissante sur $]0\,;\,1]$ et décroissante sur $[1\,;\,+\infty[$. Elle admet un maximum en $1$, égal à :

   $$g(1)=\ln(1)-1+1=0$$

   Donc, pour tout réel $x>0$, $g(x)\leqslant0$, c'est-à-dire $\ln(x)-x+1\leqslant0$.
