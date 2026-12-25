La règle de calcul est très simple. Pourtant, selon la valeur de ~r~, la suite se stabilise, alterne entre plusieurs valeurs ou devient impossible à prévoir.

1.
   a. Pour tout réel ~x~ :

      $$\begin{align*} \left(x-\dfrac{1}{2}\right)^2 &= x^2-x+\dfrac{1}{4} \\ &= \dfrac{1}{4}-x(1-x) \end{align*}$$

      Un carré est positif ou nul, donc $\dfrac{1}{4}-x(1-x)\geqslant0$, c'est-à-dire **$x(1-x)\leqslant\dfrac{1}{4}$**.

   b. Pour tout entier naturel ~n~, on note ~P(n)~ la propriété « $0\leqslant u_n\leqslant1$ ».

      **Initialisation.** ~u_0~ est choisi dans $[0\,;1]$ : ~P(0)~ est vraie.

      **Hérédité.** Soit ~n~ un entier naturel tel que ~P(n)~ est vraie. Alors $u_n\geqslant0$ et $1-u_n\geqslant0$, donc $u_n(1-u_n)\geqslant0$. D'après la question 1) a) :

      $$0\leqslant u_n(1-u_n)\leqslant\dfrac{1}{4}$$

      On multiplie par ~r~, qui est positif ou nul :

      $$0\leqslant u_{n+1}\leqslant\dfrac{r}{4}$$

      Comme $r\leqslant4$, on a $\dfrac{r}{4}\leqslant1$, donc $0\leqslant u_{n+1}\leqslant1$ : ~P(n+1)~ est vraie.

      **Conclusion.** La propriété est vraie au rang ~0~ et héréditaire : **$0\leqslant u_n\leqslant1$ pour tout entier naturel ~n~**.

   c. Pour tout entier naturel ~n~, on note ~Q(n)~ la propriété « $u_n\leqslant r^n\times u_0$ ».

      **Initialisation.** ~r^0*u_0=u_0~ : ~Q(0)~ est vraie.

      **Hérédité.** Soit ~n~ un entier naturel tel que ~Q(n)~ est vraie. D'après la question 1) b), $1-u_n\leqslant1$ et $r\,u_n\geqslant0$. Donc $r\,u_n(1-u_n)\leqslant r\,u_n$, c'est-à-dire $u_{n+1}\leqslant r\,u_n$. On multiplie ~Q(n)~ par ~r>=0~ :

      $$\begin{align*} u_{n+1} &\leqslant r\,u_n \\ u_{n+1} &\leqslant r\times r^n\times u_0 \\ u_{n+1} &\leqslant r^{n+1}\times u_0 \end{align*}$$

      ~Q(n+1)~ est vraie.

      **Conclusion.** La propriété est vraie au rang ~0~ et héréditaire : elle est vraie pour tout entier naturel ~n~.

      On a donc $0\leqslant u_n\leqslant r^n\times u_0$. Comme $0\leqslant r<1$, $\lim\limits_{n \to +\infty} r^n=0$. D'après le théorème des gendarmes, **la suite ~(u_n)~ a pour limite ~0~** : la fertilité est trop faible et l'espèce disparaît.

   d. Le nombre ~c~ est un point fixe si et seulement si :

      $$\begin{align*} rc(1-c) &= c \\ rc-rc^2-c &= 0 \\ c(r-1-rc) &= 0 \end{align*}$$

      Un produit est nul si et seulement si l'un de ses facteurs est nul : ~c=0~ ou ~rc=r-1~. Comme ~r>0~, la seconde égalité donne $c=\dfrac{r-1}{r}=1-\dfrac{1}{r}$. Les points fixes sont **~0~ et $1-\dfrac{1}{r}$**. Le second n'a de sens pour la population que si ~r>=1~ ; sinon, il est négatif.

2. On applique la relation de récurrence :

   ```python
   def logistique(r, u, n):
       termes = [u]
       for k in range(n):
           u = r * u * (1 - u)
           termes.append(u)
       return termes
   ```

   - Pour ~r=2.5~, tous les termes affichés sont très proches de ~0.6~. C'est le point fixe $1-\dfrac{1}{2.5}=0.6$ : la population semble se stabiliser.
   - Pour ~r=3.2~, **deux valeurs** alternent, environ ~0.7995~ et ~0.5130~.
   - Pour ~r=3.5~, **quatre valeurs** reviennent toujours dans le même ordre, environ ~0.3828~, ~0.8269~, ~0.5009~ et ~0.8750~.
   - Pour ~r=3.9~, on ne voit **aucune régularité**.

   Ce sont des observations sur quelques termes, pas des démonstrations.

