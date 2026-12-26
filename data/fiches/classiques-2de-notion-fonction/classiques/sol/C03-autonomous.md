L'idée est de remplacer la courbe par de petits segments, dont on calcule la longueur avec le théorème de Pythagore.

1. Pour chaque segment, on trace un triangle rectangle dont un côté est horizontal et l'autre vertical. Le segment est l'hypoténuse.

   De ~A~ à ~B~, on avance de ~1~ et on monte de ~1~ : **$AB=\sqrt{2}\approx1.414$ m**.

   Le point ~C~ a pour ordonnée ~0.5^2=0.25~. De ~A~ à ~C~, on avance de ~0.5~ et on monte de ~0.25~ ; de ~C~ à ~B~, on avance de ~0.5~ et on monte de ~0.75~ :

   $$\begin{align*} AC+CB &= \sqrt{0.5^2+0.25^2}+\sqrt{0.5^2+0.75^2} \\ &= \sqrt{0.3125}+\sqrt{0.8125} \\ &\approx 1.460 \end{align*}$$

   **La ligne brisée ~ACB~ mesure environ ~1.460~ m.**

   Pour quatre segments, les ordonnées sont ~0~, ~0.0625~, ~0.25~, ~0.5625~ et ~1~. On avance de ~0.25~ à chaque fois.

   | segment | on monte de | longueur |
   | --- | --- | --- |
   | $1$ | $0.0625$ | $0.2577$ |
   | $2$ | $0.1875$ | $0.3125$ |
   | $3$ | $0.3125$ | $0.4002$ |
   | $4$ | $0.4375$ | $0.5039$ |

   **La ligne brisée à quatre segments mesure environ ~1.474~ m.**

   Soit ~M~ et ~N~ deux points voisins de la ligne brisée, et ~P~ le point ajouté. Le segment $[MN]$ est remplacé par $[MP]$ et $[PN]$. D'après l'inégalité triangulaire, $MN\leqslant MP+PN$. **La longueur totale ne peut donc pas diminuer.**

2. Les deux points ont pour coordonnées $(x\,;f(x))$ et $(x+p\,;f(x+p))$. Dans le triangle rectangle dont le segment est l'hypoténuse, le côté horizontal mesure ~p~. Le côté vertical mesure ~f(x+p)-f(x)~ si la courbe monte, et l'opposé de ce nombre si elle descend. Deux nombres opposés ont le même carré. D'après le théorème de Pythagore, **la longueur du segment est $\sqrt{p^2+(f(x+p)-f(x))^2}$**.

   Dans le programme, `p` est l'écart entre deux abscisses voisines et `d` la différence des ordonnées.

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

   On exécute `longueur(0, 1, n)`. En arrondissant au millionième :

   | `n` | longueur |
   | --- | --- |
   | $10$ | $1.478197$ |
   | $100$ | $1.478935$ |
   | $1000$ | $1.478943$ |
   | $10000$ | $1.478943$ |

   Au millimètre près, **la rampe semble mesurer ~1.479~ m**. Des décimales qui ne bougent plus sont un bon indice, mais pas une preuve.

3. On note ~O~ l'origine du repère et ~M~ le point de la courbe de ~g~ d'abscisse ~x~. Si ~x=0~, alors ~g(0)=1~, donc ~OM=1~. Sinon, d'après le théorème de Pythagore :

   $$\begin{align*} OM^2 &= x^2+g(x)^2 \\ &= x^2+(1-x^2) \\ &= 1 \end{align*}$$

   Donc ~OM=1~ : la courbe de ~g~ est un arc du cercle de centre ~O~ et de rayon ~1~.

   On note ~J~ et ~K~ les points de la courbe d'abscisses ~0~ et ~0.5~. Le point ~J~ est sur l'axe des ordonnées. On note ~L~ le point de cet axe qui a la même ordonnée que ~K~. Le triangle ~OLK~ est rectangle en ~L~, avec ~LK=0.5~ et ~OK=1~. Donc :

   $$\sin(\widehat{LOK})=\dfrac{LK}{OK}=0.5$$

   L'angle $\widehat{JOK}$ mesure donc ~30~°. Comme ~360/30=12~, **la courbe de ~g~ est un douzième du cercle**.

   Le cercle a pour longueur $2\pi$, donc la courbe de ~g~ a pour longueur $\dfrac{2\pi}{12}=\dfrac{\pi}{6}$. **En multipliant par ~6~, on doit trouver un résultat proche de $\pi\approx3.141593$.** On remplace la fonction `f` par la fonction `g`.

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

   | `n` | `6 * longueur(0, 0.5, n)` |
   | --- | --- |
   | $1$ | $3.105829$ |
   | $10$ | $3.141232$ |
   | $100$ | $3.141589$ |
   | $1000$ | $3.141593$ |

   **Le programme semble juste.** Archimède utilisait déjà cette idée : il a encadré $\pi$ à l'aide de polygones à ~96~ côtés.

4. Dans un escalier à ~n~ marches, chaque marche a une largeur et une hauteur de $\dfrac{1}{n}$ m. La longueur totale est $n\times\dfrac{1}{n}+n\times\dfrac{1}{n}=2$. **L'escalier mesure toujours ~2~ m, même avec un million de marches, alors que le segment $[AB]$ mesure $\sqrt{2}\approx1.414$ m.**

   Les segments des lignes brisées joignent des points de la courbe : ils suivent sa direction. Les segments de l'escalier, eux, sont toujours horizontaux ou verticaux, jamais dans la direction de $[AB]$. **Pour mesurer une courbe, il ne suffit pas d'être tout près d'elle : il faut joindre des points de la courbe par des segments.**
