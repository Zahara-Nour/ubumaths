Pour résoudre une équation sans formule, on peut remplacer une courbe par ses tangentes : c'est la **méthode de Newton**. En quelques étapes, elle donne des dizaines de décimales exactes. Pourquoi va-t-elle si vite ?

**Rappel de la méthode.** On cherche une solution $\alpha$ d'une équation ~f(x)=0~, où ~f~ est une fonction dérivable. On part d'un nombre ~x_0~ proche de $\alpha$. On trace la tangente à la courbe de ~f~ au point d'abscisse ~x_0~ : elle coupe l'axe des abscisses en un point, dont l'abscisse est notée ~x_1~. On recommence à partir de ~x_1~ pour obtenir ~x_2~, et ainsi de suite.

```figure
fenetre: -0.4 ; 3.6 ; -1.7 ; 4.2
axes: oui
graduations: non
taille: moyenne
description: Courbe d'une fonction convexe croissante, qui coupe l'axe des abscisses en α. La tangente au point d'abscisse x₀ coupe l'axe des abscisses en x₁, entre α et x₀.
---
pour i de 0 a 32:
    P[i] = point(i/10, (i/10)^2/2 - 1, visible=faux)
pour i de 0 a 31:
    segment(P[i], P[i+1], couleur="bleu", epaisseur=2)
A = point(3, 3.5, etiquette="aucune", couleur="orange")
B = point(3, 0, etiquette="aucune", couleur="noir")
C = point(1.8333, 0, etiquette="aucune", couleur="orange")
D = point(1.4142, 0, etiquette="aucune", couleur="bleu")
droite(A, C, couleur="orange", epaisseur=2)
segment(A, B, couleur="noir", trait="tirets")
texte(3, -0.35, "x₀", couleur="noir")
texte(2.02, -0.35, "x₁", couleur="noir")
texte(1.25, 0.32, "α", couleur="noir")
```

Pour tout entier naturel ~n~, on note $d_n=x_n-\alpha$ l'**écart** entre ~x_n~ et la solution cherchée.

