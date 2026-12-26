Une asymptote se reconnaît à un écart qui tend vers ~0~. Pour la trouver, on cherche d'abord sa pente avec le quotient $\dfrac{u(x)}{x}$, puis son ordonnée à l'origine avec la différence ~u(x)-ax~.

1.
   a. On part du membre de droite et on réduit au même dénominateur, pour $x\neq-1$ :

      $$\begin{align*} 2x+1-\dfrac{2}{x+1} &= \dfrac{(2x+1)(x+1)-2}{x+1} \\ &= \dfrac{2x^2+3x+1-2}{x+1} \\ &= \dfrac{2x^2+3x-1}{x+1} \end{align*}$$

      On retrouve bien ~f(x)~.

   b. L'écart entre la courbe et la droite d'équation ~y=2x+1~ est :

      $$f(x)-(2x+1)=-\dfrac{2}{x+1}$$

      Quand ~x~ tend vers $+\infty$ ou vers $-\infty$, ~x+1~ a une limite infinie. Par quotient, l'écart tend vers ~0~. La droite d'équation **~y=2x+1~** est donc asymptote oblique à la courbe de ~f~ **en $+\infty$ et en $-\infty$**.

   c. L'écart $-\dfrac{2}{x+1}$ est du signe contraire de ~x+1~.

      - Si ~x>-1~, l'écart est strictement négatif : la courbe est **au-dessous** de l'asymptote.
      - Si ~x< -1~, l'écart est strictement positif : la courbe est **au-dessus** de l'asymptote.

   d. Quand ~x~ tend vers ~-1~, ~2x+1~ tend vers ~-1~.

      **À droite.** Si ~x>-1~, le dénominateur ~x+1~ tend vers ~0~ en restant strictement positif, donc $\dfrac{2}{x+1}$ tend vers $+\infty$. Par différence :

      $$\lim\limits_{x \to -1,\ x>-1} f(x)=-\infty$$

      **À gauche.** Si ~x< -1~, le dénominateur ~x+1~ tend vers ~0~ en restant strictement négatif, donc $\dfrac{2}{x+1}$ tend vers $-\infty$. Par différence :

      $$\lim\limits_{x \to -1,\ x<-1} f(x)=+\infty$$

      La droite d'équation **~x=-1~** est **asymptote verticale** à la courbe de ~f~.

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

2.
   a. Par définition de ~d(x)~, on a ~u(x)=ax+b+d(x)~. On divise par ~x~, qui n'est pas nul puisque $x\geqslant c>0$ :

      $$\dfrac{u(x)}{x}=a+\dfrac{b}{x}+\dfrac{d(x)}{x}$$

      La droite est asymptote en $+\infty$, donc ~d(x)~ tend vers ~0~. Alors $\dfrac{b}{x}$ et $\dfrac{d(x)}{x}$ tendent vers ~0~ par quotient. Par somme :

      $$\lim\limits_{x \to +\infty} \dfrac{u(x)}{x}=a$$

      De plus ~u(x)-ax=b+d(x)~. Par somme encore :

      $$\lim\limits_{x \to +\infty} (u(x)-ax)=b$$

   b. On écrit l'écart sous la forme :

      $$u(x)-(ax+b)=(u(x)-ax)-b$$

      Comme ~u(x)-ax~ tend vers ~b~, cet écart tend vers ~b-b=0~ par différence. Par définition, **la droite d'équation ~y=ax+b~ est asymptote** à la courbe de ~u~ en $+\infty$.

