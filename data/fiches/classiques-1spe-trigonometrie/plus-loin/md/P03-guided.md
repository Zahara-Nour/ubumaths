Comment calculer $\sin0.5$ avec seulement des additions, des multiplications et des divisions ? On remplace la fonction sinus par des **polynômes**, des sommes de termes comme ~x~, ~x^3~ ou ~x^5~. En Inde, l'école du Kerala connaissait déjà ces sommes, attribuées à Madhava (vers 1400), plus de deux siècles avant Newton. Tous les angles sont en radians, sauf mention contraire.

Source : K. Plofker, Mathematics in India, 2009.

**Ce que l'on admet.** Les fonctions sinus et cosinus sont dérivables sur $\mathbb{R}$. La dérivée de la fonction sinus est la fonction cosinus ; la dérivée de la fonction cosinus est l'**opposé** de la fonction sinus.

*Exemple.* Si $f(x)=3\sin x+\cos x$, alors $f'(x)=3\cos x-\sin x$.

**Un principe**, que l'on démontre à la question 1) b). Si ~f~ est dérivable sur $[0\,;+\infty[$, si ~f(0)=0~ et si ~f'(x)>=0~ pour tout ~x>=0~, alors ~f(x)>=0~ pour tout ~x>=0~.

1. Les outils.
   a. Pour s'entraîner : dériver $u(x)=x-\sin x$ et $v(x)=\cos x+x^2$.
   b. Démontrer le principe, en utilisant le sens de variation de ~f~.
2. L'escalier. Chaque inégalité sert à démontrer la suivante. Dans cette question, ~x>=0~. Sur la figure, $C$ est la courbe de la fonction sinus ; $C_1$, $C_3$ et $C_5$ sont celles des polynômes ~x~, $x-\dfrac{x^3}{6}$ et $x-\dfrac{x^3}{6}+\dfrac{x^5}{120}$.

   ```courbe
   x: 0 ; 4
   y: -2 ; 3
   grille: 1 ; 1
   f(x) = sin(x)   bleu   nom=C
   g(x) = x   vert pointillé   nom=C_1
   h(x) = x - x^3/6   orange   nom=C_3
   k(x) = x - x^3/6 + x^5/120   violet pointillé   nom=C_5
   taille: moyenne
   description: Pour x entre 0 et 4, la courbe de la fonction sinus (bleu) et celles de trois polynômes : x (vert), x − x³/6 (orange) et x − x³/6 + x⁵/120 (violet). Les quatre courbes sont presque confondues près de 0, puis s'écartent.
   ```

   a. Appliquer le principe à $f(x)=x-\sin x$. En déduire que $\sin x\leqslant x$.
   b. Appliquer le principe à $f(x)=\cos x-1+\dfrac{x^2}{2}$. En déduire que $\cos x\geqslant1-\dfrac{x^2}{2}$.
   c. Démontrer de même que $\sin x\geqslant x-\dfrac{x^3}{6}$.
   d. Démontrer que $\cos x\leqslant1-\dfrac{x^2}{2}+\dfrac{x^4}{24}$, puis que :

      $$x-\dfrac{x^3}{6}\leqslant\sin x\leqslant x-\dfrac{x^3}{6}+\dfrac{x^5}{120}$$

3. Des valeurs approchées, sans la touche sinus.
   a. Encadrer $\sin0.5$ par deux nombres à six décimales.
   b. Convertir $10^\circ$ en radians, puis calculer $x-\dfrac{x^3}{6}$ pour cette valeur de ~x~. Majorer l'erreur commise quand on remplace $\sin10^\circ$ par ce résultat.
4. Continuer l'escalier. Les trois premiers termes sont ~x~, $-\dfrac{x^3}{6}$ et $\dfrac{x^5}{120}$. On les obtient tous, et les suivants, en posant $t_0=x$ et, pour tout entier naturel ~k~ :

   $$t_{k+1}=-t_k\times\dfrac{x^2}{(2k+2)(2k+3)}$$

   a. Vérifier que l'on retrouve bien $t_1$ et $t_2$, puis calculer $t_3$.
   b. La fonction Python `sinus(x, n)` doit renvoyer la somme des ~n~ premiers termes, de $t_0$ à $t_{n-1}$. Compléter les pointillés.

      ```python
      def sinus(x, n):
          t = x
          s = x
          for k in range(n - 1):
              t = ............
              s = ............
          return s
      ```

   c. **On admet** que l'escalier continue sans fin : pour tout ~x>=0~, quand on s'arrête après ~n~ termes, l'erreur est au plus égale à la valeur absolue du premier terme négligé, $t_n$. Calculer $t_4$ et $t_5$ pour ~x=1~. Combien de termes suffisent pour garantir $\sin1$ à ~10^{-6}~ près ? Donner cette valeur approchée.
   d. Justifier que $\sin2=\sin(\pi-2)$. Avec cinq termes, comparer l'erreur garantie pour ~x=2~ et pour $x=\pi-2$. Quel est l'intérêt de se ramener à un nombre de $\left[0\,;\dfrac{\pi}{2}\right]$ ?
