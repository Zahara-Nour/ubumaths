**Affirmation 1 : vraie.**

Le script calcule les termes de la suite définie par $u_0=7$ et $u_{n+1}=1{,}05\,u_n+3$, tant que $u_n<100$. Il renvoie donc le plus petit entier $n$ tel que $u_n\geqslant100$.

Les termes de cette suite sont tous positifs, donc $u_{n+1}-u_n=0{,}05\,u_n+3>0$ : la suite est croissante. À la calculatrice :

- $u_{17}\approx93{,}6$, plus petit que $100$ ;
- $u_{18}\approx101{,}2$, plus grand que $100$.

Comme la suite est croissante, tous les termes avant $u_{17}$ sont aussi plus petits que $100$. L'instruction `seuil(100)` renvoie bien 18.

**Affirmation 2 : vraie.**

$S_n$ est la somme des $n+1$ premiers termes de la suite géométrique de premier terme $1$ et de raison $\dfrac{1}{5}$. Pour tout entier naturel $n$ :

$$S_n=\dfrac{1-\left(\dfrac{1}{5}\right)^{n+1}}{1-\dfrac{1}{5}}$$

Comme $1-\dfrac{1}{5}=\dfrac{4}{5}$, on obtient :

$$S_n=\dfrac{5}{4}\left(1-\left(\dfrac{1}{5}\right)^{n+1}\right)$$

Or $-1<\dfrac{1}{5}<1$, donc $\lim\limits_{n\to+\infty}\left(\dfrac{1}{5}\right)^{n+1}=0$. La suite $(S_n)$ converge donc vers $\dfrac{5}{4}$.

**Affirmation 3 : fausse.**

Un binôme de délégués est un ensemble de 2 élèves pris parmi 30 : l'ordre ne compte pas. Le nombre de binômes est donc le nombre de combinaisons de 2 éléments parmi 30 :

$$\dbinom{30}{2}=\dfrac{30\times29}{2}=435$$

On peut former 435 binômes, et non 870.

*Remarque :* $870=30\times29$ est le nombre de couples de deux élèves différents. Chaque binôme y est compté deux fois.

**Affirmation 4 : vraie.**

La fonction $f$ est dérivable sur $[1\,;\,+\infty[$ comme produit de fonctions dérivables. Pour tout $x\geqslant1$ :

$$\begin{array}{rcl}f'(x)&=&(\ln x)^2+x\times2\times\dfrac{1}{x}\times\ln x\\
&=&(\ln x)^2+2\ln x\\
&=&\ln x\,(\ln x+2)\end{array}$$

Pour $x>1$, $\ln x>0$, donc $f'(x)>0$. De plus, $f'(1)=0$. La fonction $f$ est donc strictement croissante sur $[1\,;\,+\infty[$. Elle est aussi continue, car elle est dérivable.

On a $f(1)=0$, plus petit que $1$. De plus, $\lim\limits_{x\to+\infty}\ln x=+\infty$, donc par produit $\lim\limits_{x\to+\infty}f(x)=+\infty$.

D'après le corollaire du théorème des valeurs intermédiaires, l'équation $f(x)=1$ admet une unique solution dans $[1\,;\,+\infty[$.

**Affirmation 5 : vraie.**

On intègre par parties, avec $u(x)=x$ et $v'(x)=\mathrm{e}^{-x}$. Alors $u'(x)=1$ et $v(x)=-\mathrm{e}^{-x}$. Les fonctions $u$ et $v$ sont dérivables sur $[0\,;\,1]$, et leurs dérivées sont continues. Donc :

$$\int_0^1x\,\mathrm{e}^{-x}\,\mathrm{d}x=\,\Big[{-}x\,\mathrm{e}^{-x}\Big]_0^1\;+\;\int_0^1\mathrm{e}^{-x}\,\mathrm{d}x$$

Le crochet est égal à $-\mathrm{e}^{-1}$. De plus :

$$\int_0^1\mathrm{e}^{-x}\,\mathrm{d}x=\,\Big[{-}\mathrm{e}^{-x}\Big]_0^1\;=-\mathrm{e}^{-1}+1$$

Donc :

$$\int_0^1x\,\mathrm{e}^{-x}\,\mathrm{d}x=-2\,\mathrm{e}^{-1}+1=1-\dfrac{2}{\mathrm{e}}$$

Or $1-\dfrac{2}{\mathrm{e}}=\dfrac{\mathrm{e}-2}{\mathrm{e}}$ : l'égalité est vraie.
