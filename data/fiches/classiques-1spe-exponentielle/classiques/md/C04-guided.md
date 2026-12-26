On sait qu'il existe une fonction dérivable sur $\mathbb{R}$, notée $\exp$, telle que $\exp(0)=1$ et, pour tout réel ~x~, $\exp'(x)=\exp(x)$. Dans cet exercice, on n'utilise **rien d'autre** sur cette fonction : ni son signe, ni ses règles de calcul.

On admet deux dérivées. La fonction $x\mapsto\exp(-x)$ a pour dérivée $x\mapsto-\exp(-x)$. Pour tout réel ~a~, la fonction $x\mapsto\exp(x+a)$ a pour dérivée $x\mapsto\exp(x+a)$ : on a seulement translaté la courbe. On rappelle aussi qu'une fonction dont la dérivée est nulle sur $\mathbb{R}$ est constante.

1. Pour tout réel ~x~, on pose $h(x)=\exp(x)\exp(-x)$.
   a. Calculer ~h(0)~, puis montrer que ~h'(x)=0~ pour tout réel ~x~.
   b. En déduire la valeur de ~h(x)~ pour tout réel ~x~.
   c. Justifier que $\exp$ ne s'annule jamais et que $\exp(-x)=\dfrac{1}{\exp(x)}$.
2. Soit ~f~ une fonction dérivable sur $\mathbb{R}$ telle que ~f(0)=1~ et, pour tout réel ~x~, ~f'(x)=f(x)~. On pose $q(x)=\dfrac{f(x)}{\exp(x)}$.
   a. Pourquoi la fonction ~q~ est-elle définie sur $\mathbb{R}$ ? Montrer que $q'(x)=0$ pour tout réel ~x~.
   b. En déduire que $f(x)=\exp(x)$ pour tout réel ~x~. Énoncer en français le résultat démontré.
3. Soit ~a~ un réel fixé. Pour tout réel ~x~, on pose $g(x)=\dfrac{\exp(x+a)}{\exp(a)}$.
   a. Calculer ~g(0)~ et montrer que ~g'(x)=g(x)~ pour tout réel ~x~.
   b. En déduire que $\exp(x+a)=\exp(x)\exp(a)$.
4. On cherche les fonctions ~u~, dérivables sur $\mathbb{R}$, telles que ~u(0)=5~ et, pour tout réel ~x~, ~u'(x)=-2u(x)~.
   a. À l'aide de la question 3), justifier que $\exp(2x)=\exp(x)\exp(x)$. En déduire que la fonction $x\mapsto\exp(2x)$ a pour dérivée $x\mapsto2\exp(2x)$.
   b. On pose $w(x)=u(x)\exp(2x)$. Montrer que la fonction ~w~ est constante et donner sa valeur.
   c. En déduire que $u(x)=5\exp(-2x)$, puis vérifier que cette fonction convient.
5. La fonction ~v~ définie par $v(x)=3\exp(x)$ est-elle égale à sa dérivée ? Dans la question 2), à quoi sert la condition ~f(0)=1~ ?