1. **La formule.** Soit ~n~ un entier naturel. On suppose que $f'(x_n)\neq0$. Écrire une équation de la tangente à la courbe de ~f~ au point d'abscisse ~x_n~, puis démontrer que :

   $$x_{n+1}=x_n-\dfrac{f(x_n)}{f'(x_n)}$$

2. **Observer.** On applique la méthode à l'équation ~x^2-2=0~, dont la solution positive est $\alpha=\sqrt{2}$, en partant de ~x_0=2~.
   a. Démontrer que $x_{n+1}=\dfrac{1}{2}\left(x_n+\dfrac{2}{x_n}\right)$.
   b. Un nombre Python ordinaire n'a qu'environ ~16~ chiffres exacts. Le module `decimal` permet d'en demander plus, ici ~60~. `Decimal(2)` est le nombre ~2~ écrit avec cette précision et `Decimal(2).sqrt()` est sa racine carrée. La fonction `ecarts(n)` affiche les écarts de ~d_0~ à ~d_n~ ; `:.1e` demande une écriture scientifique avec un seul chiffre après le point.

      ```python
      from decimal import Decimal, getcontext
      getcontext().prec = 60

      def ecarts(n):
          r = Decimal(2).sqrt()
          x = Decimal(2)
          for k in range(n + 1):
              print(k, f"{x - r:.1e}")
              x = (x + 2 / x) / 2
      ```

      L'appel `ecarts(6)` donne ces résultats :

      | $n$ | $d_n$ (valeur arrondie) |
      | :-: | :-: |
      | $0$ | $5.9\times10^{-1}$ |
      | $1$ | $8.6\times10^{-2}$ |
      | $2$ | $2.5\times10^{-3}$ |
      | $3$ | $2.1\times10^{-6}$ |
      | $4$ | $1.6\times10^{-12}$ |
      | $5$ | $9.0\times10^{-25}$ |
      | $6$ | $2.9\times10^{-49}$ |

      Un écart de l'ordre de $10^{-p}$ correspond à environ ~p~ décimales exactes. Comment évolue le nombre de décimales exactes d'une étape à la suivante, à partir de ~n=2~ ?
3. **Le théorème.** On considère une fonction ~f~ deux fois dérivable sur un intervalle $[\alpha\,;b]$, avec $f(\alpha)=0$. On suppose qu'il existe deux nombres strictement positifs ~r~ et ~M~ tels que, pour tout ~x~ de $[\alpha\,;b]$ :

   - $f'(x)\geqslant r$ : la courbe monte, avec une pente toujours au moins égale à ~r~ ;
   - $0\leqslant f''(x)\leqslant M$ : ~f~ est convexe, et sa pente n'augmente pas trop vite.

   On choisit un nombre ~a~ de $[\alpha\,;b]$. Le nombre ~f'(a)~ est la pente de la tangente au point d'abscisse ~a~. On note ~c~ l'abscisse du point où cette tangente coupe l'axe des abscisses : ~c~ est le nombre que la méthode de Newton donne à partir de ~a~.
   a. Démontrer que ~f(a)=f'(a)(a-c)~.
   b. En utilisant la position de la courbe par rapport à cette tangente, démontrer que $\alpha\leqslant c$. Démontrer ensuite que $c\leqslant a$.
   c. Pour tout ~x~ de $[\alpha\,;b]$, on pose :

      $$g(x)=f(x)-f(a)-f'(a)(x-a)-\dfrac{M}{2}(x-a)^2$$

      Calculer ~g(a)~, ~g'(x)~, ~g'(a)~ et ~g''(x)~. Démontrer que ~g~ est concave, puis que $g(x)\leqslant0$ pour tout ~x~ de $[\alpha\,;b]$.
   d. En prenant $x=\alpha$, démontrer que :

      $$f'(a)(c-\alpha)\leqslant\dfrac{M}{2}(a-\alpha)^2$$

   e. On pose $K=\dfrac{M}{2r}$. En déduire que :

      $$0\leqslant c-\alpha\leqslant K(a-\alpha)^2$$

   f. On suppose que $K\leqslant1$ et que l'écart $a-\alpha$ est inférieur ou égal à $10^{-p}$, où ~p~ est un entier naturel. Que peut-on dire du nouvel écart $c-\alpha$ ? Expliquer le titre de l'exercice.
4. **Une équation sans formule.** Soit ~h~ la fonction définie sur $\mathbb{R}$ par ~h(x)=e^x+x-3~.
   a. Démontrer que l'équation ~h(x)=0~ a une unique solution $\alpha$ dans l'intervalle $[0\,;1]$. À l'aide de ~h(0.7)~, démontrer que $0.7<\alpha<1$.
   b. Démontrer que, pour tout ~x~ de $[\alpha\,;1]$, $h'(x)\geqslant2$ et $0\leqslant h''(x)\leqslant e$. Quelle valeur de ~K~ peut-on prendre dans la question 3) e) ? Vérifier que ~K<1~.
   c. On applique la méthode de Newton à ~h~ en partant de ~x_0=1~. Démontrer par récurrence que $\alpha\leqslant x_n\leqslant1$ pour tout entier naturel ~n~. En déduire que $0\leqslant d_{n+1}\leqslant d_n^2$.
   d. Démontrer par récurrence que, pour tout entier naturel ~n~ :

      $$d_n\leqslant0.3^{2^n}$$

      L'exposant est ~2^n~ : les premiers majorants sont ~0.3~, ~0.3^2~, ~0.3^4~ et ~0.3^8~.
   e. Avec la calculatrice, en déduire un majorant de ~d_4~, puis un majorant de ~d_5~.
   f. Compléter la fonction `newton(n)`, qui renvoie une valeur approchée de ~x_n~. Avec le module `decimal`, `x.exp()` est l'exponentielle de `x`. Exécuter `newton(5)` et en déduire une valeur approchée de $\alpha$.

      ```python
      from decimal import Decimal, getcontext
      getcontext().prec = 30

      def newton(n):
          x = Decimal(1)
          for k in range(n):
              h = x.exp() + x - 3
              pente = ............
              x = x - h / pente
          return x
      ```

   g. La dichotomie part de l'intervalle $[0\,;1]$, qui contient $\alpha$, et le coupe en deux à chaque étape en gardant la moitié qui contient $\alpha$. Quelle est l'amplitude de l'intervalle après ~n~ étapes ? Avec la calculatrice, trouver combien d'étapes il faut pour que cette amplitude soit inférieure à $1.9\times10^{-17}$. Comparer avec la méthode de Newton.
5. **Quand une hypothèse manque.** On applique la méthode à l'équation ~x^2=0~, dont la solution est $\alpha=0$, en partant de ~x_0=1~.
   a. Démontrer que $x_{n+1}=\dfrac{x_n}{2}$, puis exprimer ~x_n~ en fonction de ~n~.
   b. Par combien l'écart ~d_n~ est-il divisé à chaque étape ? Le nombre de décimales exactes double-t-il ?
   c. Quelle hypothèse de la question 3) n'est pas vérifiée par la fonction carré sur $[0\,;1]$ ?
