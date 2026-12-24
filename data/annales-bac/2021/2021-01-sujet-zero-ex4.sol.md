**Partie I**

1. Le nombre dérivé en un point est le coefficient directeur de la tangente en ce point.

   La tangente $\mathcal{T}_A$ est parallèle à l'axe des abscisses, donc $f'\left(\dfrac{1}{\mathrm{e}}\right)=0$.

   La tangente $\mathcal{T}_B$ passe par les points de coordonnées $(0\,;\,3)$ et $(3\,;\,0)$, donc :

   $$f'(1)=\dfrac{0-3}{3-0}=-1.$$
2. Le coefficient directeur de $\mathcal{T}_B$ est $-1$, et son ordonnée à l'origine est $3$. Une équation de $\mathcal{T}_B$ est donc $y=-x+3$.

**Partie II**

1. On calcule deux images. On a $\ln\left(\dfrac{1}{\mathrm{e}}\right)=-1$, et diviser par $\dfrac{1}{\mathrm{e}}$ revient à multiplier par $\mathrm{e}$. Donc :

   $$f\left(\dfrac{1}{\mathrm{e}}\right)=(2-1)\times\mathrm{e}=\mathrm{e}$$

   et

   $$f(1)=\dfrac{2+\ln(1)}{1}=2$$

   La courbe $\mathcal{C}_f$ passe donc par $A$ et par $B$.

   On cherche ensuite ses points d'ordonnée nulle. Pour tout $x>0$ :

   $$\begin{array}{rcl}f(x)=0&\iff&2+\ln(x)=0\\
   &\iff&\ln(x)=-2\\
   &\iff&x=\mathrm{e}^{-2}\end{array}$$

   La courbe $\mathcal{C}_f$ coupe l'axe des abscisses en un point unique, de coordonnées $\left(\mathrm{e}^{-2}\,;\,0\right)$.
2. **En $0$.** On écrit $f(x)=(2+\ln(x))\times\dfrac{1}{x}$. Quand $x$ tend vers $0$ par valeurs supérieures, $\ln(x)$ tend vers $-\infty$, donc $2+\ln(x)$ aussi, et $\dfrac{1}{x}$ tend vers $+\infty$. Par produit, $f(x)$ tend vers $-\infty$.

   **En $+\infty$.** On écrit :

   $$f(x)=\dfrac{2}{x}+\dfrac{\ln(x)}{x}$$

   On a $\lim\limits_{x\to+\infty}\dfrac{2}{x}=0$ et, par croissances comparées, $\lim\limits_{x\to+\infty}\dfrac{\ln(x)}{x}=0$. Par somme :

   $$\lim\limits_{x\to+\infty}f(x)=0.$$
3. La fonction $f$ est un quotient $\dfrac{u}{v}$, avec $u(x)=2+\ln(x)$ et $v(x)=x$. Ces deux fonctions sont dérivables sur $]0\,;\,+\infty[$ et $v$ ne s'annule pas. Pour tout $x>0$, on a $u'(x)=\dfrac{1}{x}$ et $v'(x)=1$, d'où $u'(x)\times v(x)=1$. Donc :

   $$\begin{array}{rcl}f'(x)&=&\dfrac{1-(2+\ln(x))\times1}{x^2}\\
   \;\\
   &=&\dfrac{1-2-\ln(x)}{x^2}\\
   \;\\
   &=&\dfrac{-1-\ln(x)}{x^2}.\end{array}$$
4. Comme $x^2>0$, $f'(x)$ a le signe de $-1-\ln(x)$. La fonction exponentielle est strictement croissante, donc :

   $$\begin{array}{rcl}-1-\ln(x)>0&\iff&\ln(x)<-1\\
   &\iff&x<\mathrm{e}^{-1}\end{array}$$

   De même, $f'(x)=0$ pour $x=\mathrm{e}^{-1}=\dfrac{1}{\mathrm{e}}$, et $f'(x)<0$ pour $x>\mathrm{e}^{-1}$.

   ```variation
   variable: x
   domain: ]0, \mathrm{e}^{-1}, +inf

   sign: f'(x)
     0: ||
     0,\mathrm{e}^{-1}: +
     \mathrm{e}^{-1}: z
     \mathrm{e}^{-1},+inf: -

   variation: f(x)
     0: ||, right, -inf, bottom
     \mathrm{e}^{-1}: \mathrm{e}, top
     +inf: 0, bottom
   ```

   La fonction $f$ est croissante sur $\left]0\,;\,\dfrac{1}{\mathrm{e}}\right]$ et décroissante sur $\left[\dfrac{1}{\mathrm{e}}\,;\,+\infty\right[$.
5. La fonction $f$ est convexe sur les intervalles où $f''$ est positive. Comme $x^3>0$ pour $x>0$, $f''(x)$ a le signe de $1+2\ln(x)$ :

   $$\begin{array}{rcl}1+2\ln(x)\geqslant0&\iff&\ln(x)\geqslant-\tfrac{1}{2}\\
   &\iff&x\geqslant\mathrm{e}^{-1/2}\end{array}$$

   Le plus grand intervalle sur lequel $f$ est convexe est donc $\left[\mathrm{e}^{-1/2}\,;\,+\infty\right[$.
