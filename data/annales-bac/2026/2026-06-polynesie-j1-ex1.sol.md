**Partie A**

1. Les planches qui ne sont pas en mousse sont en résine : $P\left(\overline{M}\right)=1-0{,}8=0{,}2$. Une planche en mousse est soit en bon état, soit recyclée : $P_M(R)=1-0{,}75=0{,}25$.

   Deux probabilités ne sont pas encore connues : on les trouvera à la question 2.

   ```probtree
   M:0.8
     B:0.75
     R:0.25
   \overline{M}:0.2
     B:0.6
     R:...
     C:...
   ```
2.
   1. Après une saison, $5\,\%$ des planches du stock sont en résine et seront recyclées.
   2. On cherche $P_{\overline{M}}(C)$. On calcule d'abord la probabilité qu'une planche en résine soit recyclée :

      $$P_{\overline{M}}(R)=\dfrac{P\left(\overline{M}\,\cap\,R\right)}{P\left(\overline{M}\right)}=\dfrac{0{,}05}{0{,}2}=0{,}25$$

      Une planche en résine est soit en bon état, soit recyclée, soit consolidée. La somme des probabilités des trois branches issues de $\overline{M}$ vaut $1$, donc :

      $$P_{\overline{M}}(C)=1-0{,}6-0{,}25=0{,}15.$$

      Sur l'arbre, on complète les deux dernières branches avec $0{,}25$ et $0{,}15$.
3. On calcule la probabilité qu'une planche soit en bon état. Les évènements $M$ et $\overline{M}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}P(B)&=&P(M\,\cap\,B)+P\left(\overline{M}\,\cap\,B\right)\\
   &=&0{,}8\times0{,}75+0{,}2\times0{,}6\\
   &=&0{,}6+0{,}12\\
   &=&0{,}72.\end{array}$$

   Après une saison, $72\,\%$ des planches sont en bon état. Or $\dfrac{3}{4}=0{,}75$ et $0{,}72<0{,}75$ : **la gérante a tort**.

**Partie B**

1. L'urne contient $n+5$ boules. Tirer simultanément deux boules, c'est choisir une partie à 2 éléments de l'ensemble des $n+5$ boules : il y a $\dbinom{n+5}{2}$ tirages possibles. Les boules sont indiscernables au toucher, donc ces tirages sont équiprobables.

   Le client gagne dans deux cas, qui ne peuvent pas se produire en même temps :

   – il tire deux boules noires parmi les 5, ce qui fait $\dbinom{5}{2}$ tirages ;

   – il tire deux boules rouges parmi les $n$, ce qui fait $\dbinom{n}{2}$ tirages.

   D'après le principe additif, le nombre de tirages gagnants est la somme de ces deux nombres. On divise par le nombre de tirages possibles :

   $$p=\dfrac{\dbinom{5}{2}+\dbinom{n}{2}}{\dbinom{n+5}{2}}.$$
2. Pour tout entier $k\geqslant2$, le nombre de parties à 2 éléments d'un ensemble à $k$ éléments est $\dfrac{k(k-1)}{2}$. Cette formule reste vraie pour $k=0$ et $k=1$, car elle donne $0$. Donc :

   $$\dbinom{5}{2}+\dbinom{n}{2}=10+\dfrac{n(n-1)}{2}=\dfrac{20+n(n-1)}{2}$$

   et, de même :

   $$\dbinom{n+5}{2}=\dfrac{(n+5)(n+4)}{2}$$

   On divise le premier nombre par le second. Les dénominateurs $2$ se simplifient :

   $$p=\dfrac{20+n(n-1)}{(n+5)(n+4)}.$$
3. On résout l'inéquation $p<\dfrac{1}{2}$, où $n$ est un entier naturel. Le nombre $2(n+5)(n+4)$ est strictement positif : on peut multiplier les deux membres par ce nombre sans changer le sens de l'inégalité.

   $$2\bigl(20+n(n-1)\bigr)\;<\;(n+5)(n+4)$$

   On développe chaque membre :

   $$40+2n^2-2n<n^2+9n+20$$

   ce qui équivaut à :

   $$n^2-11n+20<0$$

   Le discriminant du trinôme $x^2-11x+20$ est $\Delta=(-11)^2-4\times1\times20=41$. Ses racines sont :

   $$x_1=\dfrac{11-\sqrt{41}}{2}\approx2{,}3$$

   et

   $$x_2=\dfrac{11+\sqrt{41}}{2}\approx8{,}7$$

   Le coefficient de $x^2$ est positif, donc le trinôme est strictement négatif entre ses racines. Les entiers compris entre $x_1$ et $x_2$ vont de $3$ à $8$.

   La probabilité de gagner est inférieure à $\dfrac{1}{2}$ lorsque la gérante met dans l'urne $3,$ $4,$ $5,$ $6,$ $7$ ou $8$ boules rouges : l'ensemble cherché est $\{3\,;\,4\,;\,5\,;\,6\,;\,7\,;\,8\}$.
