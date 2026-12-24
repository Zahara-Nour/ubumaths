1. **Affirmation 1 : vraie.**

   La fonction $f$ est dérivable sur $\mathbb{R}$ comme somme de fonctions dérivables. Pour tout réel $x$ :

   $$f'(x)=-4\,\mathrm{e}^{-x}-\sin(x)+\cos(x)$$

   On ajoute $f(x)$ : les termes en $\mathrm{e}^{-x}$ et en $\sin(x)$ s'éliminent, et il reste :

   $$f'(x)+f(x)=2\cos(x)$$

   Donc $f$ est solution de $(E)$.
2. **Affirmation 2 : vraie.**

   Les abscisses des points d'intersection sont les solutions de l'équation $2x=\sin(x)$. On étudie la différence : soit $h$ la fonction définie sur $\mathbb{R}$ par $h(x)=2x-\sin(x)$.

   La fonction $h$ est dérivable sur $\mathbb{R}$ et $h'(x)=2-\cos(x)$. Or $\cos(x)\leqslant1$, donc $h'(x)\geqslant1>0$ : la fonction $h$ est strictement croissante sur $\mathbb{R}$. Elle s'annule donc au plus une fois.

   De plus, $h(0)=2\times0-\sin(0)=0$. L'équation $h(x)=0$ a donc une seule solution, $x=0$ : les deux courbes ont un seul point d'intersection, l'origine du repère.
3. **Affirmation 3 : fausse.**

   Pour tout entier naturel $n$, $-1\leqslant\sin(n)\leqslant1$. On ajoute $2n$, puis on divise par $n+1$, qui est strictement positif :

   $$\dfrac{2n-1}{n+1}\leqslant v_n\leqslant\dfrac{2n+1}{n+1}$$

   On cherche la limite des deux suites qui encadrent $(v_n)$. Pour $n\geqslant1$, on factorise par $n$ :

   $$\dfrac{2n-1}{n+1}=\dfrac{2-\tfrac{1}{n}}{1+\tfrac{1}{n}}$$

   et

   $$\dfrac{2n+1}{n+1}=\dfrac{2+\tfrac{1}{n}}{1+\tfrac{1}{n}}$$

   Comme $\lim\limits_{n\to+\infty}\dfrac{1}{n}=0$, ces deux suites ont pour limite $2$. D'après le théorème des gendarmes, la suite $(v_n)$ converge vers $2$ : elle ne diverge pas.
4. **Affirmation 4 : vraie.**

   On démontre par récurrence que, pour tout entier $n\geqslant1$, on a $u_n=n^2$. On note $\mathcal{P}(n)$ cette égalité.
   - **Initialisation.** $u_1=1$ et $1^2=1$ : $\mathcal{P}(1)$ est vraie.
   - **Hérédité.** Soit $n\geqslant1$ un entier tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $u_n=n^2$. Alors :

     $$u_{n+1}=n^2+2n+1=(n+1)^2$$

     Donc $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier $n\geqslant1$, $u_n=n^2$.
5. **Affirmation 5 : vraie.**

   Pour tout entier naturel $n$, $u_n=\mathrm{e}^{-n}=\left(\mathrm{e}^{-1}\right)^n$. La suite $(u_n)$ est donc géométrique, de premier terme $u_0=1$ et de raison $q=\mathrm{e}^{-1}$, différente de $1$. La somme de ses $n+1$ premiers termes est :

   $$S_n=\dfrac{1-q^{n+1}}{1-q}=\dfrac{1-\mathrm{e}^{-(n+1)}}{1-\mathrm{e}^{-1}}$$

   Or $\lim\limits_{n\to+\infty}\mathrm{e}^{-(n+1)}=0$, donc :

   $$\lim\limits_{n\to+\infty}S_n=\dfrac{1}{1-\mathrm{e}^{-1}}$$

   On multiplie le numérateur et le dénominateur par $\mathrm{e}$ :

   $$\lim\limits_{n\to+\infty}S_n=\dfrac{\mathrm{e}}{\mathrm{e}-1}.$$
