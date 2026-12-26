*Aucune justification n'était demandée. Voici comment trouver chaque réponse.*

1. **Réponse d) : la suite $(u_n)$ converge.**

   Pour tout entier naturel $n$, $-1\leqslant(-1)^n\leqslant1$. On divise par $n+1$, qui est strictement positif :

   $$-\dfrac{1}{n+1}\leqslant u_n\leqslant\dfrac{1}{n+1}$$

   Les deux suites qui encadrent $(u_n)$ tendent vers $0$. D'après le théorème des gendarmes, $(u_n)$ converge vers $0$.
2. **Réponse a) : $w_0=\dfrac{1}{a^2}+2$.**

   On remplace $v_0$ par $\ln(a)$. Comme $-2\ln(a)=\ln\left(a^{-2}\right)$ :

   $$\begin{array}{rcl}w_0&=&\mathrm{e}^{-2\ln(a)}+2\\
   &=&\mathrm{e}^{\ln\left(a^{-2}\right)}+2\\
   &=&a^{-2}+2\end{array}$$

   et $a^{-2}=\dfrac{1}{a^2}$.
3. **Réponse b) : décroissante et minorée par $2.$**

   La suite $(v_n)$ est croissante, donc $v_n\leqslant v_{n+1}$ pour tout $n$. En multipliant par $-2$, qui est négatif, on obtient $-2v_n\geqslant-2v_{n+1}$. La fonction exponentielle est croissante, donc :

   $$\mathrm{e}^{-2v_n}+2\geqslant\mathrm{e}^{-2v_{n+1}}+2$$

   c'est-à-dire $w_n\geqslant w_{n+1}$ : la suite $(w_n)$ est décroissante.

   De plus, une exponentielle est strictement positive, donc $w_n>2$ pour tout $n$ : la suite est minorée par $2$.

   La réponse a) est fausse en général : si $v_0=-1$, alors $w_0=\mathrm{e}^2+2$, qui est plus grand que $3$.
4. **Réponse b) : $a_n=-\dfrac{2}{3^n}+4$.**

   On vérifie que la suite donnée par cette formule est bien la suite $(a_n)$. On pose $c_n=4-\dfrac{2}{3^n}$.

   D'abord, $c_0=4-2=2$ : le premier terme est le bon. On calcule ensuite, pour tout entier naturel $n,$ le second membre de la relation de récurrence :

   $$\begin{array}{rcl}\dfrac{1}{3}c_n+\dfrac{8}{3}&=&\dfrac{4}{3}-\dfrac{2}{3^{n+1}}+\dfrac{8}{3}\\
   \;\\
   &=&4-\dfrac{2}{3^{n+1}}\end{array}$$

   On obtient $c_{n+1}$. Les deux suites ont le même premier terme et la même relation de récurrence : elles sont égales.

   Pour éliminer les autres réponses, on calcule $a_1=\tfrac{2}{3}+\tfrac{8}{3}=\tfrac{10}{3}$. La réponse a) donnerait $a_1=-\tfrac{2}{3}$. La réponse c) donnerait $a_0=3$. La réponse d) convient pour $a_0$ et $a_1$, mais donnerait $a_2=\tfrac{50}{9}$, alors que $a_2=\tfrac{34}{9}$.
5. **Réponse b) : la suite $(b_n)$ est décroissante.**

   Pour tout entier naturel $n$ :

   $$b_{n+1}-b_n=\ln\left(\dfrac{2}{(b_n)^2+3}\right)$$

   Un carré est positif, donc $(b_n)^2+3\geqslant3$. Ainsi :

   $$0<\dfrac{2}{(b_n)^2+3}\leqslant\dfrac{2}{3}<1$$

   Le logarithme d'un nombre strictement compris entre $0$ et $1$ est strictement négatif. Donc $b_{n+1}-b_n<0$ pour tout $n$ : la suite est décroissante, quelle que soit la valeur de $b_0$.
6. **Réponse b) : une asymptote verticale et aucune asymptote horizontale.**

   **En $0$.** Quand $x$ tend vers $0$ par valeurs positives, $\mathrm{e}^{x}$ tend vers $1$ et $\dfrac{1}{x}$ tend vers $+\infty$. Par produit, $g(x)$ tend vers $+\infty$ : la droite d'équation $x=0$ est une asymptote verticale.

   **En $+\infty$.** Par croissances comparées, $g(x)$ tend vers $+\infty$. Cette limite n'est pas un nombre réel : il n'y a pas d'asymptote horizontale.
7. **Réponse d) : $F(x)=\dfrac{1}{2}\,\mathrm{e}^{x^2+1}$.**

   On pose $u(x)=x^2+1$, donc $u'(x)=2x$. Alors :

   $$f(x)=\dfrac{1}{2}\times2x\,\mathrm{e}^{x^2+1}=\dfrac{1}{2}u'(x)\,\mathrm{e}^{u(x)}$$

   Une primitive de $u'\,\mathrm{e}^{u}$ est $\mathrm{e}^{u}$. Donc la fonction $x\mapsto\dfrac{1}{2}\,\mathrm{e}^{x^2+1}$ est une primitive de $f$ sur $\mathbb{R}$.

   *Remarque :* les autres primitives de $f$ s'obtiennent en ajoutant une constante. Parmi les quatre expressions proposées, seule la réponse d) est celle d'une primitive de $f$.
