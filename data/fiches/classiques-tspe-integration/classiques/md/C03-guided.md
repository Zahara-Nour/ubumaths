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

**Le volume d'un tel solide.** On le coupe en tranches minces, perpendiculaires à l'axe des abscisses. À l'abscisse ~x~, une tranche d'épaisseur très petite $\Delta x$ a pour volume à peu près $S(x)\times\Delta x$, où $S(x)$ est l'aire de la section. Comme pour les rectangles sous une courbe, on admet que le volume entre les abscisses ~1~ et ~a~, avec ~a>1~, est :

$$V(a)=\displaystyle\int_1^a S(x)\,\mathrm{d}x$$

1. Le volume de la trompette.
   a. Quelle est la section à l'abscisse ~x~ ? Montrer que $V(a)=\pi\left(1-\dfrac{1}{a}\right)$.
   b. Le volume de la trompette entière est la limite de $V(a)$ quand ~a~ tend vers $+\infty$. Le calculer. Suffit-il de ~3.15~ litres de peinture pour la remplir ?
2. La surface de la trompette. On admet que l'aire de sa surface entre les abscisses ~1~ et ~a~ est :

   $$A(a)=2\pi\displaystyle\int_1^a f(x)\sqrt{1+(f'(x))^2}\,\mathrm{d}x$$

   a. Montrer que, pour tout $x\geqslant1$, $1\leqslant\sqrt{1+(f'(x))^2}\leqslant\sqrt{2}$.
   b. En déduire que $2\pi\ln(a)\leqslant A(a)\leqslant2\pi\sqrt{2}\ln(a)$, puis la limite de $A(a)$ quand ~a~ tend vers $+\infty$.
3. Le paradoxe du peintre. On peut remplir la trompette avec quelques litres de peinture, mais aucune quantité de peinture ne suffit pour recouvrir sa surface d'une couche d'épaisseur constante. Pourtant, une trompette pleine est peinte à l'intérieur ! Expliquer.
4. Une surface infinie, mais très lente.
   a. On coupe la trompette à l'abscisse $a=10^{28}$ : elle est plus longue que le diamètre de l'Univers observable, environ $9\times10^{27}$ dm. Montrer que l'aire de sa surface est comprise entre ~405~ et ~573~ dm². Est-ce plus grand que ~6~ m² ?
   b. Trouver un entier ~n~ tel que, pour $a=10^n$, on soit sûr que l'aire dépasse ~100~ m².
5. Et avec d'autres fonctions ? Soit $g(x)=\dfrac{1}{x^2}$ et $h(x)=\dfrac{1}{\sqrt{x}}$. Recopier et compléter le tableau, puis donner la limite de chaque résultat quand ~a~ tend vers $+\infty$. Que remarque-t-on ?

   | fonction | aire sous la courbe de $1$ à $a$ | volume du solide de $1$ à $a$ |
   | --- | --- | --- |
   | $f$ | … | $\pi\left(1-\dfrac{1}{a}\right)$ |
   | $g$ | … | … |
   | $h$ | … | … |
