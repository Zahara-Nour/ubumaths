**Partie 1**

1.
   1. La fonction $F_1$ est dérivable sur $[0\,;\,1]$ comme produit de fonctions dérivables. Pour tout $x$ de $[0\,;\,1]$ :

      $$\begin{array}{rcl}F_1'(x)&=&1\times\mathrm{e}^{x}+(x-1)\,\mathrm{e}^{x}\\
      &=&x\,\mathrm{e}^{x}\\
      &=&f_1(x)\end{array}$$

      Donc $F_1$ est une primitive de $f_1$ sur $[0\,;\,1]$.
   2. On utilise cette primitive :

      $$\begin{array}{rcl}I_1&=&F_1(1)-F_1(0)\\
      &=&0\times\mathrm{e}^1-(-1)\times\mathrm{e}^0\\
      &=&1.\end{array}$$
2. Soit $n$ un entier supérieur ou égal à 1. On intègre par parties $I_{n+1}$, en posant pour tout $x$ de $[0\,;\,1]$ :

   $$\begin{array}{ll}u(x)=x^{n+1}&\quad u'(x)=(n+1)\,x^n\\
   v'(x)=\mathrm{e}^{x}&\quad v(x)=\mathrm{e}^{x}\end{array}$$

   Les fonctions $u$ et $v$ sont dérivables sur $[0\,;\,1]$, et leurs dérivées sont continues. Donc :

   $$I_{n+1}=\,\Big[x^{n+1}\,\mathrm{e}^{x}\Big]_0^1\;-\;\int_0^1(n+1)\,x^n\,\mathrm{e}^{x}\,\mathrm{d}x$$

   Le crochet vaut $1^{n+1}\,\mathrm{e}^1-0=\mathrm{e}$. Par linéarité de l'intégrale, on sort le facteur $n+1$ :

   $$I_{n+1}=\mathrm{e}-(n+1)\,I_n.$$
3. On applique la relation précédente avec $n=1$ :

   $$I_2=\mathrm{e}-2I_1=\mathrm{e}-2.$$
4. Au départ, `a` vaut $1$, c'est-à-dire $I_1$, et la liste `L` contient cette seule valeur.

   Au passage numéro $i$ dans la boucle, `a` contient $I_i$. Il est remplacé par $\mathrm{e}-(i+1)\,I_i$, c'est-à-dire par $I_{i+1}$ d'après la question 2. Cette valeur est ajoutée à la liste.

   Pour l'appel `mystere(5)`, la variable `i` prend les valeurs $1$, $2$, $3$ et $4$. Le programme renvoie donc la liste des cinq premiers termes de la suite, en valeurs approchées :

   $$[I_1,\ I_2,\ I_3,\ I_4,\ I_5]$$

**Partie 2**

1.
   1. Pour tout $x$ de $[0\,;\,1]$, $x^n\geqslant0$ et $\mathrm{e}^{x}>0$ : la fonction $f_n$ est continue et positive sur $[0\,;\,1]$. Donc $I_n$ est l'aire, en unités d'aire, du domaine délimité par la courbe $C_n$, l'axe des abscisses et les droites d'équations $x=0$ et $x=1$.
   2. Quand $n$ augmente, la courbe $C_n$ se rapproche de l'axe des abscisses, sauf tout près de $x=1$. L'aire sous la courbe semble devenir aussi petite que l'on veut. On conjecture que la suite $(I_n)$ converge vers $0$.
2. Soit $n$ un entier supérieur ou égal à 1. Pour tout $x$ de $[0\,;\,1]$, la croissance de la fonction exponentielle donne :

   $$0\leqslant\mathrm{e}^{x}\leqslant\mathrm{e}^1$$

   On multiplie par $x^n$, qui est positif :

   $$0\leqslant x^n\,\mathrm{e}^{x}\leqslant\mathrm{e}\,x^n$$

   Ces fonctions sont continues et $0<1$. L'intégrale conserve l'ordre, donc :

   $$0\leqslant I_n\leqslant\int_0^1\mathrm{e}\,x^n\,\mathrm{d}x$$

   Par linéarité, on sort la constante $\mathrm{e}$ de l'intégrale :

   $$0\leqslant I_n\leqslant\mathrm{e}\int_0^1x^n\,\mathrm{d}x.$$
3. On calcule la dernière intégrale. Une primitive de $x\mapsto x^n$ est $x\mapsto\dfrac{x^{n+1}}{n+1}$, donc :

   $$\int_0^1x^n\,\mathrm{d}x=\dfrac{1^{n+1}}{n+1}-0=\dfrac{1}{n+1}$$

   L'encadrement devient, pour tout $n\geqslant1$ :

   $$0\leqslant I_n\leqslant\dfrac{\mathrm{e}}{n+1}$$

   Or $\lim\limits_{n\to+\infty}\dfrac{\mathrm{e}}{n+1}=0$. D'après le théorème des gendarmes :

   $$\lim\limits_{n\to+\infty}I_n=0.$$

   La conjecture est démontrée.
