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

1. **Des solutions.**
   a. Démontrer que les fonctions $t\mapsto\cos(\omega t)$ et $t\mapsto\sin(\omega t)$ sont solutions de l'équation $y''+\omega^2y=0$.
   b. Soit ~A~ et ~B~ deux réels. Démontrer que la fonction $t\mapsto A\cos(\omega t)+B\sin(\omega t)$ est solution de la même équation.
2. **Une quantité qui ne change pas.** Soit ~y~ une solution. Pour tout réel ~t~, on pose :

   $$E(t)=\left(y'(t)\right)^2+\omega^2\left(y(t)\right)^2$$

   À un facteur près, c'est l'énergie de la masse et du ressort.
   a. Calculer la dérivée de ~E~. En déduire que la fonction ~E~ est constante.
   b. On suppose de plus que $y(0)=0$ et $y'(0)=0$. Démontrer que ~y~ est la fonction nulle. Interpréter ce résultat pour le ressort.
3. **Toutes les solutions.** Soit ~y~ une solution quelconque. Pour tout réel ~t~, on pose :

   $$u(t)=y(t)-y(0)\cos(\omega t)-\dfrac{y'(0)}{\omega}\sin(\omega t)$$

   a. Démontrer que ~u~ est solution de l'équation $y''+\omega^2y=0$. Calculer $u(0)$ et $u'(0)$.
   b. En déduire une expression de $y(t)$, puis toutes les solutions de l'équation. Pourquoi la position et la vitesse de départ fixent-elles une seule solution ?
4. **Un ressort lancé.** La masse est de ~0.2~ kg et la raideur de ~20~ N/m. À l'instant ~0~, l'écart est de ~3~ cm et la vitesse de ~40~ cm/s.
   a. Calculer $\omega$, puis déterminer $y(t)$.
   b. À l'aide de la fonction ~E~, démontrer que $-5\leqslant y(t)\leqslant5$ pour tout réel ~t~.
   c. Justifier qu'il existe un réel ~c~ tel que $\cos(c)=\dfrac{3}{5}$ et $\sin(c)=\dfrac{4}{5}$. On choisit celui qui est compris entre ~0~ et $\dfrac{\pi}{2}$ : à la calculatrice, $c\approx0.9273$. Démontrer que, pour tout réel ~t~ :

      $$y(t)=5\cos(\omega t-c)$$

   d. À partir de l'instant ~0~, quand l'écart atteint-il ~5~ cm pour la première fois ?
5. **La période.** On pose $T=\dfrac{2\pi}{\omega}$.
   a. Démontrer que toute solution ~y~ vérifie $y(t+T)=y(t)$ pour tout réel ~t~. Le nombre ~T~ est la **période** du mouvement, c'est-à-dire la durée d'une oscillation complète.
   b. Calculer la période du ressort de la question 4. Change-t-elle si on lance la masse autrement ?
   c. On remplace la masse par une masse quatre fois plus grande, avec le même ressort. Que devient la période ?
