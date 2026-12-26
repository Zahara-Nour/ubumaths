On regarde comment la hauteur des rectangles change d'une valeur à la suivante : cela donne une équation différentielle, dont la solution est la courbe en cloche. On remplace ensuite des probabilités par des aires sous cette courbe.

1. **Les paramètres.** ~S~ compte les piles dans ~2m~ épreuves identiques et indépendantes, donc ~S~ suit la loi $\mathcal{B}\left(2m\,;\dfrac{1}{2}\right)$. Ainsi **$\mu=2m\times\dfrac{1}{2}=m$ et $\sigma^2=2m\times\dfrac{1}{4}=\dfrac{m}{2}$**, donc $m=2\sigma^2$. La hauteur d'un rectangle est son aire divisée par sa largeur $\dfrac{1}{\sigma}$ : **c'est $\sigma P(S=k)$**.

   **La variation relative.** Les hauteurs $y_1$ et $y_2$ sont proportionnelles aux probabilités, donc le quotient $\dfrac{y_2}{y_1}$ est celui de l'énoncé :

   $$\begin{align*} \dfrac{y_2-y_1}{y_1} &= \dfrac{y_2}{y_1}-1 \\ &= \dfrac{m-j-(m+j+1)}{m+j+1} \\ &= -\dfrac{2j+1}{m+j+1} \end{align*}$$

   Diviser par le pas $\dfrac{1}{\sigma}$, c'est multiplier par $\sigma$. On remplace ~j~ par $z\sigma$ et ~m~ par $2\sigma^2$. On obtient :

   $$-\dfrac{\sigma(2z\sigma+1)}{2\sigma^2+z\sigma+1}=-\dfrac{2z+\dfrac{1}{\sigma}}{2+\dfrac{z}{\sigma}+\dfrac{1}{\sigma^2}}$$

   La dernière écriture vient d'une division du numérateur et du dénominateur par $\sigma^2$. Quand $\sigma$ tend vers $+\infty$, avec ~z~ fixé, $\dfrac{1}{\sigma}$, $\dfrac{z}{\sigma}$ et $\dfrac{1}{\sigma^2}$ tendent vers ~0~. Par quotient, **la limite est $-\dfrac{2z}{2}=-z$**.

2. **La résolution.** La fonction ~g~ est dérivable, comme produit de fonctions dérivables. La dérivée de $z\mapsto e^{\frac{z^2}{2}}$ est $z\mapsto ze^{\frac{z^2}{2}}$. Donc :

   $$\begin{align*} g'(z) &= f'(z)e^{\frac{z^2}{2}}+f(z)\times ze^{\frac{z^2}{2}} \\ &= (-zf(z)+zf(z))e^{\frac{z^2}{2}} \\ &= 0 \end{align*}$$

   La dérivée de ~g~ est nulle sur l'intervalle $\mathbb{R}$, donc ~g~ est constante, égale à un réel ~C~, et $f(z)=Ce^{-\frac{z^2}{2}}$. Comme ~f~ est strictement positive, $C=f(0)>0$. Réciproquement, si $f(z)=Ce^{-\frac{z^2}{2}}$ avec ~C>0~, alors ~f~ est strictement positive et $f'(z)=-zf(z)$. **Les fonctions possibles sont les fonctions $z\mapsto Ce^{-\frac{z^2}{2}}$, avec ~C>0~.** La condition sur l'aire donne $f(z)=\dfrac{1}{\sqrt{2\pi}}e^{-\frac{z^2}{2}}$.

   **L'étude.** Comme $(-z)^2=z^2$, **~f~ est paire**. Quand ~z~ tend vers $+\infty$ ou vers $-\infty$, $-\dfrac{z^2}{2}$ tend vers $-\infty$, donc, par composition avec l'exponentielle, **$f(z)$ tend vers ~0~**.

   Le nombre $f'(z)=-zf(z)$ a le signe de $-z$. **~f~ est croissante sur $]-\infty\,;0]$, puis décroissante sur $[0\,;+\infty[$**, de maximum $f(0)$.

   $$\begin{align*} f''(z) &= -f(z)-zf'(z) \\ &= (z^2-1)f(z) \end{align*}$$

   $f''(z)$ a le signe de $z^2-1$, qui change de signe en ~-1~ et en ~1~. **La courbe a deux points d'inflexion, d'abscisses ~-1~ et ~1~.**

   ```courbe
   x: -4 ; 4
   y: 0 ; 0.5
   grille: 1 ; 0.1
   f(x) = e^(-x^2/2)/sqrt(2*pi)   bleu
   points: A(-1 ; 0.242), B(1 ; 0.242)
   taille: moyenne
   description: La courbe en cloche de la fonction f, symétrique par rapport à l'axe des ordonnées. Elle monte de 0 jusqu'à 0.4 environ en 0, puis redescend vers 0. Les points d'inflexion A et B ont pour abscisses -1 et 1.
   ```

   **Cent lancers.** Ici $\mu=50$ et $\sigma=5$. Les abscisses ~0~, ~1~ et ~2~ correspondent à $50$, $55$ et $60$ piles. La calculatrice donne :

   | $k$ | $50$ | $55$ | $60$ |
   | --- | --- | --- | --- |
   | Abscisse $z$ | $0$ | $1$ | $2$ |
   | Hauteur $5\times P(S=k)$ | $0.3979$ | $0.2424$ | $0.0542$ |
   | $f(z)$ | $0.3989$ | $0.2420$ | $0.0540$ |

   **L'écart ne dépasse pas ~0.001~.**

