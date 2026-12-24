1. **Affirmation vraie.**

   L'équation $(E)$ s'écrit $y'=y$. Ses solutions sont les fonctions $x\mapsto C\,\mathrm{e}^{x}$, où $C$ est un réel.

   La condition $f(1)=1$ donne $C\,\mathrm{e}=1$, donc $C=\dfrac{1}{\mathrm{e}}=\mathrm{e}^{-1}$.

   Pour tout réel $x$, $f(x)=\mathrm{e}^{-1}\,\mathrm{e}^{x}$. Donc $f(0)=\mathrm{e}^{-1}\times1=\mathrm{e}^{-1}$.
2. **Affirmation fausse.**

   $S_n$ est la somme des $n$ premiers termes de la suite géométrique de premier terme $\tfrac{1}{2}$ et de raison $\tfrac{1}{2}$. Donc :

   $$S_n=\dfrac{1}{2}\times\dfrac{1-\left(\tfrac{1}{2}\right)^n}{1-\tfrac{1}{2}}$$

   Comme $1-\dfrac{1}{2}=\dfrac{1}{2}$, on obtient :

   $$S_n=1-\left(\dfrac{1}{2}\right)^n$$

   Or $-1<\dfrac{1}{2}<1$, donc $\lim\limits_{n\to+\infty}\left(\dfrac{1}{2}\right)^n=0$, puis $\lim\limits_{n\to+\infty}S_n=1$.

   La suite $(S_n)$ converge vers $1$ : elle ne diverge pas.
3. **Affirmation vraie.**

   Pour tout entier naturel $n$, $-1\leqslant\cos n\leqslant1$. On ajoute $n$, puis on divise par $n+1$, qui est strictement positif :

   $$\dfrac{n-1}{n+1}\leqslant u_n\leqslant\dfrac{n+1}{n+1}=1$$

   On cherche la limite du membre de gauche. Pour tout entier naturel $n$ :

   $$\dfrac{n-1}{n+1}=\dfrac{(n+1)-2}{n+1}=1-\dfrac{2}{n+1}$$

   Comme $\lim\limits_{n\to+\infty}\dfrac{2}{n+1}=0$, ce membre a pour limite $1$. Le membre de droite est constant, égal à $1$.

   D'après le théorème des gendarmes, la suite $(u_n)$ converge vers $1$.
4. **Affirmation vraie.**

   On démontre par récurrence la propriété $\mathcal{P}(n)$ : $v_n=2+4^{n+1}$.
   - **Initialisation.** $2+4^{0+1}=6$ et $v_0=6$, donc $\mathcal{P}(0)$ est vraie.
   - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $v_n=2+4^{n+1}$. Alors :

     $$\begin{array}{rcl}v_{n+1}&=&4v_n-6\\
     &=&4\left(2+4^{n+1}\right)-6\\
     &=&8+4^{n+2}-6\\
     &=&2+4^{n+2}\end{array}$$

     Comme $n+2=(n+1)+1$, $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel $n$, $v_n=2+4^{n+1}$.
