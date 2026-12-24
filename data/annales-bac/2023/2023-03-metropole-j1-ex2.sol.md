1. On a $\lim\limits_{x\to0}x^2=0$ et $\lim\limits_{x\to0}\ln(x)=-\infty$, donc $\lim\limits_{x\to0}\left(-8\ln(x)\right)=+\infty$. Par somme :

   $$\lim\limits_{x\to0}f(x)=+\infty.$$
2. Par croissances comparées, $\lim\limits_{x\to+\infty}\dfrac{\ln(x)}{x^2}=0$, donc :

   $$\lim\limits_{x\to+\infty}\left(1-8\dfrac{\ln(x)}{x^2}\right)=1$$

   De plus, $\lim\limits_{x\to+\infty}x^2=+\infty$. Par produit :

   $$\lim\limits_{x\to+\infty}f(x)=+\infty.$$
3. Pour tout réel $x>0$ :

   $$f'(x)=2x-\dfrac{8}{x}=\dfrac{2x^2-8}{x}=\dfrac{2\left(x^2-4\right)}{x}.$$
4. Pour tout $x>0$, $f'(x)=\dfrac{2(x-2)(x+2)}{x}$. Les nombres $2$, $x+2$ et $x$ sont strictement positifs, donc $f'(x)$ a le signe de $x-2$ : négatif sur $]0\,;\,2[$, nul en $2$, positif sur $]2\,;\,+\infty[$.

   ```variation
   variable: x
   domain: ]0, 2, +inf

   sign: f'(x)
     0: ||
     0,2: -
     2: z
     2,+inf: +

   variation: f(x)
     0: ||, right, +inf, top
     2: f(2), bottom
     +inf: +inf, top
   ```

   La fonction $f$ est donc décroissante sur $]0\,;\,2]$ et croissante sur $[2\,;\,+\infty[$. Elle atteint son minimum en $2$, et ce minimum vaut :

   $$f(2)=2^2-8\ln(2)=4-8\ln(2).$$
5. À la calculatrice, $f(2)=4-8\ln(2)\approx-1{,}5$, donc $f(2)<0$.

   Sur l'intervalle $]0\,;\,2]$ :

   - $f$ est continue, car elle est dérivable ;
   - $f$ est strictement décroissante ;
   - $\lim\limits_{x\to0}f(x)=+\infty$ et $f(2)<0$, donc $0$ est compris entre $f(2)$ et la limite de $f$ en $0$.

   D'après le corollaire du théorème des valeurs intermédiaires, l'équation $f(x)=0$ admet une unique solution $\alpha$ dans $]0\,;\,2]$.
6. Comme $f(2)\neq0$, on a $\alpha<2<\beta$. On utilise les variations de $f$ :

   - $f$ est strictement décroissante sur $]0\,;\,2]$ et $f(\alpha)=0$, donc $f$ est positive sur $]0\,;\,\alpha[$ et négative sur $]\alpha\,;\,2]$ ;
   - $f$ est strictement croissante sur $[2\,;\,+\infty[$ et $f(\beta)=0$, donc $f$ est négative sur $[2\,;\,\beta[$ et positive sur $]\beta\,;\,+\infty[$.

   En résumé, $f$ est positive sur $]0\,;\,\alpha[$ et sur $]\beta\,;\,+\infty[$, négative sur $]\alpha\,;\,\beta[$, et s'annule en $\alpha$ et en $\beta$.
7. Pour tout $x>0$, $g_k(x)=f(x)+k$. Le minimum de $f$ sur $]0\,;\,+\infty[$ est $f(2)=4-8\ln(2)$, atteint en $2$. Le minimum de $g_k$ est donc $4-8\ln(2)+k$, atteint aussi en $2$.

   La fonction $g_k$ est positive sur $]0\,;\,+\infty[$ si et seulement si son minimum est positif ou nul :

   $$4-8\ln(2)+k\geqslant0\iff k\geqslant8\ln(2)-4$$

   La plus petite valeur de $k$ est donc $8\ln(2)-4$, soit environ $1{,}55$.