3. **Le programme.** Chaque rectangle a pour aire sa hauteur `f(z)` multipliée par sa largeur :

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

   **L'écart type.** Pour un dé, l'espérance est $\dfrac{21}{6}=\dfrac{7}{2}$ et la variance est $\dfrac{91}{6}-\left(\dfrac{7}{2}\right)^2=\dfrac{35}{12}$. On note $S_{100}$ la somme des ~100~ dés. Par linéarité, son espérance est $100\times\dfrac{7}{2}=350$. Les lancers sont indépendants, donc les variances s'ajoutent : $V(S_{100})=100\times\dfrac{35}{12}=\dfrac{875}{3}$. **L'écart type est $\sqrt{\dfrac{875}{3}}\approx17.08$.**

   **Le théorème.** Comme $30\div\sqrt{\dfrac{875}{3}}\approx1.757$, s'écarter de ~350~ d'au moins ~30~, c'est avoir $|Z_{100}|\geqslant1.757$, environ. L'appel `aire(-1.757, 1.757)` donne environ ~0.921~, donc :

   $$P(|S_{100}-350|\geqslant30)\approx1-0.921=0.079$$

   **Le majorant.** On applique l'inégalité de Bienaymé-Tchebychev à $S_{100}$, d'espérance ~350~ et de variance $\dfrac{875}{3}$, avec $\delta=30$ :

   $$P(|S_{100}-350|\geqslant30)\leqslant\dfrac{875}{3\times30^2}\approx0.324$$

   **Le théorème donne ~0.079~, tout près de la valeur exacte, ~0.084~. L'inégalité dit seulement « au plus ~0.324~ » : elle est vraie, mais peu précise.**

4. **Avec le théorème.** On note $X_i=1$ si la personne numéro ~i~ est favorable, $X_i=0$ sinon. La somme $S_n$ des $X_i$ suit la loi $\mathcal{B}(n\,;p)$, donc $\mu_n=np$ et $\sigma_n=\sqrt{np(1-p)}$. Comme $F_n=\dfrac{S_n}{n}$, on divise le numérateur et le dénominateur de $Z_n$ par ~n~ :

   $$Z_n=\dfrac{S_n-np}{\sqrt{np(1-p)}}=\dfrac{F_n-p}{r}$$

   où $r=\sqrt{\dfrac{p(1-p)}{n}}$. L'évènement $\{|F_n-p|\leqslant0.03\}$ est donc $\left\{|Z_n|\leqslant\dfrac{0.03}{r}\right\}$. Pour que sa probabilité soit d'au moins ~0.95~ environ, il suffit que $\dfrac{0.03}{r}\geqslant1.96$, c'est-à-dire $1.96r\leqslant0.03$.

   On ne connaît pas ~p~, mais $\dfrac{1}{4}-p(1-p)=\left(p-\dfrac{1}{2}\right)^2\geqslant0$, donc $p(1-p)\leqslant\dfrac{1}{4}$ et $r\leqslant\dfrac{1}{2\sqrt{n}}$. Il suffit donc que $\dfrac{0.98}{\sqrt{n}}\leqslant0.03$, soit :

   $$n\geqslant\left(\dfrac{0.98}{0.03}\right)^2\approx1067.1$$

   **Interroger ~1068~ personnes suffit.**

   **Avec l'inégalité.** La variance de $F_n$ est $\dfrac{p(1-p)}{n}\leqslant\dfrac{1}{4n}$, donc :

   $$P(|F_n-p|\geqslant0.03)\leqslant\dfrac{1}{4n\times0.03^2}$$

   Ce majorant est inférieur ou égal à ~0.05~ quand $n\geqslant\dfrac{1}{4\times0.05\times0.03^2}\approx5555.6$, soit ~5556~ personnes. **Le théorème central limite divise la taille du sondage par plus de ~5~.** En échange, le résultat est une valeur approchée, valable pour ~n~ grand, et non une garantie.
