*Aucune justification n'était demandée. Voici comment trouver chaque réponse.*

1. **Réponse b).**

   On dérive la fonction $F$ définie par $F(x)=(x-1)\,\mathrm{e}^{x}$. C'est un produit :

   $$F'(x)=1\times\mathrm{e}^{x}+(x-1)\,\mathrm{e}^{x}=x\,\mathrm{e}^{x}$$

   Donc $F'=f$ : $F$ est une primitive de $f$ sur $\mathbb{R}$.

   *Pour les autres réponses,* la dérivée n'est pas $f$ :

   – réponse a) : $F'(x)=\left(x+\dfrac{x^2}{2}\right)\mathrm{e}^{x}$ ;

   – réponse c) : $F'(x)=(x+2)\,\mathrm{e}^{x}$ ;

   – réponse d) : $F'(x)=\left(2x+2x^3\right)\mathrm{e}^{x^2}$.
2. **Réponse c).**

   Le nombre $g(x)$ existe lorsque $2x+4\neq0$ et $\dfrac{x-1}{2x+4}>0$. Pour $x\neq-2$, ce quotient a le même signe que le produit $(x-1)(2x+4)$.

   Ce produit est un trinôme du second degré de racines $1$ et $-2$. Le coefficient de $x^2$ est $2$, positif : le trinôme est strictement positif à l'extérieur de ses racines, négatif entre elles.

   Le quotient est strictement positif sur $]{-}\infty\,;\,-2[\,\cup\,]1\,;\,+\infty[$.
3. **Réponse d).**

   La fonction $h$ est deux fois dérivable sur $\mathbb{R}$. On dérive deux fois un produit :

   $$h'(x)=\mathrm{e}^{x}+(x+1)\,\mathrm{e}^{x}=(x+2)\,\mathrm{e}^{x}$$

   puis

   $$h''(x)=\mathrm{e}^{x}+(x+2)\,\mathrm{e}^{x}=(x+3)\,\mathrm{e}^{x}$$

   Comme $\mathrm{e}^{x}>0$, $h''(x)$ a le signe de $x+3$ : négatif avant $-3$, positif après. La fonction $h$ est donc concave sur $]{-}\infty\,;\,-3]$ et convexe sur $[{-}3\,;\,+\infty[$.
4. **Réponse b).**

   Pour tout entier $n$, $u_n\geqslant3$. La suite converge vers $\ell$. Par passage à la limite dans l'inégalité, $\ell\geqslant3$.

   *Pour les autres réponses,* un contre-exemple :

   – réponses a) et d) : la suite définie par $u_n=4+\dfrac{1}{n+1}$ est minorée par $3$ et converge vers $4$, sans jamais devenir constante ;

   – réponse c) : la suite définie par $u_n=4-\dfrac{1}{n+1}$ est minorée par $3$ et converge vers $4$, mais elle est croissante.
5. **Réponse d).**

   On calcule les premiers termes :

   $$w_2=\dfrac{1}{1}\times2=2\ ;\quad w_3=\dfrac{1}{2}\times2=1$$

   puis

   $$w_4=\dfrac{1}{3}\times1=\dfrac{1}{3}\ ;\quad w_5=\dfrac{1}{4}\times\dfrac{1}{3}=\dfrac{1}{12}$$

   La réponse c) est donc fausse. La réponse a) aussi : on passe de $w_1$ à $w_2$ en multipliant par $1$, mais de $w_2$ à $w_3$ en multipliant par $\dfrac{1}{2}$.

   Tous les termes sont strictement positifs. De plus, pour tout $n\geqslant2$, $\dfrac{1}{n}\leqslant\dfrac{1}{2}$, donc :

   $$w_{n+1}\leqslant\dfrac{1}{2}w_n$$

   À partir du rang $2$, chaque terme vaut au plus la moitié du précédent. Comme $w_2=2$, on obtient pour tout $n\geqslant2$ :

   $$0<w_n\leqslant2\times\left(\dfrac{1}{2}\right)^{n-2}$$

   Or $-1<\dfrac{1}{2}<1$, donc $\lim\limits_{n\to+\infty}\left(\dfrac{1}{2}\right)^{n-2}=0$. D'après le théorème des gendarmes, la suite $(w_n)$ converge vers $0$, et la réponse b) est fausse.
