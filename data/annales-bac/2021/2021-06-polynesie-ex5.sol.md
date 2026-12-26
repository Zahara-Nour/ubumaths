**Partie 1**

1.
   1. La fonction $f$ est dérivable sur $[1\,;\,4]$ comme somme de fonctions dérivables. Pour tout $x$ de $[1\,;\,4]$ :

      $$f'(x)=-30+35\times\dfrac{1}{x}=\dfrac{35-30x}{x}.$$
   2. Sur $[1\,;\,4]$, le dénominateur $x$ est strictement positif, donc $f'(x)$ a le signe de $35-30x$. Or $35-30x>0$ équivaut à $x<\tfrac{35}{30}$, c'est-à-dire $x<\tfrac{7}{6}$.

      ```variation
      variable: x
      domain: 1, \tfrac{7}{6}, 4

      sign: f'(x)
        1,\tfrac{7}{6}: +
        \tfrac{7}{6}: z
        \tfrac{7}{6},4: -
      ```
   3. La fonction $f$ est donc strictement croissante sur $\left[1\,;\,\tfrac{7}{6}\right]$ et strictement décroissante sur $\left[\tfrac{7}{6}\,;\,4\right]$.
2. On calcule d'abord trois valeurs :

   $$\begin{array}{l}f(1)=-30+50+35\ln1=20\\
   \;\\
   f\left(\tfrac{7}{6}\right)=15+35\ln\left(\tfrac{7}{6}\right)\approx20{,}4\\
   \;\\
   f(4)=-70+35\ln4\approx-21{,}5\end{array}$$

   **Sur l'intervalle** $\left[1\,;\,\tfrac{7}{6}\right]$ : $f$ est croissante, donc $f(x)\geqslant f(1)=20$. L'équation $f(x)=0$ n'a pas de solution.

   **Sur l'intervalle** $\left[\tfrac{7}{6}\,;\,4\right]$ : $f$ est continue, car elle est dérivable, et strictement décroissante. De plus, $0$ est compris entre $f(4)$ et $f\left(\tfrac{7}{6}\right)$. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $f(x)=0$ a une unique solution dans cet intervalle.

   L'équation $f(x)=0$ admet donc une unique solution $\alpha$ sur $[1\,;\,4]$.

   À la calculatrice, $f(2{,}914)\approx0{,}013>0$ et $f(2{,}915)\approx-0{,}005<0$, donc $2{,}914<\alpha<2{,}915$. Une valeur approchée de $\alpha$ à $10^{-3}$ près est $2{,}915$.
3. D'après la question précédente, $f(x)\geqslant20>0$ sur $\left[1\,;\,\tfrac{7}{6}\right]$. Sur $\left[\tfrac{7}{6}\,;\,4\right]$, $f$ est strictement décroissante et s'annule en $\alpha$ : elle est strictement positive avant $\alpha$ et strictement négative après.

   ```variation
   variable: x
   domain: 1, \alpha, 4

   sign: f(x)
     1,\alpha: +
     \alpha: z
     \alpha,4: -
   ```

**Partie 2**

1. $2\,500$ litres correspondent à $x=2{,}5$. On calcule :

   $$\begin{array}{rcl}B(2{,}5)&=&-15\times2{,}5^2+15\times2{,}5\\
   &&{}+35\times2{,}5\times\ln(2{,}5)\\
   &=&-56{,}25+87{,}5\ln(2{,}5)\end{array}$$

   À la calculatrice, $B(2{,}5)\approx23{,}925$. Ce résultat est en milliers d'euros : le bénéfice est d'environ $23\,925$ euros.
2. La fonction $B$ est dérivable sur $[1\,;\,4]$ comme somme et produit de fonctions dérivables. La dérivée de $x\mapsto x\ln x$ est donnée par $1\times\ln x+x\times\dfrac{1}{x}=\ln x+1$. Pour tout $x$ de $[1\,;\,4]$ :

   $$\begin{array}{rcl}B'(x)&=&-30x+15+35(\ln x+1)\\
   &=&-30x+50+35\ln x\\
   &=&f(x).\end{array}$$
3.
   1. La dérivée de $B$ est $f$, dont le signe est connu depuis la partie 1 : $f(x)>0$ sur $[1\,;\,\alpha[$ et $f(x)<0$ sur $]\alpha\,;\,4]$. La fonction $B$ est donc croissante sur $[1\,;\,\alpha]$ et décroissante sur $[\alpha\,;\,4]$.
   2. D'après ces variations, $B$ admet un maximum sur $[1\,;\,4]$, atteint en $\alpha$. Or $\alpha\approx2{,}915$ et $x$ est exprimé en milliers de litres.

      L'entreprise doit donc vendre environ $2\,915$ litres de jus de fruits pour réaliser un bénéfice maximal.