3.
   a. Dans la somme, les racines carrées s'annulent :

      $$\alpha+\beta=\dfrac{8.4}{6.4}=\dfrac{84}{64}=\dfrac{21}{16}$$

      Au numérateur du produit, on reconnaît ~(a-b)(a+b)=a^2-b^2~ :

      $$\begin{align*} \alpha\times\beta &= \dfrac{4.2^2-0.84}{6.4^2} \\ &= \dfrac{17.64-0.84}{40.96} \\ &= \dfrac{16.8}{40.96} \\ &= \dfrac{1680}{4096}=\dfrac{105}{256} \end{align*}$$

   b. D'après la question 3) a), $\alpha$ est une solution de l'équation $x^2-\dfrac{21}{16}x+\dfrac{105}{256}=0$. En remplaçant ~x~ par $\alpha$, puis en isolant $\alpha^2$ :

      $$\alpha^2=\dfrac{21}{16}\alpha-\dfrac{105}{256}$$

   c. On utilise cette égalité pour remplacer $\alpha^2$ :

      $$\begin{align*} \alpha(1-\alpha) &= \alpha-\alpha^2 \\ &= \alpha-\dfrac{21}{16}\alpha+\dfrac{105}{256} \\ &= -\dfrac{5}{16}\alpha+\dfrac{105}{256} \end{align*}$$

      On multiplie par $3.2=\dfrac{16}{5}$ :

      $$\begin{align*} 3.2\alpha(1-\alpha) &= -\alpha+\dfrac{16}{5}\times\dfrac{105}{256} \\ &= -\alpha+\dfrac{21}{16} \end{align*}$$

      Or $\alpha+\beta=\dfrac{21}{16}$, donc **$3.2\alpha(1-\alpha)=\beta$**.

      Si $u_0=\alpha$, alors $u_1=\beta$, puis $u_2=\alpha$, puis $u_3=\beta$, et ainsi de suite : comme chaque terme ne dépend que du précédent, **les termes de rang pair valent tous $\alpha$ et ceux de rang impair valent tous $\beta$**. On a $\alpha\approx0.5130$ et $\beta\approx0.7995$ : ce sont les valeurs observées à la question 2).

4.
   a. D'un côté, $\sin\left(2\times\dfrac{\pi}{6}\right)=\sin\left(\dfrac{\pi}{3}\right)=\dfrac{\sqrt{3}}{2}$. De l'autre :

      $$\begin{align*} 2\sin\left(\dfrac{\pi}{6}\right)\cos\left(\dfrac{\pi}{6}\right) &= 2\times\dfrac{1}{2}\times\dfrac{\sqrt{3}}{2} \\ &= \dfrac{\sqrt{3}}{2} \end{align*}$$

      Les deux résultats sont égaux.

   b. On sait que $\cos^2(x)+\sin^2(x)=1$, donc $1-\sin^2(x)=\cos^2(x)$. Ainsi :

      $$\begin{align*} & 4\sin^2(x)\left(1-\sin^2(x)\right) \\ &= 4\sin^2(x)\cos^2(x) \\ &= \left(2\sin(x)\cos(x)\right)^2 \\ &= \sin^2(2x) \end{align*}$$

   c. Pour tout entier naturel ~n~, on note ~R(n)~ la propriété « $u_n=\sin^2(2^nt)$ ».

      **Initialisation.** Comme ~2^0=1~, ~R(0)~ s'écrit $u_0=\sin^2(t)$ : elle est vraie par hypothèse.

      **Hérédité.** Soit ~n~ un entier naturel tel que ~R(n)~ est vraie. On applique la question 4) b) à $x=2^nt$ :

      $$\begin{align*} u_{n+1} &= 4u_n(1-u_n) \\ &= 4\sin^2(2^nt)\left(1-\sin^2(2^nt)\right) \\ &= \sin^2(2\times2^nt) \\ &= \sin^2(2^{n+1}t) \end{align*}$$

      ~R(n+1)~ est vraie.

      **Conclusion.** La propriété est vraie au rang ~0~ et héréditaire : **$u_n=\sin^2(2^nt)$ pour tout entier naturel ~n~**.

   d. Au rang ~n~, on prend le sinus de $2^nt$ et de $2^n(t+h)$. L'écart entre ces deux nombres est **$2^n\times h$** : il double à chaque étape.

      Pour $h=10^{-6}$, on cherche ~n~ tel que $2^n>10^6$. Or $2^{19}=524\,288$ et $2^{20}=1\,048\,576$ : l'écart dépasse ~1~ **à partir du rang ~20~**.

      Pour $h=10^{-9}$, on cherche ~n~ tel que $2^n>10^9$. Or $2^{29}=536\,870\,912$ et $2^{30}=1\,073\,741\,824$ : l'écart dépasse ~1~ **à partir du rang ~30~**.

5. On applique à `b` la même règle qu'à `a` :

   ```python
   def premier_ecart(h):
       a = 0.3
       b = 0.3 + h
       n = 0
       while abs(a - b) <= 0.1:
           a = 4 * a * (1 - a)
           b = 4 * b * (1 - b)
           n = n + 1
       return n
   ```

   On obtient les rangs **~18~** pour $h=10^{-6}$, **~28~** pour $h=10^{-9}$ et **~37~** pour $h=10^{-12}$.

   Mesurer ~u_0~ mille fois plus précisément ne fait gagner qu'**une dizaine d'étapes**. C'est cohérent avec la question 4) d) : un écart qui double à chaque étape est multiplié par $2^{10}=1\,024$, soit environ mille, en dix étapes.

6.
   a. En développant, $4x(1-x)=4x-4x^2$ : les deux écritures donnent le même nombre pour tout réel ~x~. Par le calcul exact, `a` et `b` resteraient donc égaux.

      Sur une machine ordinaire, `deux_ecritures()` renvoie environ `(52, 0.1202, 0.0035)` : au rang ~52~, les deux résultats n'ont plus rien de commun. Les deux calculs n'arrondissent pas au même moment, ce qui crée dès les premiers rangs un écart d'environ $10^{-16}$. Cet écart grandit ensuite, comme à la question 5). Aucune des deux valeurs n'est bonne : un calcul mené avec beaucoup plus de chiffres donne $u_{52}\approx0.2887$.

   b. **Non**, pas pour ~r=4~. Le modèle fixe chaque terme sans aucun hasard, mais il faudrait connaître ~u_0~ avec une précision impossible à atteindre. La plus petite erreur de mesure ou d'arrondi grandit jusqu'à fausser complètement la prévision. On appelle **chaos** cette sensibilité extrême aux conditions de départ : une règle simple, sans hasard, et pourtant imprévisible à long terme.
