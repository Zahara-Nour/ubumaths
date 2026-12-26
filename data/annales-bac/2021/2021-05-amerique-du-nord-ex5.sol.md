1. Le point $A(1\,;\,4)$ appartient à la courbe $\mathcal{C}_f$, donc $f(1)=4.$

   La tangente à $\mathcal{C}_f$ au point $A$, d'abscisse $1$, est horizontale : son coefficient directeur est nul, donc $f'(1)=0.$
2. La fonction $f$ est un quotient de fonctions dérivables sur $]0\,;\,+\infty[$, et $x$ ne s'annule pas. On pose $u(x)=a+b\ln x$ et $v(x)=x.$ Alors $u'(x)=\dfrac{b}{x}$ et $v'(x)=1.$

   Pour tout réel $x>0$, la formule $\left(\dfrac{u}{v}\right)'=\dfrac{u'v-uv'}{v^2}$ donne :

   $$f'(x)=\dfrac{\tfrac{b}{x}\times x-(a+b\ln x)}{x^2}$$

   c'est-à-dire

   $$f'(x)=\dfrac{b-a-b\ln x}{x^2}.$$
3. Comme $\ln1=0$, l'expression de $f(x)$ donne $f(1)=a.$ Or $f(1)=4$, donc $a=4.$

   De même, l'expression de la question 2 donne $f'(1)=b-a.$ Or $f'(1)=0$, donc $b=a=4.$

   Donc $a=4$ et $b=4.$
4. **Limite en $0$.** On écrit $f(x)=\dfrac{1}{x}\times(4+4\ln x).$

   On sait que $\lim\limits_{x\to0}\ln x=-\infty$, donc $\lim\limits_{x\to0}(4+4\ln x)=-\infty.$ De plus, $\lim\limits_{x\to0}\dfrac{1}{x}=+\infty$, car $x>0.$ Par produit :

   $$\lim\limits_{x\to0}f(x)=-\infty.$$

   **Limite en $+\infty$.** On écrit $f(x)=\dfrac{4}{x}+4\times\dfrac{\ln x}{x}.$

   On sait que $\lim\limits_{x\to+\infty}\dfrac{4}{x}=0.$

   Par croissances comparées, $\lim\limits_{x\to+\infty}\dfrac{\ln x}{x}=0.$ Par somme :

   $$\lim\limits_{x\to+\infty}f(x)=0.$$
5. On remplace $a$ et $b$ par $4$ dans l'expression de la question 2. Pour tout réel $x>0$ :

   $$f'(x)=\dfrac{-4\ln x}{x^2}$$

   Comme $x^2>0$, $f'(x)$ a le signe de $-4\ln x.$ Or $\ln x<0$ si $0<x<1$, $\ln1=0$ et $\ln x>0$ si $x>1.$ Donc $f'(x)$ est positif avant $1$ et négatif après.

   ```variation
   variable: x
   domain: ]0, 1, +inf

   sign: f'(x)
     0: ||
     0,1: +
     1: z
     1,+inf: -

   variation: f(x)
     0: ||, right, -inf, bottom
     1: 4, top
     +inf: 0, bottom
   ```

   La fonction $f$ est croissante sur $]0\,;\,1]$ et décroissante sur $[1\,;\,+\infty[.$
6. La fonction $f'$ est un quotient de fonctions dérivables sur $]0\,;\,+\infty[.$ On pose $u(x)=-4\ln x$ et $v(x)=x^2.$ Alors $u'(x)=-\dfrac{4}{x}$ et $v'(x)=2x.$

   Pour tout réel $x>0$ :

   $$\begin{array}{rcl}u'(x)\,v(x)&=&-4x\\
   u(x)\,v'(x)&=&-8x\ln x\end{array}$$

   Donc :

   $$f''(x)=\dfrac{-4x+8x\ln x}{x^4}=\dfrac{x(-4+8\ln x)}{x^4}$$

   En simplifiant par $x$, on obtient bien :

   $$f''(x)=\dfrac{-4+8\ln x}{x^3}.$$
7. Les points d'inflexion correspondent aux changements de signe de $f''.$ Pour $x>0$, on a $x^3>0$, donc $f''(x)$ a le signe de $-4+8\ln x.$ Or, par croissance de la fonction exponentielle :

   $$\begin{array}{rcl}-4+8\ln x>0&\iff&\ln x>\dfrac{1}{2}\\
   &\iff&x>\mathrm{e}^{1/2}\end{array}$$

   et $\mathrm{e}^{1/2}=\sqrt{\mathrm{e}}.$ De même, $f''(x)<0$ équivaut à $0<x<\sqrt{\mathrm{e}}.$

   Ainsi, $f''$ s'annule en changeant de signe une seule fois, en $\sqrt{\mathrm{e}}$ : la courbe $\mathcal{C}_f$ possède un unique point d'inflexion $B$, d'abscisse $\sqrt{\mathrm{e}}.$

   Comme $\ln\left(\sqrt{\mathrm{e}}\right)=\dfrac{1}{2}$, son ordonnée est :

   $$f\left(\sqrt{\mathrm{e}}\right)=\dfrac{4+4\times\tfrac{1}{2}}{\sqrt{\mathrm{e}}}=\dfrac{6}{\sqrt{\mathrm{e}}}$$

   Le point d'inflexion est $B\left(\sqrt{\mathrm{e}}\,;\,\dfrac{6}{\sqrt{\mathrm{e}}}\right)$, soit environ $(1{,}65\,;\,3{,}64).$
