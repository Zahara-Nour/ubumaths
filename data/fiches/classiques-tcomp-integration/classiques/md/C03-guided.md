Pour décrire les inégalités d'un pays, on range ses habitants du plus modeste au plus aisé. Pour $x$ dans $[0\,;1]$, on note $L(x)$ la part du revenu total que reçoit la part $x$ la plus modeste. Par exemple, $L(0.5)=0.3$ signifie que la moitié la plus modeste reçoit ~30~ % du revenu total. La courbe de $L$ s'appelle la **courbe de Lorenz**.

La fonction $L$ est continue, croissante et convexe sur $[0\,;1]$, avec $L(0)=0$ et $L(1)=1$.

```courbe
x: 0 ; 1
y: 0 ; 1
grille: 0.2 ; 0.2
repere: orthonormé
axes: x = Part de la population ; y = Part du revenu
f(x) = x   gris
g(x) = 0.35*x + 0.65*x^4   bleu
aire: f ; g ; 0 ; 1
taille: moyenne
description: Dans un carré de côté 1, la droite d'équation y = x joint deux coins opposés. Une courbe de Lorenz joint les mêmes coins en passant sous la droite. La surface entre les deux est colorée.
```

Au début du XXe siècle, le statisticien italien Corrado Gini résume cette courbe par un seul nombre. L'**indice de Gini** $G$ est le quotient de l'aire comprise entre la droite d'équation $y=x$ et la courbe de Lorenz, par l'aire du triangle situé sous cette droite.

1. Une formule.
   a. Montrer que $L(x)\leqslant x$ pour tout $x$ de $[0\,;1]$. Que dit cette inégalité de la part $x$ la plus modeste ?
   b. Montrer que $G=1-2\displaystyle\int_0^1 L(x)\,\mathrm{d}x$.
   c. Montrer que $0\leqslant G\leqslant1$. Que valent $L(x)$ et $G$ si tous les habitants ont le même revenu ?
2. Des modèles.
   a. Soit $n$ un entier, $n\geqslant1$, et $L(x)=x^n$. Montrer que $G=\dfrac{n-1}{n+1}$. Calculer $G$ pour $n=2$ et pour $n=3$.
   b. Quelle est la limite de $G$ quand $n$ tend vers $+\infty$ ? Pour $n=20$, quelle part du revenu total les ~90~ % les plus modestes reçoivent-ils ? Interpréter.
   c. Soit maintenant $L(x)=x\,\mathrm{e}^{x-1}$. Vérifier que $x\mapsto(x-1)\,\mathrm{e}^{x-1}$ est une primitive de $L$. En déduire la valeur exacte de $G$, puis sa valeur arrondie au millième.
3. Des données réelles. Le tableau donne la courbe de Lorenz des niveaux de vie en France métropolitaine en 2024 (calculs d'après l'Insee).

   | $x$ | $L(x)$ |
   | --- | --- |
   | $0$ | $0$ |
   | $0.1$ | $0.032$ |
   | $0.2$ | $0.084$ |
   | $0.3$ | $0.146$ |
   | $0.4$ | $0.219$ |
   | $0.5$ | $0.301$ |
   | $0.6$ | $0.393$ |
   | $0.7$ | $0.495$ |
   | $0.8$ | $0.612$ |
   | $0.9$ | $0.751$ |
   | $1$ | $1$ |

   a. On joint ces points par des segments. Calculer l'aire sous la ligne obtenue, avec ~10~ trapèzes. En déduire une valeur approchée de $G$, arrondie au millième.
   b. La fonction $L$ est convexe. La valeur trouvée est-elle trop petite ou trop grande ?
   c. Recommencer avec ~5~ trapèzes seulement, en gardant une ligne du tableau sur deux. Le résultat est-il cohérent avec la question b) ?
   d. Le modèle $x\,\mathrm{e}^{x-1}$ de la question 2) est-il plus égalitaire ou moins égalitaire que la France de 2024 ?
4. Prélever et redistribuer. Chaque habitant verse la même proportion $t$ de son revenu, avec $0\leqslant t\leqslant1$. La somme est ensuite partagée en parts égales entre tous les habitants.
   a. Expliquer pourquoi la nouvelle courbe de Lorenz est celle de la fonction $K$ définie par $K(x)=(1-t)L(x)+tx$.
   b. Montrer que $x-K(x)=(1-t)\left(x-L(x)\right)$. En déduire que le nouvel indice de Gini est $(1-t)G$.
   c. Quelle proportion $t$ fait passer l'indice de ~0.5~ à ~0.3~ ?
5. Un nombre ne dit pas tout. Dans le pays B, la courbe de Lorenz est celle de la fonction $M$ définie par $M(x)=x^2$. Dans le pays C, c'est celle de la fonction $N$ définie par $N(x)=\dfrac{x+2x^3}{3}$.
   a. Vérifier que $N(0)=0$, que $N(1)=1$ et que $N$ est croissante et convexe sur $[0\,;1]$. Montrer que les deux pays ont le même indice de Gini.
   b. Vérifier que $N(x)-M(x)=\dfrac{x(2x-1)(x-1)}{3}$. En déduire la position relative des deux courbes.
   c. Dans chaque pays, quelle part du revenu total reçoivent les ~20~ % les plus modestes ? la moitié la plus modeste ? les ~10~ % les plus aisés ? Comparer les deux pays.
