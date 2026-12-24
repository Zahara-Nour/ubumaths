**Affirmation 1 : fausse.**

On étudie les variations de $f$. La fonction $f$ est dérivable sur $[0\,;\,+\infty[$. La dérivée de $\mathrm{e}^{u}$ est $u'\,\mathrm{e}^{u}$, avec ici $u(t)=-0{,}5t^2+t+2$ et $u'(t)=-t+1$. Donc, pour tout $t\geqslant0$ :

$$\begin{array}{rcl}f'(t)&=&-(-t+1)\,\mathrm{e}^{-0{,}5t^2+t+2}\\
&=&(t-1)\,\mathrm{e}^{-0{,}5t^2+t+2}\end{array}$$

Une exponentielle est strictement positive, donc $f'(t)$ a le signe de $t-1$ : $f'(t)<0$ sur $[0\,;\,1[$ et $f'(t)>0$ sur $]1\,;\,+\infty[$.

La fonction $f$ est strictement décroissante sur $[0\,;\,1]$ : la population diminue pendant la première heure. Elle n'augmente pas en permanence.

**Affirmation 2 : fausse.**

Pour tout $t\geqslant0$, $\mathrm{e}^{-0{,}5t^2+t+2}>0$, donc :

$$f(t)<\mathrm{e}^3$$

Or $\mathrm{e}^3\approx20{,}09$, et $f(t)$ est exprimé en milliers. La population reste donc toujours inférieure à $20\,100$ bactéries : elle ne dépassera jamais $21\,000$ bactéries.

**Affirmation 3 : vraie.**

Un effectif de $10\,000$ bactéries correspond à $f(t)=10$. On cherche donc le nombre de solutions de cette équation sur $[0\,;\,+\infty[$.

**Limite en $+\infty$.** Pour tout $t>0$ :

$$-0{,}5t^2+t+2=t^2\left(-0{,}5+\dfrac{1}{t}+\dfrac{2}{t^2}\right)$$

La parenthèse tend vers $-0{,}5$ et $t^2$ tend vers $+\infty$ : par produit, l'exposant tend vers $-\infty$. Comme $\lim\limits_{X\to-\infty}\mathrm{e}^X=0$, on obtient par composition puis par différence :

$$\lim\limits_{t\to+\infty}f(t)=\mathrm{e}^3.$$

**Tableau de variations.** On a $f(0)=\mathrm{e}^3-\mathrm{e}^2\approx12{,}7$ et $f(1)=\mathrm{e}^3-\mathrm{e}^{2{,}5}\approx7{,}9$.

```variation
variable: t
domain: 0, 1, +inf

sign: f'(t)
  0,1: -
  1: z
  1,+inf: +

variation: f(t)
  0: f(0), top
  1: f(1), bottom
  +inf: \mathrm{e}^3, top
```

**Sur $[0\,;\,1]$.** La fonction $f$ est continue, car dérivable, et strictement décroissante. Le nombre $10$ est compris entre $f(1)\approx7{,}9$ et $f(0)\approx12{,}7$. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $f(t)=10$ a une unique solution dans $[0\,;\,1]$.

**Sur $[1\,;\,+\infty[$.** La fonction $f$ est continue et strictement croissante. Le nombre $10$ est compris entre $f(1)\approx7{,}9$ et $\lim\limits_{t\to+\infty}f(t)=\mathrm{e}^3\approx20{,}09$. D'après le même théorème, l'équation $f(t)=10$ a une unique solution dans $[1\,;\,+\infty[$.

Aucune de ces solutions n'est égale à $1$, puisque $f(1)$ n'est pas égal à $10$. L'équation a donc exactement deux solutions : la population aura bien un effectif de $10\,000$ bactéries à deux reprises.

*Vérification :* à la calculatrice, les solutions sont environ $0{,}39$ et $1{,}61$, soit environ 23 minutes et 1 heure 37 minutes après le début de l'expérience.
