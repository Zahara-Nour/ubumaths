**Partie A**

1.
   1. On dérive un produit. Pour tout $x\geqslant0$ :

      $$\begin{array}{rcl}f'_n(x)&=&n\,x^{n-1}\,\mathrm{e}^{-x}+x^n\times\left(-\mathrm{e}^{-x}\right)\\
      &=&n\,x^{n-1}\,\mathrm{e}^{-x}-x\times x^{n-1}\,\mathrm{e}^{-x}\\
      &=&(n-x)\,x^{n-1}\,\mathrm{e}^{-x}.\end{array}$$
   2. **Signe de la dérivée.** Pour tout $x>0$, $x^{n-1}>0$ et $\mathrm{e}^{-x}>0$. Donc $f'_n(x)$ a le signe de $n-x$ : positif sur $]0\,;\,n[$, nul en $n$, négatif sur $]n\,;\,+\infty[$.

      **Variations.** La fonction $f_n$ est donc strictement croissante sur $[0\,;\,n]$ et strictement décroissante sur $[n\,;\,+\infty[$.

      **Valeur en $0$.** Comme $n\geqslant1$, $f_n(0)=0^n\times\mathrm{e}^0=0$.

      **Valeur en $n$.** On calcule :

      $$f_n(n)=n^n\,\mathrm{e}^{-n}=\dfrac{n^n}{\mathrm{e}^n}=\left(\dfrac{n}{\mathrm{e}}\right)^n$$

      **Limite en $+\infty$.** Par croissances comparées :

      $$\lim\limits_{x\to+\infty}x^n\,\mathrm{e}^{-x}=0.$$
2. On calcule l'image de $1$ : $f_n(1)=1^n\times\mathrm{e}^{-1}=\mathrm{e}^{-1}$. Le point $A\left(1\,;\,\mathrm{e}^{-1}\right)$ appartient donc à $\mathcal{C}_n$.

**Partie B**

1.
   1. La fonction $f_0$ est continue et positive sur $[0\,;\,1]$. Donc $I_0$ est l'aire, en unités d'aire, du domaine délimité par la courbe $\mathcal{C}_0$, l'axe des abscisses et les droites d'équations $x=0$ et $x=1$.
   2. Quand $n$ augmente, l'aire sous la courbe $\mathcal{C}_n$ semble devenir de plus en plus petite : $\mathcal{C}_{100}$ est presque confondue avec l'axe des abscisses. On conjecture que la suite $(I_n)$ converge vers $0$.
2. Une primitive de $x\mapsto\mathrm{e}^{-x}$ est $x\mapsto-\mathrm{e}^{-x}$. Donc :

   $$\begin{array}{rcl}I_0&=&\left[-\mathrm{e}^{-x}\right]_0^1\\
   &=&-\mathrm{e}^{-1}+\mathrm{e}^0\end{array}$$

   On obtient $I_0=1-\dfrac{1}{\mathrm{e}}$.
3.
   1. Soit $x\in[0\,;\,1]$. On a $0\leqslant x\leqslant1$, et $x^n\geqslant0$. En multipliant l'encadrement par $x^n$, on obtient :

      $$0\leqslant x^{n+1}\leqslant x^n.$$
   2. Pour tout $x\in[0\,;\,1]$, $\mathrm{e}^{-x}>0$. On multiplie l'encadrement précédent par $\mathrm{e}^{-x}$ :

      $$0\leqslant x^{n+1}\,\mathrm{e}^{-x}\leqslant x^n\,\mathrm{e}^{-x}$$

      Ces fonctions sont continues sur $[0\,;\,1]$ et $0<1$. Par croissance de l'intégrale :

      $$0\leqslant I_{n+1}\leqslant I_n.$$
4. D'après la question 3.b, la suite $(I_n)$ est décroissante. Elle est aussi minorée par $0$ : $I_{n+1}\geqslant0$ pour tout $n$, et $I_0=1-\dfrac{1}{\mathrm{e}}\geqslant0$.

   Toute suite décroissante et minorée converge : $(I_n)$ converge vers un réel $\ell$. Comme tous ses termes sont positifs ou nuls, $\ell\geqslant0$.
5. Soit $n$ un entier naturel. Pour $x\in[0\,;\,1]$, on pose :
   - $u(x)=x^{n+1}$, donc $u'(x)=(n+1)\,x^n$ ;
   - $v'(x)=\mathrm{e}^{-x}$, et on choisit $v(x)=-\mathrm{e}^{-x}$.

   Les fonctions $u$ et $v$ sont dérivables et leurs dérivées sont continues sur $[0\,;\,1]$. On intègre par parties :

   $$I_{n+1}=\left[-x^{n+1}\,\mathrm{e}^{-x}\right]_0^1+\displaystyle\int_0^1(n+1)\,x^n\,\mathrm{e}^{-x}\,\mathrm{d}x$$

   Le crochet vaut $-\mathrm{e}^{-1}-0=-\dfrac{1}{\mathrm{e}}$. Par linéarité, l'intégrale vaut $(n+1)I_n$. Donc :

   $$I_{n+1}=(n+1)I_n-\dfrac{1}{\mathrm{e}}.$$
6.
   1. On suppose $\ell>0$. Comme $\lim\limits_{n\to+\infty}(n+1)=+\infty$ et $\lim\limits_{n\to+\infty}I_n=\ell>0$, on a par produit :

      $$\lim\limits_{n\to+\infty}(n+1)I_n=+\infty$$

      D'après la question 5, on aurait donc $\lim\limits_{n\to+\infty}I_{n+1}=+\infty$. Mais la suite $(I_n)$ converge vers $\ell$, donc $\lim\limits_{n\to+\infty}I_{n+1}=\ell$, qui est un réel. C'est une contradiction.
   2. D'après la question 4, $\ell\geqslant0$. D'après la question 6.a, $\ell>0$ est impossible. Donc $\ell=0$, ce qui confirme la conjecture.
7. Au départ, la variable `I` contient $1-\dfrac{1}{\mathrm{e}}=I_0$, et la liste `L` contient cette valeur. À chaque tour de boucle, `I` passe de $I_i$ à $(i+1)I_i-\dfrac{1}{\mathrm{e}}=I_{i+1}$, et cette valeur est ajoutée à la liste.

   La boucle tourne 100 fois. L'appel `mystere(100)` renvoie donc la liste des 101 premiers termes de la suite : $I_0$, $I_1$, …, $I_{100}$.

   *Remarque :* l'ordinateur calcule avec des valeurs approchées, et l'erreur est multipliée par $i+1$ à chaque tour. En pratique, les derniers nombres affichés sont donc très loin des vrais termes de la suite.
