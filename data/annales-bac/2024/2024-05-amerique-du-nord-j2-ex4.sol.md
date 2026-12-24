1. Un point de $\mathcal{C}$ est sur l'axe des abscisses lorsque son ordonnée est nulle. On résout $f(x)=0$ sur $]0\,;\,+\infty[$. Comme $a$ n'est pas nul :

   $$a\ln(x)=0\iff\ln(x)=0\iff x=1$$

   La courbe $\mathcal{C}$ coupe l'axe des abscisses au point d'abscisse $1$.
2. La fonction $F$ est dérivable sur $]0\,;\,+\infty[$ comme produit et différence de fonctions dérivables. Pour tout $x>0$ :

   $$F'(x)=a\left(1\times\ln(x)+x\times\dfrac{1}{x}-1\right)$$

   Donc $F'(x)=a\left(\ln(x)+1-1\right)=a\ln(x)=f(x)$ : la fonction $F$ est une primitive de $f$ sur $]0\,;\,+\infty[$.
3. Le domaine grisé est délimité par $\mathcal{C}$, l'axe des abscisses et les droites d'équation $x=1$ et $x=x_0$.

   Pour tout $x$ de $[1\,;\,x_0]$, $\ln(x)\geqslant0$ et $a>0$, donc $f(x)\geqslant0$. La fonction $f$ est continue et positive sur $[1\,;\,x_0]$, donc l'aire $\mathcal{A}$ du domaine, en unités d'aire, est :

   $$\mathcal{A}=\displaystyle\int_1^{x_0}f(x)\,\mathrm{d}x=F(x_0)-F(1)$$

   Or $F(x_0)=a\left(x_0\ln(x_0)-x_0\right)$ et $F(1)=a\left(1\times\ln(1)-1\right)=-a$. Donc :

   $$\mathcal{A}=a\left(x_0\ln(x_0)-x_0+1\right).$$
4. Les points $A$ et $B$ sont sur l'axe des ordonnées : on cherche leurs ordonnées.

   **Ordonnée de $B$.** Le point $M$ a pour coordonnées $\left(x_0\,;\,a\ln(x_0)\right)$. Son projeté orthogonal $B$ sur l'axe des ordonnées a la même ordonnée que $M$ : $y_B=a\ln(x_0)$.

   **Ordonnée de $A$.** Pour tout $x>0$, $f'(x)=\dfrac{a}{x}$. La tangente $T$ au point d'abscisse $x_0$ a pour équation $y=f'(x_0)(x-x_0)+f(x_0)$, c'est-à-dire :

   $$y=\dfrac{a}{x_0}(x-x_0)+a\ln(x_0)$$

   Le point $A$ est le point de $T$ d'abscisse $0$ :

   $$y_A=\dfrac{a}{x_0}\times(-x_0)+a\ln(x_0)=a\ln(x_0)-a$$

   **Longueur $AB$.** Le repère est orthonormé et $A$ et $B$ ont la même abscisse, donc :

   $$\begin{array}{rcl}AB&=&\left|y_B-y_A\right|\\
   &=&\left|a\ln(x_0)-a\ln(x_0)+a\right|\\
   &=&\left|a\right|\end{array}$$

   Comme $a>0$, on obtient $AB=a$. La longueur $AB$ ne dépend pas de $x_0$ : elle est toujours égale à $a$.
