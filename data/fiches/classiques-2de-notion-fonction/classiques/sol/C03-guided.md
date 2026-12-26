L'idée est de remplacer la courbe par de petits segments, dont on calcule la longueur avec le théorème de Pythagore.

1. Pour chaque segment, on trace un triangle rectangle dont un côté est horizontal et l'autre vertical. Le segment est l'hypoténuse.
   a. De ~A~ à ~B~, on avance de ~1~ et on monte de ~1~. Donc ~AB^2=1^2+1^2=2~ et **$AB=\sqrt{2}\approx1.414$ m**.
   b. Le point ~C~ a pour ordonnée ~0.5^2=0.25~.

      De ~A~ à ~C~, on avance de ~0.5~ et on monte de ~0.25~ :

      $$\begin{align*} AC &= \sqrt{0.5^2+0.25^2} \\ &= \sqrt{0.3125} \\ &\approx 0.5590 \end{align*}$$

      De ~C~ à ~B~, on avance de ~0.5~ et on monte de ~0.75~ :

      $$\begin{align*} CB &= \sqrt{0.5^2+0.75^2} \\ &= \sqrt{0.8125} \\ &\approx 0.9014 \end{align*}$$

      **La ligne brisée ~ACB~ mesure environ ~1.460~ m.**

   c. Les ordonnées sont ~0~, ~0.0625~, ~0.25~, ~0.5625~ et ~1~. On avance de ~0.25~ à chaque fois.

      | segment | on monte de | longueur |
      | --- | --- | --- |
      | $1$ | $0.0625$ | $0.2577$ |
      | $2$ | $0.1875$ | $0.3125$ |
      | $3$ | $0.3125$ | $0.4002$ |
      | $4$ | $0.4375$ | $0.5039$ |

      Par exemple, la première longueur est $\sqrt{0.25^2+0.0625^2}\approx0.2577$. En ajoutant les quatre longueurs, on trouve **environ ~1.474~ m**.

2.
   a. Soit ~M~ et ~N~ deux points voisins de la ligne brisée, et ~P~ le point ajouté. Le segment $[MN]$ est remplacé par les segments $[MP]$ et $[PN]$. D'après l'inégalité triangulaire, $MN\leqslant MP+PN$. Les autres segments ne changent pas. **La longueur totale ne peut donc pas diminuer.**
   b. Les trois longueurs trouvées, ~1.414~, ~1.460~ et ~1.474~, sont plus petites que celle de la rampe. **La rampe mesure donc plus de ~1.47~ m**, et il faut prendre plus de segments pour s'approcher de sa longueur.

3.
   a. Les deux points ont pour coordonnées $(x\,;f(x))$ et $(x+p\,;f(x+p))$. On trace le triangle rectangle dont le segment est l'hypoténuse. Le côté horizontal mesure ~p~. Si la courbe monte entre les deux points, le côté vertical mesure ~f(x+p)-f(x)~. D'après le théorème de Pythagore, le carré de la longueur cherchée est ~p^2+(f(x+p)-f(x))^2~. **La longueur est donc $\sqrt{p^2+(f(x+p)-f(x))^2}$.**
   b. **Oui.** Si la courbe descend, ~f(x+p)-f(x)~ est négatif et le côté vertical mesure ~f(x)-f(x+p)~. Ces deux nombres sont opposés, donc ils ont le même carré : la formule ne change pas.

4.
   a. La variable `p` est l'écart entre les abscisses de deux points voisins. Au premier tour, `k` vaut `0` et `x` vaut `a`. Au dernier tour, `k` vaut `n - 1` et `x` vaut `b - p` : c'est l'abscisse de l'avant-dernier point.
   b. La variable `d` est la différence des ordonnées de deux points voisins.

      ```python
      from math import sqrt

      def f(x):
          return x**2

      def longueur(a, b, n):
          p = (b - a) / n
          total = 0
          for k in range(n):
              x = a + k * p
              d = f(x + p) - f(x)
              total = total + sqrt(p**2 + d**2)
          return total
      ```

   c. On obtient, en arrondissant au millionième :

      | `n` | longueur |
      | --- | --- |
      | $1$ | $1.414214$ |
      | $10$ | $1.478197$ |
      | $100$ | $1.478935$ |
      | $1000$ | $1.478943$ |
      | $10000$ | $1.478943$ |

      Au millimètre près, **la rampe semble mesurer ~1.479~ m**. Les décimales ne bougent plus entre ~1000~ et ~10000~ segments. C'est un bon indice, mais ce n'est pas une preuve.

