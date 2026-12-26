1. D'après le graphique, on conjecture que :
   - la fonction $f$ est croissante sur $]2\,;\,+\infty[$ ;
   - sa limite en $2$ est $-\infty$ et sa limite en $+\infty$ est $+\infty$ ;
   - la droite d'équation $x=2$ est une asymptote verticale à $\mathcal{C}_f$.
2. Soit $x>2$. Un produit est nul lorsque l'un de ses facteurs est nul. Or $x$ n'est pas nul, donc $f(x)=0$ équivaut à $\ln(x-2)=0$, c'est-à-dire $x-2=1$, soit $x=3$.

   L'équation $f(x)=0$ a une seule solution : $3$.
3. Quand $x$ tend vers $2$ par valeurs supérieures, $x-2$ tend vers $0$ par valeurs positives. Or $\lim\limits_{\begin{array}{c}X\to0\\X>0\end{array}}\ln X=-\infty$. Donc, par composition :

   $$\lim\limits_{\begin{array}{c}x\to2\\x>2\end{array}}\ln(x-2)=-\infty$$

   De plus, $\lim\limits_{x\to2}x=2$, qui est strictement positif. Par produit :

   $$\lim\limits_{\begin{array}{c}x\to2\\x>2\end{array}}f(x)=-\infty.$$

   Ce résultat confirme la conjecture sur la limite en $2$. La droite d'équation $x=2$ est bien une asymptote verticale à $\mathcal{C}_f$.
4. La fonction $x\mapsto\ln(x-2)$ est dérivable sur $]2\,;\,+\infty[$, car $x-2>0$. Sa dérivée est $x\mapsto\dfrac{1}{x-2}$. On dérive un produit. Pour tout $x>2$ :

   $$f'(x)=1\times\ln(x-2)+x\times\dfrac{1}{x-2}$$

   Donc $f'(x)=\ln(x-2)+\dfrac{x}{x-2}$.
5.
   1. La dérivée de $x\mapsto\dfrac{x}{x-2}$ est celle d'un quotient :

      $$\dfrac{1\times(x-2)-x\times1}{(x-2)^2}=\dfrac{-2}{(x-2)^2}$$

      Pour tout $x>2$, on a donc :

      $$g'(x)=\dfrac{1}{x-2}-\dfrac{2}{(x-2)^2}$$

      On réduit au même dénominateur :

      $$g'(x)=\dfrac{(x-2)-2}{(x-2)^2}=\dfrac{x-4}{(x-2)^2}.$$
   2. Pour tout $x>2$, $(x-2)^2>0$. Donc $g'(x)$ a le signe de $x-4$ : négatif sur $]2\,;\,4[$, nul en $4$, positif sur $]4\,;\,+\infty[$.

      De plus, $g(4)=\ln2+\dfrac{4}{2}=2+\ln2$.

      ```variation
      variable: x
      domain: ]2, 4, +inf

      sign: g'(x)
        2: ||
        2,4: -
        4: z
        4,+inf: +

      variation: g(x)
        2: ||, right, +inf, top
        4: 2+\ln2, bottom
        +inf: +inf, top
      ```
   3. D'après le tableau, $g$ admet un minimum en $4$, égal à $2+\ln2$. Pour tout $x>2$, on a donc $g(x)\geqslant2+\ln2$. Comme $\ln2>0$, on en déduit $g(x)>0$.
   4. Pour tout $x>2$, $f'(x)=g(x)>0$. La fonction $f$ est donc strictement croissante sur $]2\,;\,+\infty[$, comme on l'avait conjecturé.
6. On a $f''(x)=g'(x)$, dont le signe est connu depuis la question 5.b :
   - sur $]2\,;\,4]$, $f''(x)\leqslant0$ : $f$ est concave ;
   - sur $[4\,;\,+\infty[$, $f''(x)\geqslant0$ : $f$ est convexe.

   La dérivée seconde s'annule en changeant de signe en $4$ : $\mathcal{C}_f$ admet un point d'inflexion d'abscisse $4$. Son ordonnée est $f(4)=4\ln2$.

   Le point d'inflexion a pour coordonnées $(4\,;\,4\ln2)$.
7. Le coefficient directeur de la tangente au point d'abscisse $x$ est $f'(x)=g(x)$. On cherche donc le nombre de solutions de l'équation $g(x)=3$.

   La fonction $g$ est continue sur $]2\,;\,+\infty[$, car elle est dérivable. De plus, son minimum est $2+\ln2\approx2{,}69$, donc $g(4)<3$.

   **Sur $]2\,;\,4]$.** La fonction $g$ est continue et strictement décroissante, sa limite en $2$ est $+\infty$ et $g(4)<3$. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $g(x)=3$ a une unique solution.

   **Sur $[4\,;\,+\infty[$.** La fonction $g$ est continue et strictement croissante, $g(4)<3$ et sa limite en $+\infty$ est $+\infty$. De même, l'équation $g(x)=3$ a une unique solution.

   Aucune des deux solutions n'est $4$. Il existe donc **deux valeurs de $x$** pour lesquelles la tangente a un coefficient directeur égal à $3$.

   *Vérification :* $g(3)=\ln1+\dfrac{3}{1}=3$, donc l'une des deux valeurs est $3$. À la calculatrice, l'autre est environ $6{,}92$.
