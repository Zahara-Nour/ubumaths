L'angle est difficile à étudier directement. On passe par son sinus, que l'on obtient en calculant une aire de deux façons.

1. Les triangles ~OHA~ et ~OHB~ sont rectangles en ~H~. D'après le théorème de Pythagore, $OA=\sqrt{x^2+1}$ et $OB=\sqrt{x^2+16}$.

   On calcule aussi l'aire du triangle ~OAB~ avec la base ~AB=3~ et la hauteur ~OH=x~ : elle est égale à $\dfrac{3x}{2}$. On égale les deux expressions : $OA\times OB\times\sin\theta=3x$. Donc :

   $$\sin\theta=\dfrac{3x}{\sqrt{x^2+1}\,\sqrt{x^2+16}}$$

2. L'angle ~\theta~ est une partie de l'angle aigu $\widehat{HOB}$, donc $0<\theta<\dfrac{\pi}{2}$. Sur cet intervalle, la fonction sinus est strictement croissante et positive. Donc ~\theta~ est maximal exactement quand $\sin^2\theta$ est maximal. On calcule ce carré, puis on divise le numérateur et le dénominateur par ~x^2~ :

   $$\begin{align*} \sin^2\theta &= \dfrac{9x^2}{x^4+17x^2+16} \\ &= \dfrac{9}{x^2+17+\frac{16}{x^2}} \end{align*}$$

   Il suffit donc de chercher le minimum de $f(x)=x^2+17+\dfrac{16}{x^2}$, qui est strictement positif :

   $$\begin{align*} f'(x) &= 2x-\dfrac{32}{x^3}=\dfrac{2(x^4-16)}{x^3} \\ &= \dfrac{2(x-2)(x+2)(x^2+4)}{x^3} \end{align*}$$

   Pour ~x>0~, ~f'(x)~ est du signe de ~x-2~ : ~f~ est décroissante sur $]0\,;2]$, puis croissante sur $[2\,;+\infty[$. Son minimum est $f(2)=4+17+4=25$.

   **Il faut se placer à ~2~ m du mur.** Alors $\sin^2\theta=\dfrac{9}{25}$, et $\sin\theta>0$, donc **$\sin\theta=\dfrac{3}{5}$**. La calculatrice donne **$\theta\approx36.9^\circ$**.

3. Le même calcul, avec $OA=\sqrt{x^2+a^2}$, $OB=\sqrt{x^2+b^2}$ et ~AB=b-a~, donne :

   $$\begin{align*} \sin^2\theta &= \dfrac{(b-a)^2x^2}{(x^2+a^2)(x^2+b^2)} \\ &= \dfrac{(b-a)^2}{x^2+a^2+b^2+\frac{a^2b^2}{x^2}} \end{align*}$$

   On note $F(x)$ le dénominateur :

   $$F'(x)=2x-\dfrac{2a^2b^2}{x^3}=\dfrac{2(x^2-ab)(x^2+ab)}{x^3}$$

   Pour ~x>0~, $F'(x)$ est du signe de ~x^2-ab~ : négatif avant $\sqrt{ab}$, positif après. **La meilleure distance est donc $\sqrt{ab}$.** Le minimum de ~F~ est :

   $$F(\sqrt{ab})=ab+a^2+b^2+ab=(a+b)^2$$

   Donc $\sin^2\theta=\dfrac{(b-a)^2}{(b+a)^2}$. Comme $\sin\theta>0$ et ~b>a~, on obtient **$\sin\theta=\dfrac{b-a}{b+a}$**.

4. Vue de dessus, la situation est la même : la ligne des poteaux joue le rôle du mur, et l'essai celui du point ~H~. On prend ~a=10~ et ~b=10+5.6=15.6~ :

   $$\sqrt{10\times15.6}=\sqrt{156}\approx12.5$$

   **Le tireur doit reculer d'environ ~12.5~ m.** On a alors :

   $$\sin\theta=\dfrac{15.6-10}{15.6+10}=\dfrac{5.6}{25.6}=0.21875$$

   **L'angle est d'environ $12.6^\circ$.** On ne cherche ici que le plus grand angle : la longueur du tir et la hauteur de la barre ne sont pas prises en compte.
