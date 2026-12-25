Pour comparer ~a^b~ et ~b^a~, on compare leurs logarithmes $b\ln(a)$ et $a\ln(b)$, puis on divise par ~ab~ : on retrouve les nombres ~f(a)~ et ~f(b)~.

1. **Limite en ~0~.** Quand ~x~ tend vers ~0~ avec ~x>0~, $\dfrac{1}{x}$ tend vers $+\infty$ et $\ln(x)$ tend vers $-\infty$. Par produit, **~f(x)~ tend vers $-\infty$** : la droite d'équation ~x=0~ est asymptote verticale à la courbe.

   **Limite en $+\infty$.** C'est une forme indéterminée du type « $\dfrac{\infty}{\infty}$ ». Par croissance comparée, **~f(x)~ tend vers ~0~** : la droite d'équation ~y=0~ est asymptote horizontale à la courbe en $+\infty$.

   **Variations.** Pour tout ~x>0~ :

   $$f'(x)=\dfrac{\frac{1}{x}\times x-\ln(x)\times1}{x^2}=\dfrac{1-\ln(x)}{x^2}$$

   Comme ~x^2>0~, ~f'(x)~ a le signe de $1-\ln(x)$. Or $\ln$ est strictement croissante et $\ln(\mathrm{e})=1$, donc ~f'(x)>0~ si et seulement si $x<\mathrm{e}$.

   ```variation
   variable: x
   domain: 0, \mathrm{e}, +inf

   sign: f'(x)
     0: ||
     0,\mathrm{e}: +
     \mathrm{e}: z
     \mathrm{e},+inf: -

   variation: f(x)
     0: ||, right, -inf, bottom
     \mathrm{e}: \dfrac{1}{\mathrm{e}}, top
     +inf: 0, bottom
   ```

   **La fonction ~f~ est strictement croissante sur $]0\,;\mathrm{e}]$, strictement décroissante sur $[\mathrm{e}\,;+\infty[$.** Son maximum $\dfrac{1}{\mathrm{e}}$ est atteint seulement en $\mathrm{e}$. De plus, ~f(1)=0~.

   ```courbe
   x: 0 ; 10
   y: -1 ; 0.6
   grille: 1 ; 0.2
   f(x) = ln(x)/x   bleu   nom=\mathcal{C}_f
   taille: grande
   description: La courbe de f, en bleu, monte depuis moins l'infini près de l'axe des ordonnées, coupe l'axe des abscisses en 1, atteint son maximum en e, puis redescend lentement vers 0.
   ```

2. Soit ~a>0~ et ~b>0~. La fonction $\ln$ est strictement croissante et les deux puissances sont strictement positives :

   $$\begin{align*} a^b>b^a &\iff b\ln(a)>a\ln(b) \\ &\iff \dfrac{\ln(a)}{a}>\dfrac{\ln(b)}{b} \end{align*}$$

   On a divisé par ~ab~, qui est strictement positif. Ainsi $a^b>b^a$ si et seulement si ~f(a)>f(b)~.

   Le maximum de ~f~ est atteint seulement en $\mathrm{e}$ et $\pi\ne\mathrm{e}$, donc $f(\mathrm{e})>f(\pi)$. **Donc $\mathrm{e}^{\pi}$ est plus grand que $\pi^{\mathrm{e}}$.** On vérifie : $\mathrm{e}^{\pi}\approx23.14$ et $\pi^{\mathrm{e}}\approx22.46$.

3. De la même façon, $a^b=b^a$ si et seulement si ~f(a)=f(b)~.

   Si $a\geqslant\mathrm{e}$, alors ~a~ et ~b~ sont dans $[\mathrm{e}\,;+\infty[$, où ~f~ est strictement décroissante. Comme ~a<b~, ~f(a)>f(b)~ : il n'y a pas de solution. Donc $a<\mathrm{e}$, c'est-à-dire ~a=1~ ou ~a=2~.

   **Si ~a=1~**, alors ~f(a)=0~, mais ~b>1~, donc ~f(b)>0~ : il n'y a pas de solution.

   **Si ~a=2~**, alors $b\geqslant3$, donc ~b~ est dans $[\mathrm{e}\,;+\infty[$. Or :

   $$f(4)=\dfrac{\ln(2^2)}{4}=\dfrac{2\ln(2)}{4}=\dfrac{\ln(2)}{2}=f(2)$$

   Comme ~f~ est strictement décroissante sur $[\mathrm{e}\,;+\infty[$, elle n'y prend cette valeur qu'une seule fois : ~b=4~.

   **L'unique couple est $(2\,;4)$** : $2^4=4^2=16$.
