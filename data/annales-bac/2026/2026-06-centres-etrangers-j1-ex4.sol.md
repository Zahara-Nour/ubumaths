**Partie A**

1.
   1. **Limite en $0$.** On écrit $f(x)=\ln(x)\times\dfrac{1}{x^2}$. Or $\lim\limits_{x\to0}\ln(x)=-\infty$ et $\lim\limits_{x\to0}\dfrac{1}{x^2}=+\infty$. Par produit :

      $$\lim\limits_{x\to0}f(x)=-\infty.$$

      **Limite en $+\infty$.** Par croissances comparées :

      $$\lim\limits_{x\to+\infty}f(x)=\lim\limits_{x\to+\infty}\dfrac{\ln(x)}{x^2}=0.$$
   2. La limite infinie en $0$ montre que l'axe des ordonnées, d'équation $x=0$, est une asymptote verticale à la courbe $\mathcal{C}_f$.

      La limite nulle en $+\infty$ montre que l'axe des abscisses, d'équation $y=0$, est une asymptote horizontale à $\mathcal{C}_f$ en $+\infty$.
2. On dérive un quotient, avec $u(x)=\ln(x)$ et $v(x)=x^2$. Pour tout réel $x>0$ :

   $$\begin{array}{rcl}f'(x)&=&\dfrac{\tfrac{1}{x}\times x^2-\ln(x)\times2x}{x^4}\\
   \;\\
   &=&\dfrac{x\left(1-2\ln(x)\right)}{x^4}\\
   \;\\
   &=&\dfrac{1-2\ln(x)}{x^3}.\end{array}$$
3. Pour $x>0$, $x^3>0$, donc $f'(x)$ a le signe de $1-2\ln(x)$. Or, par croissance de la fonction exponentielle :

   $$\begin{array}{rcl}1-2\ln(x)>0&\iff&\ln(x)<\tfrac{1}{2}\\
   &\iff&x<\mathrm{e}^{1/2}\end{array}$$

   avec $\mathrm{e}^{1/2}=\sqrt{\mathrm{e}}$. De même, $1-2\ln(x)=0$ équivaut à $x=\sqrt{\mathrm{e}}$.

   ```variation
   variable: x
   domain: ]0, \sqrt{\mathrm{e}}, +inf

   sign: f'(x)
     0: ||
     0,\sqrt{\mathrm{e}}: +
     \sqrt{\mathrm{e}}: z
     \sqrt{\mathrm{e}},+inf: -

   variation: f(x)
     0: ||, right, -inf, bottom
     \sqrt{\mathrm{e}}: f(\sqrt{\mathrm{e}}), top
     +inf: 0, bottom
   ```

   La fonction $f$ admet un maximum en $\sqrt{\mathrm{e}}$, qui vaut :

   $$f\left(\sqrt{\mathrm{e}}\right)=\dfrac{\ln\left(\sqrt{\mathrm{e}}\right)}{\left(\sqrt{\mathrm{e}}\right)^2}=\dfrac{\tfrac{1}{2}}{\mathrm{e}}=\dfrac{1}{2\mathrm{e}}.$$

   Elle n'a pas de minimum, car sa limite en $0$ est $-\infty$.
4. La tangente $\Delta$ a pour équation $y=f'(1)(x-1)+f(1)$. Or $\ln(1)=0$, donc :

   $$f(1)=\dfrac{0}{1}=0\quad\text{et}\quad f'(1)=\dfrac{1-0}{1}=1$$

   L'équation réduite de $\Delta$ est $y=x-1$.
5. On dérive $f'$ comme un quotient. Pour tout réel $x>0$ :

   $$\begin{array}{rcl}f''(x)&=&\dfrac{-\tfrac{2}{x}\times x^3-\left(1-2\ln(x)\right)\times3x^2}{x^6}\\
   \;\\
   &=&\dfrac{x^2\left(-2-3+6\ln(x)\right)}{x^6}\\
   \;\\
   &=&\dfrac{-5+6\ln(x)}{x^4}.\end{array}$$
6.
   1. Pour $x>0$, $x^4>0$, donc $f''(x)$ a le signe de $-5+6\ln(x)$. Or :

      $$\begin{array}{rcl}-5+6\ln(x)>0&\iff&\ln(x)>\tfrac{5}{6}\\
      &\iff&x>\mathrm{e}^{5/6}\end{array}$$

      Donc $f''$ est négative sur $\left]0\,;\,\mathrm{e}^{5/6}\right]$ et positive sur $\left[\mathrm{e}^{5/6}\,;\,+\infty\right[$ : la fonction $f$ est concave sur $\left]0\,;\,\mathrm{e}^{5/6}\right]$ et convexe sur $\left[\mathrm{e}^{5/6}\,;\,+\infty\right[$.

      La dérivée seconde s'annule en changeant de signe en $\mathrm{e}^{5/6}$ seulement : la courbe $\mathcal{C}_f$ a un unique point d'inflexion, d'abscisse $\mathrm{e}^{5/6}$. Son ordonnée est :

      $$f\left(\mathrm{e}^{5/6}\right)=\dfrac{\tfrac{5}{6}}{\left(\mathrm{e}^{5/6}\right)^2}=\dfrac{5}{6}\,\mathrm{e}^{-5/3}$$

      Le point d'inflexion a pour coordonnées $\left(\mathrm{e}^{5/6}\,;\,\dfrac{5}{6}\,\mathrm{e}^{-5/3}\right)$.
   2. Sur $\left]0\,;\,\mathrm{e}^{5/6}\right]$, la fonction $f$ est concave : sa courbe est en dessous de ses tangentes sur cet intervalle.

      Or $\mathrm{e}^{5/6}>\mathrm{e}^0=1$ : le point $A$, d'abscisse $1$, est sur cette partie de la courbe. La courbe y est donc en dessous de la tangente $\Delta$, d'équation $y=x-1$. Pour tout $x$ de $\left]0\,;\,\mathrm{e}^{5/6}\right]$ :

      $$x-1\geqslant\dfrac{\ln(x)}{x^2}.$$
