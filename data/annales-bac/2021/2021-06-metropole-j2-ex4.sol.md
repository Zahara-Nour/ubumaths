**Partie I**

1. **En $0$.** On écrit $h(x)=1+\dfrac{1}{x^2}\times\ln(x)$. Quand $x$ tend vers $0$ par valeurs supérieures, $\dfrac{1}{x^2}$ tend vers $+\infty$ et $\ln(x)$ tend vers $-\infty$. Par produit, puis par somme :

   $$\lim\limits_{x\to0}h(x)=-\infty.$$

   **En $+\infty$.** Par croissances comparées, $\lim\limits_{x\to+\infty}\dfrac{\ln(x)}{x^2}=0$. Par somme :

   $$\lim\limits_{x\to+\infty}h(x)=1.$$
2. On dérive le quotient $\dfrac{u}{v}$, avec $u(x)=\ln(x)$ et $v(x)=x^2$. On a $u'(x)=\dfrac{1}{x}$ et $v'(x)=2x$. Pour tout réel $x>0$ :

   $$h'(x)=\dfrac{\frac{1}{x}\times x^2-\ln(x)\times2x}{\left(x^2\right)^2}=\dfrac{x-2x\ln(x)}{x^4}$$

   On simplifie par $x$, qui n'est pas nul :

   $$h'(x)=\dfrac{1-2\ln(x)}{x^3}.$$
3. Pour $x>0$, $x^3>0$, donc $h'(x)$ a le signe de $1-2\ln(x)$. Comme la fonction exponentielle est strictement croissante :

   $$\begin{array}{rcl}1-2\ln(x)>0&\iff&\ln(x)<\tfrac{1}{2}\\
   &\iff&x<\mathrm{e}^{1/2}\\
   &\iff&x<\sqrt{\mathrm{e}}\end{array}$$

   De même, $1-2\ln(x)=0$ équivaut à $x=\sqrt{\mathrm{e}}.$

   ```variation
   variable: x
   domain: ]0, \sqrt{\mathrm{e}}, +inf

   sign: h'(x)
     0: ||
     0,\sqrt{\mathrm{e}}: +
     \sqrt{\mathrm{e}}: z
     \sqrt{\mathrm{e}},+inf: -

   variation: h(x)
     0: ||, right, -inf, bottom
     \sqrt{\mathrm{e}}: M, top
     +inf: 1, bottom
   ```

   La fonction $h$ est strictement croissante sur $]0\,;\,\sqrt{\mathrm{e}}]$ et strictement décroissante sur $[\sqrt{\mathrm{e}}\,;\,+\infty[$. Son maximum est :

   $$M=h\left(\sqrt{\mathrm{e}}\right)=1+\dfrac{\ln\left(\sqrt{\mathrm{e}}\right)}{\mathrm{e}}=1+\dfrac{1}{2\mathrm{e}}.$$
4. On étudie l'équation sur chacun des deux intervalles.

   **Sur** $]0\,;\,\sqrt{\mathrm{e}}]$, la fonction $h$ est continue, car dérivable, et strictement croissante. Sa limite en $0$ est $-\infty$ et $h\left(\sqrt{\mathrm{e}}\right)=1+\dfrac{1}{2\mathrm{e}}$ est positif. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $h(x)=0$ admet une unique solution $\alpha$ dans cet intervalle.

   **Sur** $[\sqrt{\mathrm{e}}\,;\,+\infty[$, la fonction $h$ est strictement décroissante et sa limite en $+\infty$ est $1$. Donc $h(x)>1$ : l'équation $h(x)=0$ n'a pas de solution dans cet intervalle.

   L'équation $h(x)=0$ admet donc une unique solution $\alpha$ sur $]0\,;\,+\infty[$.

   **Encadrement.** On calcule $h\left(\dfrac{1}{2}\right)$, avec $\ln\left(\dfrac{1}{2}\right)=-\ln(2)$ :

   $$h\left(\dfrac{1}{2}\right)=1-4\ln(2)\approx-1{,}77$$

   De plus, $h(1)=1+\ln(1)=1$. Ainsi :

   $$h\left(\dfrac{1}{2}\right)<h(\alpha)<h(1)$$

   Les nombres $\dfrac{1}{2}$, $\alpha$ et $1$ sont dans $]0\,;\,\sqrt{\mathrm{e}}]$, où $h$ est strictement croissante. Donc :

   $$\dfrac{1}{2}<\alpha<1.$$
5. **Sur** $]0\,;\,\sqrt{\mathrm{e}}]$, $h$ est strictement croissante et $h(\alpha)=0$. Donc $h(x)<0$ si $x<\alpha$, et $h(x)>0$ si $x>\alpha$.

   **Sur** $[\sqrt{\mathrm{e}}\,;\,+\infty[$, on a vu que $h(x)>1$, donc $h(x)>0$.

   En conclusion, $h(x)$ est strictement négatif sur $]0\,;\,\alpha[$, nul en $\alpha$ et strictement positif sur $]\alpha\,;\,+\infty[$.

**Partie II**

1. Pour tout réel $x>0$, on regroupe les termes :

   $$\begin{array}{rcl}f_1(x)-f_2(x)&=&(x-1)-(x-2)\\
   \;\\
   &&-\,\dfrac{\ln(x)}{x^2}+\dfrac{2\ln(x)}{x^2}\\
   \;\\
   &=&1+\dfrac{\ln(x)}{x^2}\\
   \;\\
   &=&h(x).\end{array}$$
2. La position relative des deux courbes est donnée par le signe de $f_1(x)-f_2(x)$, c'est-à-dire de $h(x)$. D'après la question **5** de la partie I :

   - sur $]0\,;\,\alpha[$, $h(x)<0$, donc $\mathcal{C}_1$ est en dessous de $\mathcal{C}_2$ ;
   - sur $]\alpha\,;\,+\infty[$, $h(x)>0$, donc $\mathcal{C}_1$ est au-dessus de $\mathcal{C}_2$ ;
   - $h(x)=0$ seulement pour $x=\alpha$, donc les courbes se coupent en un unique point, d'abscisse $\alpha$.

   **Ordonnée du point d'intersection.** C'est $f_1(\alpha)$. Comme $h(\alpha)=0$, on a $\dfrac{\ln(\alpha)}{\alpha^2}=-1$. Donc :

   $$f_1(\alpha)=\alpha-1-(-1)=\alpha.$$

   L'unique point d'intersection de $\mathcal{C}_1$ et $\mathcal{C}_2$ a bien pour coordonnées $(\alpha\,;\,\alpha)$.
