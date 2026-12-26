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

1. Montrer que $L(x)\leqslant x$ sur $[0\,;1]$, puis que $G=1-2\displaystyle\int_0^1 L(x)\,\mathrm{d}x$. Entre quels nombres l'indice $G$ est-il compris ? Que signifie $G=0$ ?
2. Soit $n$ un entier, $n\geqslant1$. Calculer l'indice $G$ d'un pays où $L(x)=x^n$, puis sa limite quand $n$ tend vers $+\infty$. Interpréter cette limite.
3. Le tableau donne la courbe de Lorenz des niveaux de vie en France métropolitaine en 2024 (calculs d'après l'Insee).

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

   Calculer une valeur approchée de $G$ par la méthode des trapèzes, arrondie au millième. Est-elle trop petite ou trop grande ? Le vérifier en recommençant avec ~5~ trapèzes.
4. Chaque habitant verse la même proportion $t$ de son revenu, avec $0\leqslant t\leqslant1$. La somme est ensuite partagée en parts égales entre tous les habitants. Exprimer la nouvelle courbe de Lorenz $K(x)$ en fonction de $L(x)$, $t$ et $x$. Montrer que le nouvel indice est $(1-t)G$. Quelle proportion $t$ fait passer l'indice de ~0.5~ à ~0.3~ ?
5. Dans le pays B, la courbe de Lorenz est celle de la fonction $M$ définie par $M(x)=x^2$. Dans le pays C, c'est celle de la fonction $N$ définie par $N(x)=\dfrac{x+2x^3}{3}$. On admet que $N$ est croissante et convexe. Comparer les indices des deux pays, puis étudier la position relative des deux courbes. Dans chaque pays, quelle part du revenu total reçoivent les ~20~ % les plus modestes, puis les ~10~ % les plus aisés ? Que peut-on en conclure sur l'indice de Gini ?