7. Soit $x$ un réel tel que $x\geqslant\mathrm{e}^{5/6}$. On compare les deux membres à des nombres fixes.

   D'une part, $x-1\geqslant\mathrm{e}^{5/6}-1$, avec $\mathrm{e}^{5/6}-1\approx1{,}30$. Donc $x-1\geqslant1$.

   D'autre part, d'après la question 3, le maximum de $f$ est $\dfrac{1}{2\mathrm{e}}\approx0{,}18$. Donc $f(x)\leqslant1$.

   On obtient $x-1\geqslant1\geqslant f(x)$, c'est-à-dire :

   $$x-1\geqslant\dfrac{\ln(x)}{x^2}.$$

**Partie B**

1. Pour $x\geqslant1$, $\ln(x)\geqslant0$ et $x^2>0$, donc $f(x)\geqslant0$. La fonction $f$ est continue et positive sur $[1\,;\,n]$.

   Donc $I_n$ est l'aire, en unités d'aire, du domaine délimité par la courbe $\mathcal{C}_f$, l'axe des abscisses et les droites d'équations $x=1$ et $x=n$. Pour $n=1$, cette aire est nulle.
2. Soit $n$ un entier naturel non nul. D'après la relation de Chasles :

   $$I_{n+1}-I_n=\displaystyle\int_n^{n+1}f(x)\,\mathrm{d}x$$

   La fonction $f$ est positive sur $[n\,;\,n+1]$, car $n\geqslant1$. L'intégrale est donc positive : $I_{n+1}-I_n\geqslant0$. La suite $(I_n)$ est croissante.
3. Chaque rectangle a pour largeur $1$ : son aire est égale à sa hauteur.

   Le premier rectangle, entre $1$ et $2$, a pour hauteur le maximum de $f$, c'est-à-dire $\dfrac{1}{2\mathrm{e}}$ : c'est la valeur de départ de `S`.

   Les suivants, entre $i$ et $i+1$ pour $i$ allant de $2$ à $9$, ont pour hauteur $f(i)=\dfrac{\ln(i)}{i^2}$. À chaque tour de boucle, on ajoute cette aire à `S`. En Python, `log` désigne la fonction $\ln$.

   ```python
   from math import *

   S=1/(2*exp(1))
   for i in range (2,10):
       S = S + log(i)/i**2
   print(S)
   ```

   Ce script affiche environ $0{,}78$.
4. On pose, pour $x$ dans $[1\,;\,n]$ :

   $$u(x)=\ln(x)\quad\text{et}\quad v'(x)=\dfrac{1}{x^2}$$

   ce qui donne

   $$u'(x)=\dfrac{1}{x}\quad\text{et}\quad v(x)=-\dfrac{1}{x}$$

   Les fonctions $u$ et $v$ sont dérivables, et leurs dérivées sont continues sur $[1\,;\,n]$. Par intégration par parties :

   $$I_n=\,\Big[-\dfrac{\ln(x)}{x}\Big]_1^n\;+\displaystyle\int_1^n\dfrac{1}{x^2}\,\mathrm{d}x$$

   Le crochet vaut $-\dfrac{\ln(n)}{n}$, car $\ln(1)=0$. La dernière intégrale se calcule avec la primitive $x\mapsto-\dfrac{1}{x}$ :

   $$\displaystyle\int_1^n\dfrac{1}{x^2}\,\mathrm{d}x=-\dfrac{1}{n}+1$$

   Donc, pour tout entier naturel non nul $n$ :

   $$I_n=-\dfrac{\ln(n)}{n}-\dfrac{1}{n}+1=\dfrac{n-1-\ln(n)}{n}.$$
5. On écrit, pour tout entier naturel non nul $n$ :

   $$I_n=1-\dfrac{1}{n}-\dfrac{\ln(n)}{n}$$

   Or $\lim\limits_{n\to+\infty}\dfrac{1}{n}=0$ et, par croissances comparées, $\lim\limits_{n\to+\infty}\dfrac{\ln(n)}{n}=0$. Donc :

   $$\lim\limits_{n\to+\infty}I_n=1.$$
