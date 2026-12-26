1. **Limite en $0$.** On écrit $f(x)=\dfrac{1}{x^2}\times\ln(x)+1$. Quand $x$ tend vers $0$ par valeurs positives, $\dfrac{1}{x^2}$ tend vers $+\infty$ et $\ln(x)$ tend vers $-\infty$. Par produit, puis par somme :

   $$\lim\limits_{x\to0}f(x)=-\infty.$$

   **Limite en $+\infty$.** Par croissances comparées, $\lim\limits_{x\to+\infty}\dfrac{\ln(x)}{x^2}=0$, donc :

   $$\lim\limits_{x\to+\infty}f(x)=1.$$

   **Asymptotes.** La courbe $\mathcal{C}_f$ admet deux asymptotes : la droite verticale d'équation $x=0$, et la droite horizontale d'équation $y=1$ en $+\infty$.
2. On dérive un quotient. Pour tout réel $x>0$ :

   $$f'(x)=\dfrac{\frac{1}{x}\times x^2-\ln(x)\times2x}{\left(x^2\right)^2}$$

   c'est-à-dire :

   $$f'(x)=\dfrac{x-2x\ln(x)}{x^4}$$

   On simplifie par $x$, qui n'est pas nul :

   $$f'(x)=\dfrac{1-2\ln(x)}{x^3}.$$
3. Pour $x>0$, on a $x^3>0$, donc $f'(x)$ a le signe de $1-2\ln(x)$. On résout :

   $$\begin{array}{rcl}1-2\ln(x)>0&\iff&\ln(x)<\dfrac{1}{2}\\
   &\iff&x<\mathrm{e}^{\frac{1}{2}}\end{array}$$

   On note $x_0=\mathrm{e}^{\frac{1}{2}}=\sqrt{\mathrm{e}}$. Comme $\ln(x_0)=\dfrac{1}{2}$ et $x_0^2=\mathrm{e}$ :

   $$f(x_0)=\dfrac{1}{2}\times\dfrac{1}{\mathrm{e}}+1=1+\dfrac{1}{2\mathrm{e}}$$

   ```variation
   variable: x
   domain: 0, x_0, +inf

   sign: f'(x)
     0: ||
     0,x_0: +
     x_0: z
     x_0,+inf: -

   variation: f(x)
     0: ||, right, -inf, bottom
     x_0: f(x_0), top
     +inf: 1, bottom
   ```

   La fonction $f$ est strictement croissante sur $]0\,;\,x_0]$ et strictement décroissante sur $[x_0\,;\,+\infty[$.
4.
   1. On étudie l'équation séparément sur deux intervalles.

      **Sur $]0\,;\,x_0]$.** La fonction $f$ est dérivable, donc continue, et strictement croissante. De plus, $\lim\limits_{x\to0}f(x)=-\infty$ et $f(x_0)=1+\dfrac{1}{2\mathrm{e}}>0$. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $f(x)=0$ admet une unique solution $\alpha$ dans cet intervalle.

      **Sur $[x_0\,;\,+\infty[$.** Si $x\geqslant x_0$, alors $\ln(x)\geqslant\dfrac{1}{2}>0$, donc $f(x)>1$. L'équation $f(x)=0$ n'a pas de solution dans cet intervalle.

      L'équation $f(x)=0$ possède donc une unique solution $\alpha$ sur $]0\,;\,+\infty[$.
   2. À la calculatrice, $f(0{,}65)\approx-0{,}020$ et $f(0{,}66)\approx0{,}046$. La fonction $f$ est croissante sur $]0\,;\,x_0]$ et change de signe entre ces deux valeurs, donc :

      $$0{,}65<\alpha<0{,}66.$$
   3. Sur $]0\,;\,x_0]$, $f$ est strictement croissante et s'annule en $\alpha$ : elle est négative avant $\alpha$ et positive après. Sur $[x_0\,;\,+\infty[$, on a vu que $f(x)>1$.

      Donc $f(x)<0$ sur $]0\,;\,\alpha[$, $f(\alpha)=0$ et $f(x)>0$ sur $]\alpha\,;\,+\infty[$.
5.
   1. Le repère est orthonormé, le point $O$ en est l'origine et $M$ a pour coordonnées $\left(x\,;\,\ln(x)\right)$. Donc :

      $$OM^2=x^2+\left(\ln(x)\right)^2.$$
   2. On note $h(x)=x^2+\left(\ln(x)\right)^2$ pour $x>0$. La fonction $h$ est dérivable sur $]0\,;\,+\infty[$. La dérivée de $u^2$ est $2u'u$, donc :

      $$h'(x)=2x+2\times\dfrac{1}{x}\times\ln(x)$$

      On met $2x$ en facteur :

      $$h'(x)=2x\left(1+\dfrac{\ln(x)}{x^2}\right)=2x\,f(x)$$

      Comme $2x>0$, $h'(x)$ a le même signe que $f(x)$. D'après la question 4. c), $h'(x)$ est négatif sur $]0\,;\,\alpha[$, nul en $\alpha$, puis positif sur $]\alpha\,;\,+\infty[$.

      La fonction $h$ est donc décroissante sur $]0\,;\,\alpha]$ et croissante sur $[\alpha\,;\,+\infty[$ : la quantité $OM^2$ admet un minimum en $\alpha$.
   3. Une distance est positive et la fonction racine carrée est croissante : $OM$ est minimale en même temps que $OM^2$, donc pour $x=\alpha$. Ainsi :

      $$d=\sqrt{\alpha^2+\left(\ln(\alpha)\right)^2}$$

      Or $f(\alpha)=0$, donc $\dfrac{\ln(\alpha)}{\alpha^2}=-1$, c'est-à-dire $\ln(\alpha)=-\alpha^2$. On remplace :

      $$d=\sqrt{\alpha^2+\alpha^4}=\sqrt{\alpha^2\left(1+\alpha^2\right)}$$

      Comme $\alpha>0$, on a $\sqrt{\alpha^2}=\alpha$. Donc :

      $$d=\alpha\sqrt{1+\alpha^2}.$$
