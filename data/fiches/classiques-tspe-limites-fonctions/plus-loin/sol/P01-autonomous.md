Le critère donne d'abord la pente de l'asymptote, avec un quotient, puis son ordonnée à l'origine, avec une différence. Les deux limites doivent être finies.

1. **Écriture de ~f(x)~.** On réduit la forme proposée au même dénominateur :

   $$\begin{align*} ax+b+\dfrac{c}{x+1} &= \dfrac{(ax+b)(x+1)+c}{x+1} \\ &= \dfrac{ax^2+(a+b)x+b+c}{x+1} \end{align*}$$

   Il suffit que ~a=2~, ~a+b=3~ et ~b+c=-1~, donc ~a=2~, ~b=1~ et ~c=-2~. Pour tout $x\neq-1$ :

   $$f(x)=2x+1-\dfrac{2}{x+1}$$

   **Asymptote oblique.** L'écart avec la droite d'équation ~y=2x+1~ est :

   $$f(x)-(2x+1)=-\dfrac{2}{x+1}$$

   Quand ~x~ tend vers $+\infty$ ou vers $-\infty$, ~x+1~ a une limite infinie, donc l'écart tend vers ~0~ par quotient. La droite d'équation **~y=2x+1~** est asymptote oblique à la courbe **en $+\infty$ et en $-\infty$**.

   **Asymptote verticale.** Quand ~x~ tend vers ~-1~, ~2x+1~ tend vers ~-1~. Si ~x>-1~, ~x+1~ tend vers ~0~ en restant strictement positif, donc $\dfrac{2}{x+1}$ tend vers $+\infty$. Si ~x< -1~, ~x+1~ tend vers ~0~ en restant strictement négatif, donc $\dfrac{2}{x+1}$ tend vers $-\infty$. Par différence :

   $$\lim\limits_{x \to -1,\ x>-1} f(x)=-\infty$$

   $$\lim\limits_{x \to -1,\ x<-1} f(x)=+\infty$$

   La droite d'équation **~x=-1~** est asymptote verticale à la courbe. Le critère donne une seule valeur pour ~a~ et pour ~b~, et ~f~ a une limite finie en tout réel autre que ~-1~ : il n'y a pas d'autre asymptote.

   **Position.** L'écart $-\dfrac{2}{x+1}$ est du signe contraire de ~x+1~. La courbe est **au-dessous** de la droite d'équation ~y=2x+1~ si ~x>-1~, et **au-dessus** si ~x< -1~.

   ```courbe
   x: -6 ; 4
   y: -12 ; 10
   grille: 2 ; 2
   f(x) = 2*x+1-2/(x+1)   bleu
   t(x) = 2*x+1   orange pointillé
   asymptotes: x=-1
   taille: moyenne
   description: La courbe de f en deux morceaux, de part et d'autre de la droite x = -1. À gauche, elle est au-dessus de la droite y = 2x + 1, en pointillés ; à droite, elle est au-dessous.
   ```

2. **Domaine.** Pour tout réel ~x~ :

   $$x^2+4x+5=(x+2)^2+1$$

   Ce nombre est supérieur ou égal à ~1~, donc positif : ~g~ est définie sur $\mathbb{R}$.

   **Pente en $+\infty$.** Pour ~x>0~, on a $x=\sqrt{x^2}$, donc :

   $$\dfrac{g(x)}{x}=\sqrt{1+\dfrac{4}{x}+\dfrac{5}{x^2}}$$

   On pose $X=1+\dfrac{4}{x}+\dfrac{5}{x^2}$. En $+\infty$, ~X~ tend vers ~1~ par somme, et $\sqrt{X}$ tend vers ~1~ quand ~X~ tend vers ~1~. Par composition, $\dfrac{g(x)}{x}$ tend vers ~1~ : on prend ~a=1~.

   **Ordonnée à l'origine en $+\infty$.** La différence ~g(x)-x~ est une forme indéterminée du type « $\infty-\infty$ ». Pour ~x>0~, ~g(x)+x~ est strictement positif. On multiplie et on divise par cette expression conjuguée :

   $$\begin{align*} g(x)-x &= \dfrac{(g(x))^2-x^2}{g(x)+x} \\ &= \dfrac{4x+5}{g(x)+x} \end{align*}$$

   On divise ensuite le numérateur et le dénominateur par ~x~. Le numérateur devient $4+\dfrac{5}{x}$, qui tend vers ~4~. Le dénominateur devient $\dfrac{g(x)}{x}+1$, qui tend vers ~2~. Par quotient :

   $$\lim\limits_{x \to +\infty} (g(x)-x)=2$$

   La droite d'équation **~y=x+2~** est donc asymptote à la courbe **en $+\infty$**.

   **Pente en $-\infty$.** Pour ~x<0~, on a $x=-\sqrt{x^2}$, donc :

   $$\dfrac{g(x)}{x}=-\sqrt{1+\dfrac{4}{x}+\dfrac{5}{x^2}}$$

   De la même façon, ce quotient tend vers ~-1~ : on prend ~a=-1~.

   **Ordonnée à l'origine en $-\infty$.** On étudie ~g(x)+x~, qui est encore une forme indéterminée. Pour ~x<0~, ~g(x)-x~ est strictement positif et :

   $$\begin{align*} g(x)+x &= \dfrac{(g(x))^2-x^2}{g(x)-x} \\ &= \dfrac{4x+5}{g(x)-x} \end{align*}$$

   On divise encore par ~x~. Le numérateur devient $4+\dfrac{5}{x}$, qui tend vers ~4~. Le dénominateur devient $\dfrac{g(x)}{x}-1$, qui tend vers ~-2~. Par quotient :

   $$\lim\limits_{x \to -\infty} (g(x)+x)=-2$$

   La droite d'équation **~y=-x-2~** est donc asymptote à la courbe **en $-\infty$**.

   **Position.** Pour tout réel ~x~, ~(g(x))^2=(x+2)^2+1~, donc ~(g(x))^2>(x+2)^2~. La fonction racine carrée est strictement croissante sur $[0\,;+\infty[$ et ~g(x)~ est positif, donc :

   $$g(x)>\sqrt{(x+2)^2}=|x+2|$$

   Or ~|x+2|~ est supérieur ou égal à ~x+2~ et à ~-x-2~. La courbe est **au-dessus de ses deux asymptotes**.

   ```courbe
   x: -8 ; 4
   y: -1 ; 7
   grille: 1 ; 1
   g(x) = sqrt(x^2+4*x+5)   bleu
   t(x) = x+2   orange pointillé
   s(x) = -x-2   vert pointillé
   taille: moyenne
   description: La courbe de g, au-dessus des droites y = x + 2 et y = -x - 2, en pointillés. Elle se rapproche de la première à droite et de la seconde à gauche.
   ```

3. Pour ~x>0~, comme $x=\sqrt{x}\times\sqrt{x}$ :

   $$\dfrac{h(x)}{x}=1+\dfrac{\sqrt{x}}{x}=1+\dfrac{1}{\sqrt{x}}$$

   Ce quotient tend vers ~1~ en $+\infty$. La seule pente possible est donc ~a=1~. Mais :

   $$h(x)-x=\sqrt{x}$$

   Cette différence tend vers $+\infty$ : elle n'a pas de limite finie. D'après le critère, la courbe de ~h~ **n'a pas d'asymptote en $+\infty$**.

   Cet exemple montre que la première condition du critère **ne suffit pas** : $\dfrac{h(x)}{x}$ a une limite finie, et pourtant la courbe s'éloigne de plus en plus de toute droite de pente ~1~.