3.
   a. Pour tout réel ~x~ :

      $$\begin{align*} (x+2)^2+1 &= x^2+4x+4+1 \\ &= x^2+4x+5 \end{align*}$$

      Un carré est positif ou nul, donc $(x+2)^2+1\geqslant1>0$. Le nombre sous la racine est toujours positif : ~g~ est **définie sur $\mathbb{R}$**.

   b. Pour ~x>0~, on a $x=\sqrt{x^2}$. Donc :

      $$\begin{align*} \dfrac{g(x)}{x} &= \sqrt{\dfrac{x^2+4x+5}{x^2}} \\ &= \sqrt{1+\dfrac{4}{x}+\dfrac{5}{x^2}} \end{align*}$$

      On pose $X=1+\dfrac{4}{x}+\dfrac{5}{x^2}$. Quand ~x~ tend vers $+\infty$, ~X~ tend vers ~1~ par somme. Or $\sqrt{X}$ tend vers ~1~ quand ~X~ tend vers ~1~. Par composition :

      $$\lim\limits_{x \to +\infty} \dfrac{g(x)}{x}=1$$

      Si l'asymptote existe, sa pente est donc ~a=1~.

   c. Comme ~x^2+4x+5=(x+2)^2+1~ tend vers $+\infty$, ~g(x)~ tend vers $+\infty$. La différence ~g(x)-x~ est une forme indéterminée du type « $\infty-\infty$ ».

      Pour ~x>0~, ~g(x)+x~ est strictement positif, donc non nul. On multiplie et on divise par ce nombre :

      $$\begin{align*} g(x)-x &= \dfrac{(g(x)-x)(g(x)+x)}{g(x)+x} \\ &= \dfrac{(g(x))^2-x^2}{g(x)+x} \\ &= \dfrac{4x+5}{g(x)+x} \end{align*}$$

   d. Pour ~x>0~, on divise par ~x~ les deux termes du quotient obtenu en c). Le numérateur devient $4+\dfrac{5}{x}$, qui tend vers ~4~. Le dénominateur devient $\dfrac{g(x)}{x}+1$, qui tend vers ~1+1=2~ d'après la question b). Par quotient :

      $$\lim\limits_{x \to +\infty} (g(x)-x)=2$$

      D'après le critère, avec ~a=1~ et ~b=2~, la droite d'équation **~y=x+2~** est asymptote à la courbe de ~g~ **en $+\infty$**.

   e. **La pente.** Pour ~x<0~, on a $x=-\sqrt{x^2}$, donc :

      $$\dfrac{g(x)}{x}=-\sqrt{1+\dfrac{4}{x}+\dfrac{5}{x^2}}$$

      Le nombre sous la racine tend encore vers ~1~ en $-\infty$. Par composition, $\dfrac{g(x)}{x}$ tend vers ~-1~ : on prend ~a=-1~ et on étudie ~g(x)-ax=g(x)+x~.

      **L'ordonnée à l'origine.** En $-\infty$, ~g(x)~ tend vers $+\infty$ et ~x~ tend vers $-\infty$ : c'est une forme indéterminée. Pour ~x<0~, ~g(x)-x~ est strictement positif. On multiplie et on divise par ce nombre :

      $$\begin{align*} g(x)+x &= \dfrac{(g(x))^2-x^2}{g(x)-x} \\ &= \dfrac{4x+5}{g(x)-x} \end{align*}$$

      On divise ensuite le numérateur et le dénominateur par ~x~. Le numérateur devient $4+\dfrac{5}{x}$, qui tend vers ~4~. Le dénominateur devient $\dfrac{g(x)}{x}-1$, qui tend vers ~-1-1=-2~. Par quotient :

      $$\lim\limits_{x \to -\infty} (g(x)+x)=-2$$

      D'après le critère, avec ~a=-1~ et ~b=-2~, la droite d'équation **~y=-x-2~** est asymptote à la courbe de ~g~ **en $-\infty$**.

   f. D'après la question 3) a) :

      $$(g(x))^2-(x+2)^2=1$$

      Donc ~(g(x))^2>(x+2)^2~. La fonction racine carrée est strictement croissante sur $[0\,;+\infty[$ et ~g(x)~ est positif, donc :

      $$g(x)>\sqrt{(x+2)^2}=|x+2|$$

      Or ~|x+2|~ est supérieur ou égal à ~x+2~ et à son opposé ~-x-2~. Pour tout réel ~x~, on a donc ~g(x)>x+2~ et ~g(x)>-x-2~ : la courbe est **au-dessus de ses deux asymptotes**.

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

4. On applique le critère de la question 2).
   a. Pour ~x>0~, $\dfrac{x^2}{x}=x$, qui tend vers $+\infty$. Le quotient n'a pas de limite finie : la courbe de la fonction carré **n'a pas d'asymptote** en $+\infty$.

   b. Pour ~x>0~, comme $x=\sqrt{x}\times\sqrt{x}$ :

      $$\dfrac{h(x)}{x}=1+\dfrac{\sqrt{x}}{x}=1+\dfrac{1}{\sqrt{x}}$$

      Ce quotient tend vers ~1~. La seule pente possible est donc ~a=1~. Mais :

      $$h(x)-x=\sqrt{x}$$

      Cette différence tend vers $+\infty$ : elle n'a pas de limite finie. La courbe de ~h~ **n'a pas d'asymptote** en $+\infty$, bien que $\dfrac{h(x)}{x}$ ait une limite finie.

   c. Pour ~x>0~, $\dfrac{k(x)}{x}=1+\dfrac{\sin(x)}{x}$. Comme $-1\leqslant\sin(x)\leqslant1$ :

      $$-\dfrac{1}{x}\leqslant\dfrac{\sin(x)}{x}\leqslant\dfrac{1}{x}$$

      Les deux bornes tendent vers ~0~. D'après le théorème des gendarmes, $\dfrac{\sin(x)}{x}$ tend vers ~0~, donc $\dfrac{k(x)}{x}$ tend vers ~1~. La seule pente possible est ~a=1~, et il faut étudier $k(x)-x=\sin(x)$.

      Supposons que $\sin(x)$ ait une limite $\ell$ en $+\infty$, finie ou infinie. Les suites de termes généraux $n\pi$ et $\dfrac{\pi}{2}+2n\pi$ tendent vers $+\infty$. Par composition, les deux suites suivantes auraient pour limite $\ell$ :

      $$\begin{align*} \sin(n\pi) &= 0 \\ \sin\left(\dfrac{\pi}{2}+2n\pi\right) &= 1 \end{align*}$$

      On aurait à la fois $\ell=0$ et $\ell=1$ : c'est impossible. Donc ~k(x)-x~ n'a pas de limite, et la courbe de ~k~ **n'a pas d'asymptote** en $+\infty$. Elle oscille autour de la droite d'équation ~y=x~ sans s'en rapprocher.

5. On étudie la courbe d'une fonction ~u~ en $+\infty$.

   **Étape 1.** On cherche la limite de $\dfrac{u(x)}{x}$.

   - Si elle est infinie ou n'existe pas, il n'y a pas d'asymptote. Exemple : la fonction carré.
   - Si c'est un réel ~a~, on passe à l'étape 2.

   **Étape 2.** On cherche la limite de ~u(x)-ax~.

   - Si c'est un réel ~b~, la droite d'équation ~y=ax+b~ est asymptote. Exemples : ~f~, avec ~a=2~ et ~b=1~ ; ~g~, avec ~a=1~ et ~b=2~.
   - Si elle est infinie, il n'y a pas d'asymptote. Exemple : ~h~.
   - Si elle n'existe pas, il n'y a pas d'asymptote. Exemple : ~k~.

   Connaître la pente ne suffit donc pas : c'est la seconde limite qui décide. La méthode est la même en $-\infty$, où l'asymptote peut être différente, comme pour ~g~.
