**Affirmation 1 : vraie.**

Soit $n$ un entier naturel. Le nombre $(-1)^n$ vaut $1$ ou $-1$, donc :

$$-\dfrac{1}{n+1}\leqslant u_n\leqslant\dfrac{1}{n+1}$$

Or $n+1\geqslant1$, donc $\dfrac{1}{n+1}\leqslant1$. On en déduit que $-1\leqslant u_n\leqslant1$ pour tout entier naturel $n$ : la suite $u$ est bornée.

**Affirmation 2 : fausse.**

On donne un contre-exemple. La suite définie pour tout entier naturel $n$ par $v_n=(-1)^n$ est bornée, car $-1\leqslant v_n\leqslant1$. Mais ses termes valent $1$ si $n$ est pair et $-1$ si $n$ est impair : ils ne se rapprochent pas d'un même nombre, donc la suite n'est pas convergente.

**Affirmation 3 : fausse.**

On donne un contre-exemple. Soit la suite définie pour tout entier naturel $n$ par $w_n=1-\dfrac{1}{n+1}$.

Pour tout entier naturel $n$ :

$$w_{n+1}-w_n=\dfrac{1}{n+1}-\dfrac{1}{n+2}$$

Comme $n+1<n+2$, cette différence est positive : la suite $(w_n)$ est croissante. Pourtant, $\lim\limits_{n\to+\infty}\dfrac{1}{n+1}=0$, donc $(w_n)$ converge vers $1$ et ne tend pas vers $+\infty$.

**Affirmation 4 : fausse.**

Pour tout réel $x$, $x^2+2x+2=(x+1)^2+1>0$, donc $f$ est bien définie, et deux fois dérivable sur $\mathbb{R}$. La dérivée de $\ln(u)$ est $\dfrac{u'}{u}$, donc :

$$f'(x)=\dfrac{2x+2}{x^2+2x+2}$$

On dérive ce quotient. Le numérateur de $f''(x)$ est :

$$\begin{array}{cl}&2\left(x^2+2x+2\right)-(2x+2)^2\\
=&2x^2+4x+4-4x^2-8x-4\\
=&-2x^2-4x\\
=&-2x(x+2)\end{array}$$

Pour tout réel $x$ :

$$f''(x)=\dfrac{-2x(x+2)}{\left(x^2+2x+2\right)^2}$$

Le dénominateur est strictement positif, donc $f''(x)$ a le signe de $-2x(x+2)$. Pour $x=1$, on obtient $-2\times1\times3=-6$ : $f''(1)$ est strictement négatif.

Une fonction deux fois dérivable et convexe sur $[{-}3\,;\,1]$ a une dérivée seconde positive sur cet intervalle. Ce n'est pas le cas ici, donc $f$ n'est pas convexe sur $[{-}3\,;\,1]$.

*Remarque :* le trinôme $-2x(x+2)$ est positif entre ses racines $-2$ et $0$. La fonction $f$ est convexe sur $[{-}2\,;\,0]$ seulement.

**Affirmation 5 : vraie.**

La variable `M` contient d'abord le premier élément de la liste. La boucle parcourt ensuite tous les éléments : dès que l'un d'eux est plus grand que `M`, il le remplace. À la fin, `M` contient le plus grand élément de la liste : la fonction renvoie le **maximum**.

Pour la liste donnée, `M` vaut successivement 2, 3, puis 7. Aucun élément suivant n'est plus grand que $7$ : la fonction renvoie bien $7$.
