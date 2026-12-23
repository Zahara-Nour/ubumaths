**Partie A**

1. Le discriminant du trinôme $-x^2+7x+8$ est $\Delta=7^2-4\times(-1)\times8=81$. Ses racines sont :

   $$x_1=\dfrac{-7-9}{-2}=8\quad\text{et}\quad x_2=\dfrac{-7+9}{-2}=-1$$

   Le coefficient de $x^2$ est négatif : le trinôme est positif entre ses racines. L'ensemble des solutions de l'inéquation est $[-1\,;\,8]$.
2. Soit $x\in\,]0\,;\,8]$. Alors $x$ appartient à $[-1\,;\,8]$, donc $-x^2+7x+8\geqslant0$. On ajoute $1$ :

   $$-x^2+7x+9\geqslant1$$

   La fonction $\ln$ est croissante, donc $\ln\left(-x^2+7x+9\right)\geqslant\ln(1)$, c'est-à-dire $\ln\left(-x^2+7x+9\right)\geqslant0$.

   Comme $x>0$, on en déduit $f(x)\geqslant0$.
3. Sur $]0\,;\,8]$, la courbe $C_f$ est située au-dessus de l'axe des abscisses, ou sur cet axe.

**Partie B**

1. Le point $M$ a pour coordonnées $(x\,;\,f(x))$. Son projeté orthogonal sur l'axe des abscisses est $N(x\,;\,0)$ et son projeté orthogonal sur l'axe des ordonnées est $P(0\,;\,f(x))$.
2. Le rectangle $ONMP$ a pour côtés $ON=x$, car $x>0$, et $OP=f(x)$, car $f(x)\geqslant0$ d'après la partie A. Donc :

   $$\begin{array}{rcl}A(x)&=&x\times f(x)\\
   &=&x\times\dfrac{10\ln\left(-x^2+7x+9\right)}{x}\\
   &=&10\ln\left(-x^2+7x+9\right).\end{array}$$
3. On étudie les variations de $A$ sur $]0\,;\,8]$. La fonction $A$ est de la forme $10\ln(u)$, avec $u(x)=-x^2+7x+9$. La fonction $u$ est dérivable et strictement positive sur $]0\,;\,8]$, car $u(x)\geqslant1$. Donc :

   $$A'(x)=10\times\dfrac{u'(x)}{u(x)}=\dfrac{10(-2x+7)}{-x^2+7x+9}$$

   Le dénominateur est strictement positif, donc $A'(x)$ a le signe de $-2x+7$. Or $-2x+7\geqslant0$ équivaut à $x\leqslant3{,}5$.

   ```variation
   variable: x
   domain: ]0, 3.5, 8

   sign: A'(x)
     0,3.5: +
     3.5: z
     3.5,8: -

   variation: A(x)
     0: , bottom
     3.5: A(3.5), top
     8: 0, bottom
   ```

   La fonction $A$ est croissante sur $]0\,;\,3{,}5]$, puis décroissante sur $[3{,}5\,;\,8]$ : elle a un maximum en $3{,}5$. L'aire du rectangle est donc maximale lorsque $M$ est le point de $C_f$ d'abscisse $3{,}5$.

   Son ordonnée est $f(3{,}5)=\dfrac{10\ln(21{,}25)}{3{,}5}\approx8{,}73$.

**Partie C**

1. On part de $x=3{,}5$ et on avance de $0{,}1$ en $0{,}1$ tant que l'aire reste strictement supérieure à $k$. À la sortie de la boucle, $A(x)\leqslant k$ : `x` est la valeur cherchée.

   - Ligne 8 : `while A(x) > k:`
   - Ligne 10 : `return x`
2. Sur $[3{,}5\,;\,8]$, la fonction $A$ est décroissante. À la calculatrice :

   - $A(4{,}5)\approx30{,}08$, plus grand que $30$ ;
   - $A(4{,}6)\approx29{,}98$, plus petit que $30$.

   L'instruction `pluspetitevaleur(30)` renvoie donc $4{,}6$.

   *Remarque :* l'ordinateur calcule avec des valeurs approchées. Il peut afficher un nombre très proche de $4{,}6$, comme `4.599999999999998`.
3. D'après la partie B, le maximum de $A$ est $A(3{,}5)=10\ln(21{,}25)\approx30{,}6$. Il est plus petit que $35$.

   Pour $k=35$, la condition `A(x) > k` est donc fausse dès le départ : la boucle n'est jamais exécutée. L'instruction `pluspetitevaleur(35)` renvoie $3{,}5$, la valeur de départ.
