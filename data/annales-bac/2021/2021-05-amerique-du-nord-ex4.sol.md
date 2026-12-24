**Affirmation 1 : fausse.**

On donne un contre-exemple. Pour $a=0$ et $b=0$ :

- le membre de gauche vaut $\left(\mathrm{e}^0\right)^2=1$ ;
- le membre de droite vaut $\mathrm{e}^0+\mathrm{e}^0=2.$

L'égalité n'est donc pas vraie pour tous réels $a$ et $b.$

*Remarque :* la propriété exacte est $\left(\mathrm{e}^{a+b}\right)^2=\mathrm{e}^{2a+2b}=\mathrm{e}^{2a}\times\mathrm{e}^{2b}.$

**Affirmation 2 : vraie.**

La tangente au point d'abscisse $0$ a pour équation $y=f'(0)\,x+f(0).$

On calcule $f(0)=-2+3\,\mathrm{e}^0=1.$

La fonction $f$ est dérivable sur $\mathbb{R}$ comme somme et produit de fonctions dérivables. Pour tout réel $x$ :

$$\begin{array}{rcl}f'(x)&=&-1\times\mathrm{e}^x+(3-x)\,\mathrm{e}^x\\
&=&(2-x)\,\mathrm{e}^x\end{array}$$

Donc $f'(0)=2\,\mathrm{e}^0=2.$ L'équation réduite de la tangente est bien $y=2x+1.$

**Affirmation 3 : fausse.**

La différence $\mathrm{e}^{2x}-\mathrm{e}^x$ est une forme indéterminée en $+\infty.$ Comme $\mathrm{e}^{2x}=\mathrm{e}^x\times\mathrm{e}^x$, on factorise par $\mathrm{e}^x$ :

$$\mathrm{e}^{2x}-\mathrm{e}^x=\mathrm{e}^x\left(\mathrm{e}^x-1\right)$$

Or $\lim\limits_{x\to+\infty}\mathrm{e}^x=+\infty$ et $\lim\limits_{x\to+\infty}\left(\mathrm{e}^x-1\right)=+\infty.$ Par produit, $\lim\limits_{x\to+\infty}\left(\mathrm{e}^{2x}-\mathrm{e}^x\right)=+\infty.$

De plus, $\lim\limits_{x\to+\infty}\dfrac{3}{x}=0.$ Par somme :

$$\lim\limits_{x\to+\infty}\left(\mathrm{e}^{2x}-\mathrm{e}^x+\dfrac{3}{x}\right)=+\infty.$$

**Affirmation 4 : vraie.**

On note $h$ la fonction définie sur $[0\,;\,2]$ par $h(x)=1-x+\mathrm{e}^{-x}.$ Elle est dérivable et, pour tout $x$ de $[0\,;\,2]$ :

$$h'(x)=-1-\mathrm{e}^{-x}$$

Comme $\mathrm{e}^{-x}>0$, on a $h'(x)<0$ : la fonction $h$ est strictement décroissante sur $[0\,;\,2].$

La fonction $h$ est continue, car elle est dérivable. De plus $h(0)=1+\mathrm{e}^0=2$ et $h(2)=-1+\mathrm{e}^{-2}\approx-0{,}86.$ Le nombre $0$ est donc compris entre $h(2)$ et $h(0).$

D'après le corollaire du théorème des valeurs intermédiaires, l'équation $h(x)=0$ admet une unique solution dans $[0\,;\,2].$

**Affirmation 5 : vraie.**

La fonction $g$ est deux fois dérivable sur $\mathbb{R}.$ Pour tout réel $x$ :

$$g'(x)=2x-5+\mathrm{e}^x$$

puis

$$g''(x)=2+\mathrm{e}^x$$

Comme $\mathrm{e}^x>0$, on a $g''(x)>0$ pour tout réel $x.$ La fonction $g$ est donc convexe sur $\mathbb{R}.$
