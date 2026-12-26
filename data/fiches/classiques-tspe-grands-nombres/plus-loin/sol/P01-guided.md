On compte les écarts en nombre d'écarts types, puis on regarde comment la hauteur des rectangles change d'une valeur à la suivante : cela donne une équation différentielle, dont la solution est la courbe en cloche.

1.
   a. On écrit $Z=\dfrac{1}{\sigma}S-\dfrac{\mu}{\sigma}$. Par linéarité de l'espérance :

      $$E(Z)=\dfrac{1}{\sigma}E(S)-\dfrac{\mu}{\sigma}=\dfrac{\mu}{\sigma}-\dfrac{\mu}{\sigma}=0$$

      Ajouter une constante ne change pas la variance, et multiplier par une constante multiplie la variance par le carré de cette constante :

      $$V(Z)=\dfrac{1}{\sigma^2}V(S)=\dfrac{\sigma^2}{\sigma^2}=1$$

      **Donc $E(Z)=0$ et $V(Z)=1$.**

   b. On applique l'inégalité de Bienaymé-Tchebychev à ~Z~, d'espérance ~0~ et de variance ~1~, avec $\delta=t$, qui est strictement positif :

      $$P(|Z-0|\geqslant t)\leqslant\dfrac{V(Z)}{t^2}=\dfrac{1}{t^2}$$

   c. L'évènement $\{|Z|<t\}$ est le contraire de $\{|Z|\geqslant t\}$, donc $P(|Z|<t)\geqslant1-\dfrac{1}{t^2}$. **On obtient les minorants ~0~ pour ~t=1~, $\dfrac{3}{4}=0.75$ pour ~t=2~ et $\dfrac{8}{9}\approx0.889$ pour ~t=3~.** Pour ~t=1~, on n'apprend rien.

2.
   a. On répète ~2m~ fois, de façon identique et indépendante, une épreuve à deux issues, et ~S~ compte les piles, de probabilité $\dfrac{1}{2}$. Donc **~S~ suit la loi $\mathcal{B}\left(2m\,;\dfrac{1}{2}\right)$**. Son espérance et sa variance sont :

      $$\begin{align*} \mu &= 2m\times\dfrac{1}{2}=m \\ \sigma^2 &= 2m\times\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{m}{2} \end{align*}$$

      **Donc $\mu=m$ et $m=2\sigma^2$.**

   b. Les centres de deux rectangles voisins sont distants de $\dfrac{k+1-\mu}{\sigma}-\dfrac{k-\mu}{\sigma}=\dfrac{1}{\sigma}$. C'est exactement la largeur d'un rectangle : chacun s'arrête à une demi-largeur de son centre, là où le suivant commence.

      La hauteur est l'aire divisée par la largeur : $P(S=k)\div\dfrac{1}{\sigma}=\sigma P(S=k)$.

      L'aire totale est la somme des $P(S=k)$ pour toutes les valeurs ~k~ de ~S~ : **elle vaut ~1~.**

   c. Ici ~2m=100~, donc ~m=50~, $\sigma^2=25$ et $\sigma=5$. La calculatrice donne :

      | $k$ | $50$ | $55$ | $60$ |
      | --- | --- | --- | --- |
      | Abscisse du centre | $0$ | $1$ | $2$ |
      | Hauteur $5\times P(S=k)$ | $0.3979$ | $0.2424$ | $0.0542$ |

3.
   a. Pour tout entier ~k~ de ~0~ à ~2m~, $P(S=k)=\binom{2m}{k}\times\dfrac{1}{2^{2m}}$. Dans le quotient, les puissances de ~2~ et $(2m)!$ se simplifient :

      $$\begin{align*} \dfrac{P(S=m+j+1)}{P(S=m+j)} &= \dfrac{(m+j)!\times(m-j)!}{(m+j+1)!\times(m-j-1)!} \\ &= \dfrac{m-j}{m+j+1} \end{align*}$$

      En effet, $(m+j+1)!=(m+j+1)\times(m+j)!$ et $(m-j)!=(m-j)\times(m-j-1)!$.

   b. Les hauteurs sont proportionnelles aux probabilités : le quotient $\dfrac{y_2}{y_1}$ est celui de la question 3) a). Donc :

      $$\begin{align*} \dfrac{y_2-y_1}{y_1} &= \dfrac{y_2}{y_1}-1 \\ &= \dfrac{m-j-(m+j+1)}{m+j+1} \\ &= -\dfrac{2j+1}{m+j+1} \end{align*}$$

   c. Diviser par $\dfrac{1}{\sigma}$, c'est multiplier par $\sigma$. On remplace ensuite ~j~ par $z\sigma$ et ~m~ par $2\sigma^2$ :

      $$-\sigma\times\dfrac{2j+1}{m+j+1}=-\dfrac{\sigma(2z\sigma+1)}{2\sigma^2+z\sigma+1}$$

   d. On divise le numérateur et le dénominateur par $\sigma^2$ :

      $$-\dfrac{\sigma(2z\sigma+1)}{2\sigma^2+z\sigma+1}=-\dfrac{2z+\dfrac{1}{\sigma}}{2+\dfrac{z}{\sigma}+\dfrac{1}{\sigma^2}}$$

      Quand $\sigma$ tend vers $+\infty$, avec ~z~ fixé, $\dfrac{1}{\sigma}$, $\dfrac{z}{\sigma}$ et $\dfrac{1}{\sigma^2}$ tendent vers ~0~. Par quotient, **la limite est $-\dfrac{2z}{2}=-z$**.

