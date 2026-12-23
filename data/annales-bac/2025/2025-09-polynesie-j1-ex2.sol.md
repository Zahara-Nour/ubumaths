**Partie A. Modèle 1**

1. L'équation $(E_1)$ est de la forme $y'=ay+b$, avec $a=0{,}05$ et $b=-0{,}5$.

   **Solution constante.** Une fonction constante égale à $c$ est solution si $0=0{,}05c-0{,}5$, c'est-à-dire $c=\dfrac{0{,}5}{0{,}05}=10$.

   **Toutes les solutions.** Ce sont les fonctions $x\mapsto K\,\mathrm{e}^{0{,}05x}+10$, où $K$ est un réel.

   **Condition initiale.** $y(0)=50$ donne $K\,\mathrm{e}^0+10=50$, donc $K=40$.

   La solution cherchée est la fonction définie sur $[0\,;\,+\infty[$ par :

   $$y(x)=40\,\mathrm{e}^{0{,}05x}+10.$$
2. Les années 2000, 2005, 2010 et 2015 correspondent à $x=0$, $x=5$, $x=10$ et $x=15$. À la calculatrice, en arrondissant à l'unité :

   | Année | Recensement | Modèle 1 |
   | :---: | :---: | :---: |
   | 2000 | 50 | 50 |
   | 2005 | 64 | 61 |
   | 2010 | 80 | 76 |
   | 2015 | 100 | 95 |

   Le modèle donne la bonne valeur en 2000, puis des valeurs un peu trop petites. L'écart grandit, mais il reste d'environ $5\,\%$ : le modèle 1 est proche des données, en les sous-estimant légèrement.

**Partie B. Modèle 2**

1. On calcule d'abord $f(0)$. Comme $\mathrm{e}^0=1$ :

   $$f(0)=\dfrac{800}{1+15}=\dfrac{800}{16}=50.$$

   Soit $x$ un réel. Comme $0{,}001\,25\times800=1$, on a :

   $$1-0{,}001\,25f(x)=1-\dfrac{1}{1+15\,\mathrm{e}^{-0{,}05x}}$$

   On réduit au même dénominateur :

   $$1-0{,}001\,25f(x)=\dfrac{15\,\mathrm{e}^{-0{,}05x}}{1+15\,\mathrm{e}^{-0{,}05x}}$$

   D'autre part, $0{,}05\times800=40$, donc :

   $$0{,}05f(x)=\dfrac{40}{1+15\,\mathrm{e}^{-0{,}05x}}$$

   On multiplie ces deux résultats. Comme $40\times15=600$, le produit $0{,}05f(x)(1-0{,}001\,25f(x))$ est égal à :

   $$\dfrac{600\,\mathrm{e}^{-0{,}05x}}{\left(1+15\,\mathrm{e}^{-0{,}05x}\right)^2}$$

   C'est l'expression de $f'(x)$ donnée en ligne 2 par le logiciel. Donc, pour tout réel $x$ :

   $$f'(x)=0{,}05f(x)(1-0{,}001\,25f(x)).$$
2. L'année 2050 correspond à $x=50$. À la calculatrice :

   $$f(50)=\dfrac{800}{1+15\,\mathrm{e}^{-2{,}5}}\approx359.$$

   Avec ce modèle, la population compterait environ 359 individus en 2050.
3. Comme $\lim\limits_{x\to+\infty}(-0{,}05x)=-\infty$, on a par composition $\lim\limits_{x\to+\infty}\mathrm{e}^{-0{,}05x}=0$. Le dénominateur $1+15\,\mathrm{e}^{-0{,}05x}$ tend donc vers $1$. Par quotient :

   $$\lim\limits_{x\to+\infty}f(x)=800.$$

   La courbe $C$ admet la droite d'équation $y=800$ pour asymptote horizontale en $+\infty$.

   **Interprétation :** selon ce modèle, à très long terme, la population se rapproche de 800 individus.
4. D'après la ligne 2 du logiciel, pour tout $x$ de $[0\,;\,+\infty[$ :

   $$f'(x)=\dfrac{600\,\mathrm{e}^{-0{,}05x}}{\left(1+15\,\mathrm{e}^{-0{,}05x}\right)^2}$$

   Une exponentielle est strictement positive, donc le numérateur et le dénominateur sont strictement positifs. Ainsi $f'(x)>0$ : la fonction $f$ est strictement croissante sur $[0\,;\,+\infty[$.
5. On résout l'inéquation. La fonction $\ln$ est strictement croissante sur $]0\,;\,+\infty[$, donc :

   $$\begin{array}{rcl}15\,\mathrm{e}^{-0{,}05x}-1\geqslant0&\iff&\mathrm{e}^{-0{,}05x}\geqslant\dfrac{1}{15}\\
   &\iff&-0{,}05x\geqslant\ln\left(\dfrac{1}{15}\right)\\
   &\iff&-0{,}05x\geqslant-\ln(15)\\
   &\iff&x\leqslant\dfrac{\ln(15)}{0{,}05}\end{array}$$

   Le sens change à la dernière ligne, car on divise par $-0{,}05$, qui est négatif.

   Comme $\dfrac{1}{0{,}05}=20$, on obtient $x\leqslant20\ln(15)$, le résultat affiché par le logiciel.
6.
   1. D'après la ligne 3 du logiciel, $f''(x)$ est le produit d'un quotient strictement positif et de $15\,\mathrm{e}^{-0{,}05x}-1$. Donc $f''(x)$ a le signe de $15\,\mathrm{e}^{-0{,}05x}-1$.

      D'après la question 5, $f''(x)\geqslant0$ équivaut à $x\leqslant20\ln(15)$. On note $x_0=20\ln(15)$.

      ```variation
      variable: x
      domain: 0, x_0, +inf

      sign: f''(x)
        0,x_0: +
        x_0: z
        x_0,+inf: -
      ```

      La fonction $f$ est convexe sur $[0\,;\,20\ln(15)]$ et concave sur $[20\ln(15)\,;\,+\infty[$.

      La dérivée seconde s'annule en changeant de signe une seule fois, en $x_0$ : la courbe $C$ a un unique point d'inflexion, d'abscisse $x_0$.

      Son ordonnée est $f(x_0)$. Comme $15\,\mathrm{e}^{-0{,}05x_0}-1=0$, le nombre $15\,\mathrm{e}^{-0{,}05x_0}$ vaut $1$. On a donc :

      $$f(x_0)=\dfrac{800}{1+1}=400$$

      Le point d'inflexion a pour coordonnées $(20\ln(15)\,;\,400)$.
   2. La vitesse de croissance est modélisée par $f'$, dont la dérivée est $f''$. D'après le signe de $f''$, la fonction $f'$ est croissante sur $[0\,;\,20\ln(15)]$, puis décroissante sur $[20\ln(15)\,;\,+\infty[$.

      À la calculatrice, $20\ln(15)\approx54{,}2$. La vitesse de croissance augmente donc pendant un peu plus de 54 ans à partir de 2000, puis elle diminue : **la direction a raison**.
