**Partie I**

1. Un quotient est nul si et seulement si son numérateur est nul. Pour tout $x>0$ :

   $$\begin{array}{rcl}f(x)=0&\iff&2\ln(x)-1=0\\
   &\iff&\ln(x)=\dfrac{1}{2}\\
   &\iff&x=\mathrm{e}^{1/2}\end{array}$$

   L'unique solution est $\alpha=\mathrm{e}^{1/2}=\sqrt{\mathrm{e}}$. À la calculatrice, $\alpha\approx1{,}65$.
2. La courbe coupe l'axe des abscisses au point d'abscisse $\alpha$. Elle est en dessous de l'axe avant ce point et au-dessus après. On lit donc :

   - si $0<x<\alpha$, alors $f(x)<0$ ;
   - si $x=\alpha$, alors $f(x)=0$ ;
   - si $x>\alpha$, alors $f(x)>0$.

**Partie II**

1.
   1. Quand $x$ tend vers $0$ par valeurs positives, $\ln(x)$ tend vers $-\infty$. Donc $\left[\ln(x)\right]^2$ tend vers $+\infty$ et $-\ln(x)$ tend vers $+\infty$. Par somme :

      $$\lim\limits_{x\to0}g(x)=+\infty.$$
   2. Quand $x$ tend vers $+\infty$, $\ln(x)$ tend vers $+\infty$ : la différence $\left[\ln(x)\right]^2-\ln(x)$ est une forme indéterminée. On factorise cette expression :

      $$g(x)=\ln(x)\left(\ln(x)-1\right)$$

      Les deux facteurs tendent vers $+\infty$. Par produit :

      $$\lim\limits_{x\to+\infty}g(x)=+\infty.$$
2. La fonction $\ln$ est dérivable sur $]0\,;\,+\infty[$, donc $g$ aussi. La dérivée de $u^2$ est $2u'u$, avec ici $u=\ln$. Pour tout $x>0$ :

   $$\begin{array}{rcl}g'(x)&=&2\times\dfrac{1}{x}\times\ln(x)-\dfrac{1}{x}\\
   \;\\
   &=&\dfrac{2\ln(x)-1}{x}\\
   \;\\
   &=&f(x).\end{array}$$
3. Le signe de $g'(x)$ est celui de $f(x)$, trouvé dans la partie I. Le minimum de $g$ est atteint en $\alpha=\sqrt{\mathrm{e}}$. Comme $\ln\left(\sqrt{\mathrm{e}}\right)=\dfrac{1}{2}$ :

   $$g\left(\sqrt{\mathrm{e}}\right)=\left(\dfrac{1}{2}\right)^2-\dfrac{1}{2}=-\dfrac{1}{4}=-0{,}25.$$

   ```variation
   variable: x
   domain: 0, \sqrt{\mathrm{e}}, +inf

   sign: g'(x)
     0: ||
     0,\sqrt{\mathrm{e}}: -
     \sqrt{\mathrm{e}}: z
     \sqrt{\mathrm{e}},+inf: +

   variation: g(x)
     0: ||, right, +inf, top
     \sqrt{\mathrm{e}}: -0.25, bottom
     +inf: +inf, top
   ```
4. Soit $m$ un réel strictement supérieur à $-0{,}25$. La fonction $g$ est dérivable, donc continue, sur $]0\,;\,+\infty[$.

   **Sur $\left]0\,;\,\sqrt{\mathrm{e}}\right]$.** La fonction $g$ est strictement décroissante, de limite $+\infty$ en $0$, et $g\left(\sqrt{\mathrm{e}}\right)=-0{,}25$. Comme $m>-0{,}25$, le corollaire du théorème des valeurs intermédiaires assure que l'équation $g(x)=m$ a une unique solution dans cet intervalle.

   **Sur $\left[\sqrt{\mathrm{e}}\,;\,+\infty\right[$.** La fonction $g$ est strictement croissante, de $-0{,}25$ à $+\infty$. Pour la même raison, l'équation $g(x)=m$ a une unique solution dans cet intervalle.

   Ces deux solutions sont différentes : la seule valeur commune aux deux intervalles est $\sqrt{\mathrm{e}}$, et $g\left(\sqrt{\mathrm{e}}\right)$ n'est pas égal à $m$.

   L'équation $g(x)=m$ admet donc exactement deux solutions.
5. On utilise la forme factorisée de $g(x)$. Pour tout $x>0$ :

   $$\begin{array}{l}g(x)=0\\
   \iff\ln(x)\left(\ln(x)-1\right)=0\\
   \iff\ln(x)=0\ \text{ou}\ \ln(x)=1\\
   \iff x=1\ \text{ou}\ x=\mathrm{e}\end{array}$$

   Les deux solutions de l'équation $g(x)=0$ sont $1$ et $\mathrm{e}$.
