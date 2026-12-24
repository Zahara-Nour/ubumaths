1. **Affirmation 1 : vraie.**

   Quand $x$ tend vers $+\infty$, $\ln(x)$ et $x^2$ tendent vers $+\infty$ : leur différence est une forme indéterminée. On met $x^2$ en facteur. Pour tout $x>0$ :

   $$f(x)=x^2\left(\dfrac{\ln(x)}{x^2}-1\right)$$

   Par croissances comparées, $\lim\limits_{x\to+\infty}\dfrac{\ln(x)}{x^2}=0$. La parenthèse tend donc vers $-1$. Comme $\lim\limits_{x\to+\infty}x^2=+\infty$, on a par produit :

   $$\lim\limits_{x\to+\infty}f(x)=-\infty.$$
2. **Affirmation 2 : vraie.**

   La fonction $f$ est dérivable sur $\mathbb{R}$ et, pour tout réel $x$ :

   $$f'(x)=-2\sin(x)-\cos(x)$$

   On calcule séparément les deux termes du membre de gauche :

   - $-2f'(x)=4\sin(x)+2\cos(x)$ ;
   - $3f(x)=6\cos(x)-3\sin(x)$.

   En les ajoutant, on obtient :

   $$-2f'(x)+3f(x)=\sin(x)+8\cos(x)$$

   La fonction $f$ est donc solution de $(E)$.
3. **Affirmation 3 : vraie.**

   On étudie d'abord le sens de variation de $g$. Pour tout $x>0$ :

   $$g'(x)=\dfrac{3}{3x+1}>0$$

   La fonction $g$ est donc strictement croissante sur $]0\,;\,+\infty[$.

   On démontre ensuite par récurrence la propriété $\mathcal{P}(n)$ : $u_{n+1}\leqslant u_n$.
   - **Initialisation.** $u_1=g(25)=\ln(76)+8\approx12{,}3$ et $u_0=25$. Donc $u_1\leqslant u_0$ : $\mathcal{P}(0)$ est vraie.
   - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $u_{n+1}\leqslant u_n$. Ces deux nombres sont strictement positifs et $g$ est croissante sur $]0\,;\,+\infty[$, donc $g(u_{n+1})\leqslant g(u_n)$. Ainsi, $u_{n+2}\leqslant u_{n+1}$ : $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel $n$, $u_{n+1}\leqslant u_n$ : la suite $(u_n)$ est décroissante.
4. **Affirmation 4 : vraie.**

   La fonction $h$ est affine : il existe deux réels $a$ et $b$ tels que $h(x)=ax+b$ pour tout réel $x$. La fonction $k$ est donc un polynôme, deux fois dérivable sur $\mathbb{R}$. Pour tout réel $x$ :

   $$k'(x)=4x^3+2x+a$$

   puis

   $$k''(x)=12x^2+2$$

   Comme $x^2\geqslant0$, on a $k''(x)\geqslant2>0$. La dérivée seconde est positive sur $\mathbb{R}$, donc $k$ est convexe sur $\mathbb{R}$.
5. **Affirmation 5 : fausse.**

   Le mot EULER a 5 lettres, mais la lettre E y figure deux fois. Échanger les deux E ne change pas le mot : on ne peut donc pas compter simplement les $5!=120$ permutations.

   On construit une anagramme en deux étapes :

   - on choisit les 2 places des lettres E parmi les 5 places : il y a $\dbinom{5}{2}=10$ choix ;
   - on range les 3 lettres U, L et R dans les 3 places restantes : il y a $3!=6$ façons.

   D'après le principe multiplicatif, il y a $10\times6=60$ anagrammes. Le mot EULER possède donc 60 anagrammes, et non 120.
