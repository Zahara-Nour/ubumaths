On accroche une masse à un ressort, on l'écarte de sa position d'équilibre, puis on la lâche : elle oscille. On cherche à prévoir ce mouvement par le calcul.

**Le modèle.** À l'instant ~t~, en secondes, on note $y(t)$ l'écart de la masse à sa position d'équilibre, en centimètres : il est positif d'un côté, négatif de l'autre. Le nombre $y'(t)$ est alors la vitesse, en cm/s, et $y''(t)$ l'accélération. Plus la masse est écartée, plus le ressort la rappelle vers l'équilibre. Si on néglige les frottements, les lois de la physique donnent :

$$m\,y''=-k\,y$$

où ~m~ est la masse, en kilogrammes, et ~k~ la raideur du ressort, en newtons par mètre (N/m). On pose $\omega=\sqrt{\dfrac{k}{m}}$ (lettre grecque « oméga »). Comme $\omega^2=\dfrac{k}{m}$, l'équation s'écrit :

$$y''+\omega^2y=0$$

**Une équation du second ordre.** Cette équation contient une dérivée seconde : on dit qu'elle est du **second ordre**. Une solution est une fonction ~y~, deux fois dérivable sur $\mathbb{R}$, telle que $y''(t)+\omega^2y(t)=0$ pour tout réel ~t~.

Pour une équation comme $y'=2y$, une seule donnée de départ, $y(0)$, suffit pour fixer la solution. Ici, il en faut deux : la position $y(0)$ **et** la vitesse $y'(0)$. En effet, une masse écartée de ~3~ cm peut être lâchée sans vitesse ou bien lancée : le mouvement n'est pas le même.

**Rappels.** Dans tout l'exercice, $\omega$ est un réel strictement positif.

- La fonction $t\mapsto\cos(\omega t)$ a pour dérivée $t\mapsto-\omega\sin(\omega t)$.
- La fonction $t\mapsto\sin(\omega t)$ a pour dérivée $t\mapsto\omega\cos(\omega t)$.
- Pour tous réels ~a~ et ~b~, $\cos(a-b)=\cos(a)\cos(b)+\sin(a)\sin(b)$.

1. **Des solutions.** Soit ~A~ et ~B~ deux réels. Démontrer que la fonction $t\mapsto A\cos(\omega t)+B\sin(\omega t)$ est solution de l'équation $y''+\omega^2y=0$.
2. **Il n'y en a pas d'autres.** Soit ~y~ une solution. On pourra s'aider des deux fonctions suivantes, définies pour tout réel ~t~ :

   $$E(t)=\left(y'(t)\right)^2+\omega^2\left(y(t)\right)^2$$

   $$u(t)=y(t)-y(0)\cos(\omega t)-\dfrac{y'(0)}{\omega}\sin(\omega t)$$

   a. Démontrer que la fonction ~E~ est constante. En déduire que, si $y(0)=0$ et $y'(0)=0$, alors ~y~ est la fonction nulle.
   b. En appliquant ce résultat à la fonction ~u~, déterminer toutes les solutions de l'équation.
3. **Un ressort lancé.** La masse est de ~0.2~ kg et la raideur de ~20~ N/m. À l'instant ~0~, l'écart est de ~3~ cm et la vitesse de ~40~ cm/s.
   a. Déterminer $y(t)$.
   b. Trouver un réel ~R>0~ et un réel ~c~ tels que $y(t)=R\cos(\omega t-c)$ pour tout réel ~t~. On donnera les valeurs exactes de ~R~, de $\cos(c)$ et de $\sin(c)$, puis une valeur approchée de ~c~.
   c. Quel est l'écart maximal ? À partir de l'instant ~0~, quand est-il atteint pour la première fois ?
4. **La durée d'une oscillation.** Démontrer que toutes les solutions reprennent les mêmes valeurs au bout d'une durée $\dfrac{2\pi}{\omega}$, appelée **période**. La calculer pour ce ressort. Dépend-elle de la façon dont on lance la masse ? Que devient-elle si la masse est quatre fois plus grande ?
