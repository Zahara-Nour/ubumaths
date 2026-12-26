**Partie A**

1. **Limite en $0$.** Par croissances comparées, $\lim\limits_{x\to0}x^2\ln(x)=0$. De plus, $\lim\limits_{x\to0}x^2=0$. Par somme, $\lim\limits_{x\to0}f(x)=1.$

   **Limite en $+\infty$.** Pour tout $x>0$, $f(x)=1+x^2\left(1-2\ln(x)\right)$. Comme $\lim\limits_{x\to+\infty}\ln(x)=+\infty$, on a :

   $$\lim\limits_{x\to+\infty}\left(1-2\ln(x)\right)=-\infty$$

   Or $\lim\limits_{x\to+\infty}x^2=+\infty$. Par produit, puis par somme avec $1$, $\lim\limits_{x\to+\infty}f(x)=-\infty.$
2. On dérive $x\mapsto2x^2\ln(x)$ comme un produit. Pour tout $x>0$ :

   $$\begin{array}{rcl}f'(x)&=&2x-\left(4x\ln(x)+2x^2\times\dfrac{1}{x}\right)\\
   &=&2x-4x\ln(x)-2x\\
   &=&-4x\ln(x).\end{array}$$
3. Pour $x>0$, le facteur $-4x$ est strictement négatif : $f'(x)$ a le signe contraire de $\ln(x)$. Or $\ln(x)<0$ sur $]0\,;\,1[$, $\ln(1)=0$ et $\ln(x)>0$ sur $]1\,;\,+\infty[$. De plus, $f(1)=1+1-0=2.$

   ```variation
   variable: x
   domain: ]0, 1, +inf

   sign: f'(x)
     0: ||
     0,1: +
     1: z
     1,+inf: -

   variation: f(x)
     0: ||, right, 1, bottom
     1: 2, top
     +inf: -inf, bottom
   ```

   La fonction $f$ est strictement croissante sur $]0\,;\,1]$ et strictement décroissante sur $[1\,;\,+\infty[.$
4. La fonction $f$ est continue, car dérivable, et strictement décroissante sur $[1\,;\,+\infty[$. De plus, $f(1)=2>0$ et $\lim\limits_{x\to+\infty}f(x)=-\infty$. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $f(x)=0$ admet une unique solution $\alpha$ dans $[1\,;\,+\infty[.$

   On calcule ensuite, avec $\ln(\mathrm{e})=1$ :

   $$f(\mathrm{e})=1+\mathrm{e}^2-2\mathrm{e}^2=1-\mathrm{e}^2<0$$

   Donc $f(\mathrm{e})<f(\alpha)<f(1)$. Comme $f$ est strictement décroissante sur $[1\,;\,+\infty[$, on en déduit $1<\alpha<\mathrm{e}$ : on a bien $\alpha\in[1\,;\,\mathrm{e}].$
5. On procède par élimination.

   **Propositions C et D.** Au départ, `a` vaut $1$ et `b` vaut $2{,}7$. À chaque étape, l'une des deux bornes est remplacée par le milieu de l'intervalle : les valeurs de `a` et de `b` restent donc entre $1$ et $2{,}7$. Or $2{,}75$ et $2{,}85$ dépassent $2{,}7$. On élimine C et D.

   **Proposition A.** Avec $p=1$, la boucle s'arrête seulement lorsque $b-a\leqslant10^{-1}$. Or $1{,}903-1{,}75=0{,}153$, qui est plus grand que $0{,}1$ : la boucle aurait continué. On élimine A.

   Il reste la **proposition B** : `(1.85, 1.9031250000000002)`.

   *Vérification :* $1{,}903-1{,}85=0{,}053$ est bien inférieur à $0{,}1$. À la calculatrice, $f(1{,}85)\approx0{,}21$ et $f(1{,}903)\approx-0{,}04$ : le nombre $\alpha$ est bien compris entre ces deux valeurs.

**Partie B**

1. On dérive un quotient. Pour tout $x>0$ :

   $$g'(x)=\dfrac{\dfrac{1}{x}\left(1+x^2\right)-2x\ln(x)}{\left(1+x^2\right)^2}$$

   On multiplie le numérateur et le dénominateur par $x$ :

   $$g'(x)=\dfrac{1+x^2-2x^2\ln(x)}{x\left(1+x^2\right)^2}$$

   On reconnait $f(x)$ au numérateur, donc :

   $$g'(x)=\dfrac{f(x)}{x\left(1+x^2\right)^2}.$$
2. Pour $x>0$, le dénominateur $x\left(1+x^2\right)^2$ est strictement positif : $g'(x)$ a le signe de $f(x)$. On utilise la partie A.

   - Sur $]0\,;\,1]$, $f$ est continue, ne s'annule pas et $f(1)=2>0$. Elle garde donc un signe constant : $f(x)>0.$
   - Sur $[1\,;\,+\infty[$, $f$ est strictement décroissante et $f(\alpha)=0$. Donc $f(x)>0$ si $1\leqslant x<\alpha$, et $f(x)<0$ si $x>\alpha.$

   Ainsi $g'(x)>0$ sur $]0\,;\,\alpha[$ et $g'(x)<0$ sur $]\alpha\,;\,+\infty[$. La fonction $g$ est croissante sur $]0\,;\,\alpha]$, puis décroissante sur $[\alpha\,;\,+\infty[$ : elle admet un maximum en $x=\alpha.$
3. **Équation de $T_1$.** On a $g(1)=\dfrac{\ln(1)}{2}=0$ et $g'(1)=\dfrac{f(1)}{1\times2^2}=\dfrac{2}{4}=\dfrac{1}{2}$. La tangente $T_1$ a donc pour équation :

   $$y=\dfrac{1}{2}(x-1)$$

   **Équation de $T_{\alpha}$.** Comme $f(\alpha)=0$, on a $g'(\alpha)=0$ : la tangente $T_{\alpha}$ est horizontale. Elle a pour équation $y=g(\alpha)$, c'est-à-dire :

   $$y=\dfrac{1}{2\alpha^2}$$

   **Intersection.** L'ordonnée du point commun est $\dfrac{1}{2\alpha^2}$. Son abscisse vérifie :

   $$\dfrac{1}{2}(x-1)=\dfrac{1}{2\alpha^2}$$

   On multiplie par $2$ et on obtient $x-1=\dfrac{1}{\alpha^2}$. Les droites $T_1$ et $T_{\alpha}$ se coupent donc au point de coordonnées :

   $$\left(1+\dfrac{1}{\alpha^2}\,;\,\dfrac{1}{2\alpha^2}\right).$$