4.
   a. La fonction ~g~ est dérivable, comme produit de fonctions dérivables. La dérivée de $z\mapsto e^{\frac{z^2}{2}}$ est $z\mapsto ze^{\frac{z^2}{2}}$. Donc :

      $$\begin{align*} g'(z) &= f'(z)e^{\frac{z^2}{2}}+f(z)\times ze^{\frac{z^2}{2}} \\ &= (-zf(z)+zf(z))e^{\frac{z^2}{2}} \\ &= 0 \end{align*}$$

      La dérivée de ~g~ est nulle sur l'intervalle $\mathbb{R}$ : **~g~ est constante**.

   b. On note ~C~ cette constante. Pour tout réel ~z~, $f(z)e^{\frac{z^2}{2}}=C$, et on multiplie par $e^{-\frac{z^2}{2}}$ : **$f(z)=Ce^{-\frac{z^2}{2}}$**. Comme ~f~ est strictement positive, $C=f(0)>0$.

   c. On obtient :

      $$\begin{align*} f(0) &= \dfrac{1}{\sqrt{2\pi}}\approx0.3989 \\ f(1) &= \dfrac{1}{\sqrt{2\pi}}e^{-\frac{1}{2}}\approx0.2420 \\ f(2) &= \dfrac{1}{\sqrt{2\pi}}e^{-2}\approx0.0540 \end{align*}$$

      Les rectangles de la question 2) c) ont pour hauteurs ~0.3979~, ~0.2424~ et ~0.0542~. **Avec ~100~ lancers, l'écart ne dépasse pas ~0.001~.**

   d. Pour tout réel ~z~, $f(-z)=f(z)$, car $(-z)^2=z^2$ : **~f~ est paire**, et sa courbe est symétrique par rapport à l'axe des ordonnées.

      Quand ~z~ tend vers $+\infty$ ou vers $-\infty$, $-\dfrac{z^2}{2}$ tend vers $-\infty$. Par composition avec l'exponentielle, **~f~ tend vers ~0~ en $+\infty$ et en $-\infty$**.

      Comme $f'(z)=-zf(z)$ et $f(z)>0$, le nombre $f'(z)$ a le signe de $-z$. **~f~ est croissante sur $]-\infty\,;0]$, puis décroissante sur $[0\,;+\infty[$.** Son maximum est $f(0)\approx0.3989$.

      On dérive le produit $f'(z)=-zf(z)$ :

      $$\begin{align*} f''(z) &= -f(z)-zf'(z) \\ &= -f(z)+z^2f(z) \\ &= (z^2-1)f(z) \end{align*}$$

      Comme $f(z)>0$, $f''(z)$ a le signe de $z^2-1$. Il change de signe en ~-1~ et en ~1~ : **la courbe a deux points d'inflexion, d'abscisses ~-1~ et ~1~.** La fonction ~f~ est concave entre eux, convexe à l'extérieur.

      ```courbe
      x: -4 ; 4
      y: 0 ; 0.5
      grille: 1 ; 0.1
      f(x) = e^(-x^2/2)/sqrt(2*pi)   bleu
      points: A(-1 ; 0.242), B(1 ; 0.242)
      taille: moyenne
      description: La courbe en cloche de la fonction f, symétrique par rapport à l'axe des ordonnées. Elle monte de 0 jusqu'à 0.4 environ en 0, puis redescend vers 0. Les points d'inflexion A et B ont pour abscisses -1 et 1.
      ```

5.
   a. L'intervalle est découpé en ~10000~ parts égales, et chaque rectangle a pour aire sa hauteur `f(z)` multipliée par sa largeur :

      ```python
      from math import exp, pi, sqrt

      def f(z):
          return exp(-z**2/2) / sqrt(2*pi)

      def aire(a, b):
          largeur = (b - a) / 10000
          somme = 0
          for i in range(10000):
              z = a + i*largeur
              somme = somme + f(z)*largeur
          return somme
      ```

   b. Le programme donne, à côté des minorants de Bienaymé-Tchebychev :

      | $t$ | $1$ | $1.96$ | $2$ | $3$ |
      | --- | --- | --- | --- | --- |
      | Aire entre $-t$ et $t$ | $0.6827$ | $0.9500$ | $0.9545$ | $0.9973$ |
      | Minorant $1-\dfrac{1}{t^2}$ | $0$ | $0.7397$ | $0.75$ | $0.8889$ |

      **Pour une somme de nombreuses variables, la probabilité de rester près de la moyenne est bien plus grande que ce que garantit l'inégalité.** L'inégalité vaut pour toutes les lois et pour tout ~n~ : c'est pour cela qu'elle est moins précise.

6.
   a. Pour un dé, l'espérance est $\dfrac{21}{6}=\dfrac{7}{2}$ et la variance est :

      $$\dfrac{1^2+2^2+\ldots+6^2}{6}-\left(\dfrac{7}{2}\right)^2=\dfrac{91}{6}-\dfrac{49}{4}=\dfrac{35}{12}$$

      Par linéarité, l'espérance de la somme est $100\times\dfrac{7}{2}=350$. Les lancers sont indépendants, donc les variances s'ajoutent : $V(S_{100})=100\times\dfrac{35}{12}=\dfrac{875}{3}$. **L'espérance est ~350~ et l'écart type est $\sqrt{\dfrac{875}{3}}\approx17.08$.**

   b. On applique l'inégalité à $S_{100}$, d'espérance ~350~ et de variance $\dfrac{875}{3}$, avec $\delta=30$ :

      $$P(|S_{100}-350|\geqslant30)\leqslant\dfrac{875}{3\times30^2}\approx0.324$$

   c. On divise l'écart par l'écart type : $30\div\sqrt{\dfrac{875}{3}}\approx1.757$. S'écarter de ~350~ d'au moins ~30~, c'est donc avoir $|Z_{100}|\geqslant1.757$, environ. L'aire entre ~-1.757~ et ~1.757~ est environ ~0.921~, et :

      $$P(|S_{100}-350|\geqslant30)\approx1-0.921=0.079$$

      **Le théorème donne ~0.079~, tout près de la valeur exacte, ~0.084~.** L'inégalité donnait seulement « au plus ~0.324~ ».

      On peut même expliquer le petit écart. Le rectangle de la somme ~380~ commence à ~379.5~, une demi-largeur avant son centre. En remplaçant ~30~ par ~29.5~, le même calcul donne environ ~0.084~.

   d. $S_n$ compte les succès de ~n~ épreuves identiques et indépendantes, donc $S_n$ suit la loi $\mathcal{B}(n\,;p)$ : $\mu_n=np$ et $\sigma_n=\sqrt{np(1-p)}$. On divise le numérateur et le dénominateur de $Z_n$ par ~n~ :

      $$Z_n=\dfrac{S_n-np}{\sqrt{np(1-p)}}=\dfrac{\dfrac{S_n}{n}-p}{\sqrt{\dfrac{np(1-p)}{n^2}}}=\dfrac{F_n-p}{\sqrt{\dfrac{p(1-p)}{n}}}$$

   e. On a $\dfrac{1}{4}-p(1-p)=p^2-p+\dfrac{1}{4}=\left(p-\dfrac{1}{2}\right)^2\geqslant0$, donc **$p(1-p)\leqslant\dfrac{1}{4}$**.

      On note $r=\sqrt{\dfrac{p(1-p)}{n}}$. L'évènement $\{|F_n-p|\leqslant\delta\}$ est $\left\{|Z_n|\leqslant\dfrac{\delta}{r}\right\}$. D'après la question 5) b), l'aire entre ~-1.96~ et ~1.96~ est environ ~0.95~. Il suffit donc que $\dfrac{\delta}{r}\geqslant1.96$, c'est-à-dire $1.96r\leqslant\delta$.

      Or $p(1-p)\leqslant\dfrac{1}{4}$, donc $r\leqslant\dfrac{1}{2\sqrt{n}}$ et $1.96r\leqslant\dfrac{0.98}{\sqrt{n}}$. Il suffit que $\dfrac{0.98}{\sqrt{n}}\leqslant\delta$, soit $\sqrt{n}\geqslant\dfrac{0.98}{\delta}$. **En élevant au carré des nombres positifs : $n\geqslant\left(\dfrac{0.98}{\delta}\right)^2$.**

   f. $\left(\dfrac{0.98}{0.03}\right)^2\approx1067.1$ : **il suffit d'interroger ~1068~ personnes.**

      Avec l'inégalité de Bienaymé-Tchebychev, la variance de $F_n$ est $\dfrac{p(1-p)}{n}\leqslant\dfrac{1}{4n}$, donc :

      $$P(|F_n-p|\geqslant0.03)\leqslant\dfrac{1}{4n\times0.03^2}$$

      Ce majorant est inférieur ou égal à ~0.05~ quand $n\geqslant\dfrac{1}{4\times0.05\times0.03^2}\approx5555.6$, soit ~5556~ personnes. **Le théorème central limite divise la taille du sondage par plus de ~5~.** C'est pourquoi beaucoup de sondages interrogent environ ~1000~ personnes. En échange, le résultat est une valeur approchée, valable pour ~n~ grand, et non une garantie.
