On admet que la fonction $x\mapsto\mathrm{e}^{-x^2}$ n'a aucune primitive qui s'écrive avec les fonctions usuelles. On peut pourtant calculer la valeur exacte de l'aire totale sous sa courbe. L'astuce : au lieu de l'aire, calculer un **volume**, de deux façons.

```courbe
x: -3 ; 3
y: -0.2 ; 1.2
grille: 1 ; 0.5
f(x) = e^(-x^2)   bleu
aire: f ; -3 ; 3
taille: moyenne
description: Courbe de la fonction qui à x associe e puissance moins x au carré, en forme de cloche, symétrique par rapport à l'axe des ordonnées, de sommet (0 ; 1). L'aire entre la courbe et l'axe des abscisses est colorée.
```

**Les intégrales jusqu'à $+\infty$.** Soit $f$ une fonction continue sur $\mathbb{R}$ et **paire**. Si $\displaystyle\int_0^a f(x)\,\mathrm{d}x$ a une limite finie quand $a$ tend vers $+\infty$, on note cette limite $\displaystyle\int_0^{+\infty} f(x)\,\mathrm{d}x$. La courbe est symétrique par rapport à l'axe des ordonnées, donc on pose :

$$\int_{-\infty}^{+\infty} f(x)\,\mathrm{d}x=2\int_0^{+\infty} f(x)\,\mathrm{d}x$$

On admet qu'une fonction croissante et majorée sur $[0\,;+\infty[$ a une limite finie en $+\infty$.

1. **L'aire est finie.**
   a. Démontrer que $x^2\geqslant2x-1$ pour tout réel $x$. En déduire que, pour tout réel $a\geqslant0$ :

      $$\int_0^a \mathrm{e}^{-x^2}\,\mathrm{d}x\leqslant\dfrac{\mathrm{e}}{2}$$

   b. En déduire que $\displaystyle\int_0^a \mathrm{e}^{-x^2}\,\mathrm{d}x$ a une limite finie quand $a$ tend vers $+\infty$.

   On peut donc poser :

   $$G=\int_{-\infty}^{+\infty} \mathrm{e}^{-x^2}\,\mathrm{d}x$$

2. **Une valeur approchée.** On coupe $[-4\,;4]$ en `n` intervalles de même largeur. En dehors de $[-4\,;4]$, l'aire est négligeable.
   a. Compléter la fonction `aire(n)`, qui renvoie une valeur approchée de $G$ par la méthode des rectangles.

      ```python
      from math import exp

      def aire(n):
          largeur = 8 / n
          s = 0
          for k in range(n):
              x = -4 + k * largeur
              s = s + ............
          return s
      ```

   b. Calculer `aire(1000)`, puis son carré. Que peut-on conjecturer ?
3. **Une colline.** Dans l'espace muni d'un repère orthonormé, on place au-dessus de chaque point $(x\,;y)$ du sol un point de hauteur $z=\mathrm{e}^{-(x^2+y^2)}$. On obtient une colline, de sommet $(0\,;0\,;1)$. On cherche le volume compris entre le sol et cette surface.

   **Volume par tranches.** On coupe un solide en tranches minces, perpendiculaires à un axe. À la hauteur $z$, une tranche d'épaisseur très petite $\Delta z$ a un volume à peu près égal à $S(z)\times\Delta z$, où $S(z)$ est l'aire de la section du solide à cette hauteur. On additionne les tranches, comme les rectangles sous une courbe : on admet que le volume compris entre les hauteurs $z_1$ et $z_2$ est l'intégrale de $S$ de $z_1$ à $z_2$. On admet aussi que cette méthode est valable pour la colline, qui s'étend à l'infini, en prenant la limite des intégrales, et que l'on peut couper selon l'axe que l'on veut.
   a. **Tranches horizontales.** Soit $z$ un réel, $0<z\leqslant1$. Démontrer que la section de la colline à la hauteur $z$ est un disque de rayon $\sqrt{-\ln(z)}$. En déduire que $S(z)=-\pi\ln(z)$.
   b. Vérifier que $z\mapsto z\ln(z)-z$ est une primitive de la fonction $\ln$ sur $]0\,;1]$. En déduire que, pour tout $m$ de $]0\,;1]$ :

      $$\int_m^1 S(z)\,\mathrm{d}z=\pi(1-m+m\ln(m))$$

   c. Déterminer la limite de cette intégrale quand $m$ tend vers $0$. Quel est le volume de la colline ?
4. **Le même volume, coupé autrement.** On fixe un réel $y$ et on coupe la colline par le plan vertical formé des points d'ordonnée $y$.
   a. La section est la région située sous la courbe de la fonction $x\mapsto\mathrm{e}^{-(x^2+y^2)}$. Démontrer que son aire est $\mathrm{e}^{-y^2}\times G$.
   b. En additionnant ces tranches verticales, pour $y$ allant de $-\infty$ à $+\infty$, démontrer que le volume de la colline est $G^2$.
   c. En déduire la valeur exacte de $G$. Comparer avec la question 2).
5. **La courbe en cloche.** Soit $g(x)=\mathrm{e}^{-\frac{x^2}{2}}$.
   a. Vérifier que $g(\sqrt{2}x)=\mathrm{e}^{-x^2}$. La courbe de $g$ s'obtient donc en étirant horizontalement celle de $x\mapsto\mathrm{e}^{-x^2}$, avec le facteur $\sqrt{2}$. On admet que cet étirement multiplie les aires par $\sqrt{2}$. En déduire l'aire totale sous la courbe de $g$. Par quel nombre faut-il multiplier $g$ pour que cette aire soit égale à $1$ ? On obtient la **courbe en cloche** des probabilités.
   b. À l'aide d'une intégration par parties, avec $u(x)=x$ et $v'(x)=x\mathrm{e}^{-x^2}$, démontrer que, pour tout réel $a\geqslant0$ :

      $$\begin{align*} & \int_0^a x^2\mathrm{e}^{-x^2}\,\mathrm{d}x \\ &= -\dfrac{a}{2}\mathrm{e}^{-a^2}+\dfrac{1}{2}\int_0^a \mathrm{e}^{-x^2}\,\mathrm{d}x \end{align*}$$

      En déduire la valeur de $\displaystyle\int_{-\infty}^{+\infty} x^2\mathrm{e}^{-x^2}\,\mathrm{d}x$.