5.
   a. Le point ~M~ a pour coordonnées $(x\,;g(x))$. Si ~x=0~, alors ~g(0)=1~, donc ~OM=1~. Sinon, dans le triangle rectangle dont $[OM]$ est l'hypoténuse, les autres côtés mesurent ~x~ et ~g(x)~ :

      $$\begin{align*} OM^2 &= x^2+g(x)^2 \\ &= x^2+(1-x^2) \\ &= 1 \end{align*}$$

      Donc ~OM=1~. **La courbe de ~g~ est sur le cercle de centre ~O~ et de rayon ~1~ : c'est un arc de cercle.**

   b. Le point ~J~ a pour coordonnées $(0\,;1)$ : il est sur l'axe des ordonnées. On note ~L~ le point de cet axe qui a la même ordonnée que ~K~. Le triangle ~OLK~ est rectangle en ~L~, avec ~LK=0.5~ et ~OK=1~. Donc :

      $$\sin(\widehat{LOK})=\dfrac{LK}{OK}=0.5$$

      La calculatrice donne ~30~°. L'angle $\widehat{JOK}$ est le même angle : **il mesure ~30~°**.

      Un tour complet mesure ~360~°, et ~360/30=12~. La courbe de ~g~ est donc un douzième du cercle. Le cercle de rayon ~1~ a pour longueur $2\pi$, donc **la courbe de ~g~ a pour longueur $\dfrac{2\pi}{12}=\dfrac{\pi}{6}$**.

   c. Si le programme est juste, six fois le résultat doit être proche de $\pi\approx3.141593$. On remplace la fonction `f` par la fonction `g`.

      ```python
      from math import sqrt

      def g(x):
          return sqrt(1 - x**2)

      def longueur(a, b, n):
          p = (b - a) / n
          total = 0
          for k in range(n):
              x = a + k * p
              d = g(x + p) - g(x)
              total = total + sqrt(p**2 + d**2)
          return total
      ```

      On obtient, en arrondissant au millionième :

      | `n` | `6 * longueur(0, 0.5, n)` |
      | --- | --- |
      | $1$ | $3.105829$ |
      | $10$ | $3.141232$ |
      | $100$ | $3.141589$ |
      | $1000$ | $3.141593$ |

      **Les résultats s'approchent de $\pi$ : le programme semble juste.** Archimède utilisait déjà cette idée : il a encadré $\pi$ à l'aide de polygones à ~96~ côtés.

6.
   a. Chaque marche a une largeur de $\dfrac{1}{4}$ m et une hauteur de $\dfrac{1}{4}$ m. Les ~4~ largeurs font ~1~ m en tout, les ~4~ hauteurs aussi : **l'escalier à ~4~ marches mesure ~2~ m**.

      Avec ~n~ marches, on trouve encore $n\times\dfrac{1}{n}+n\times\dfrac{1}{n}=2$. **Tous ces escaliers mesurent ~2~ m.**

   b. **Non.** L'escalier à un million de marches mesure encore ~2~ m, alors que le segment $[AB]$ mesure $\sqrt{2}\approx1.414$ m.
   c. Les segments des lignes brisées joignent des points de la courbe : ils suivent sa direction. Les segments de l'escalier, eux, sont toujours horizontaux ou verticaux, jamais dans la direction de $[AB]$. **Pour mesurer une courbe, il ne suffit pas d'être tout près d'elle : il faut joindre des points de la courbe par des segments.**
