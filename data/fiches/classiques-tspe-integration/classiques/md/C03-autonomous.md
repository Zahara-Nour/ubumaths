Au XVIIe siècle, Torricelli étudie un solide étonnant, infiniment long : la **trompette de Gabriel**. Soit ~f~ la fonction définie sur $[1\,;+\infty[$ par $f(x)=\dfrac{1}{x}$. On fait tourner sa courbe autour de l'axe des abscisses. La figure montre le profil de la trompette, de ~x=1~ à ~x=8~. Une unité représente ~1~ dm.

```courbe
x: -1 ; 8
y: -2 ; 2
grille: 1 ; 1
f(x) = 1/x sur [1 ; 20]   bleu
g(x) = -1/x sur [1 ; 20]   bleu
aire: f ; g ; 1 ; 8
taille: moyenne
description: Profil de la trompette : les courbes y = 1/x et y = -1/x pour x de 1 à 8, symétriques par rapport à l'axe des abscisses. Le domaine entre les deux, coloré, s'amincit de plus en plus vers la droite.
```

Voici deux formules admises, pour ~a>1~.

**Le volume entre les abscisses ~1~ et ~a~.** On coupe le solide en tranches minces, perpendiculaires à l'axe des abscisses. À l'abscisse ~x~, une tranche d'épaisseur très petite $\Delta x$ a pour volume à peu près $S(x)\times\Delta x$, où $S(x)$ est l'aire de la section. Comme pour les rectangles sous une courbe, le volume est :

$$V(a)=\displaystyle\int_1^a S(x)\,\mathrm{d}x$$

**L'aire de la surface entre les abscisses ~1~ et ~a~** est :

$$A(a)=2\pi\displaystyle\int_1^a f(x)\sqrt{1+(f'(x))^2}\,\mathrm{d}x$$

1. Calculer $V(a)$, puis sa limite quand ~a~ tend vers $+\infty$ : c'est le volume de la trompette entière. Combien de litres de peinture faut-il pour la remplir ?
2. Démontrer que $2\pi\ln(a)\leqslant A(a)\leqslant2\pi\sqrt{2}\ln(a)$. En déduire la limite de $A(a)$ quand ~a~ tend vers $+\infty$. On peut donc remplir la trompette de peinture, mais pas recouvrir sa surface d'une couche d'épaisseur constante : pourquoi n'est-ce pas une contradiction ?
3. Soit $g(x)=\dfrac{1}{x^2}$ et $h(x)=\dfrac{1}{\sqrt{x}}$. Pour chacune des fonctions ~f~, ~g~ et ~h~, étudier la limite, quand ~a~ tend vers $+\infty$, de l'aire sous la courbe entre ~1~ et ~a~, puis celle du volume du solide obtenu en faisant tourner la courbe. Comparer.
