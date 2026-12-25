Un chemin se code par un mot formé de D et de H : compter des chemins, c'est choisir des places dans un mot.

1.
   a. Le chemin de la figure a pour code **DHHDDHDDHD**. Pour aller de ~O~ à ~B~, il faut avancer de ~6~ carreaux vers la droite et de ~4~ vers le haut, sans jamais reculer. Tout chemin compte donc exactement ~6~ pas D et ~4~ pas H, soit ~10~ pas. Réciproquement, tout mot de ~10~ lettres avec ~6~ D donne un chemin de ~O~ à ~B~, et un seul.
   b. Un tel mot est fixé dès que l'on connaît les places des ~4~ lettres H parmi les ~10~ places. C'est une combinaison :

      $$\dbinom{10}{4}=\dfrac{10\times9\times8\times7}{4\times3\times2\times1}=210$$

      **Il y a ~210~ chemins de ~O~ à ~B~.**
   c. Le code a ~a+b~ lettres, dont ~a~ lettres D. On choisit les places des D : **il y a $\dbinom{a+b}{a}$ chemins**.

2.
   a. Un chemin qui passe par ~A~ est formé d'un chemin de ~O~ à ~A~, puis d'un chemin de ~A~ à ~B~. De ~O~ à ~A~, il y a ~4~ pas D et ~2~ pas H : $\dbinom{6}{2}=15$ chemins. De ~A~ à ~B~, il y a ~2~ pas D et ~2~ pas H : $\dbinom{4}{2}=6$ chemins. D'après le principe multiplicatif, **$15\times6=90$ chemins passent par ~A~**.
   b. Les autres évitent ~A~ : **il y en a $210-90=120$**.

3.
   a. On choisit les places des ~r~ pas vers le haut parmi les ~m+n~ pas : **il y a $\dbinom{m+n}{r}$ chemins**.
   b. On choisit ~k~ pas vers le haut parmi les ~m~ premiers pas : $\dbinom{m}{k}$ choix. Il reste ~r-k~ pas vers le haut à placer parmi les ~n~ derniers pas : $\dbinom{n}{r-k}$ choix. D'après le principe multiplicatif, **il y a $\dbinom{m}{k}\dbinom{n}{r-k}$ chemins**.
   c. Le nombre ~k~ de pas vers le haut parmi les ~m~ premiers est un entier de ~0~ à ~r~. Les cas ~k=0~, ~k=1~, …, ~k=r~ sont disjoints et couvrent tous les chemins. D'après le principe additif, on ajoute les nombres trouvés à la question 3) b), et le total est celui de la question 3) a) :

      $$\begin{align*} \dbinom{m+n}{r} &= \dbinom{m}{0}\dbinom{n}{r}+\dbinom{m}{1}\dbinom{n}{r-1} \\ &+\ldots+\dbinom{m}{r}\dbinom{n}{0} \end{align*}$$

      *Remarque.* On obtient la même formule en choisissant un comité de ~r~ personnes dans un groupe de ~m~ femmes et ~n~ hommes, selon le nombre ~k~ de femmes du comité.
   d. Pour ~m=6~, ~n=4~ et ~r=4~, les cinq termes du membre de droite sont $1\times1$, $6\times4$, $15\times6$, $20\times4$ et $15\times1$. Leur somme est :

      $$1+24+90+80+15=210$$

      **C'est bien $\dbinom{10}{4}=210$.**

      On applique ensuite la formule avec ~m=n=r~, ce qui est permis. Son terme numéro ~k~ est $\dbinom{n}{k}\dbinom{n}{n-k}$. Par symétrie, $\dbinom{n}{n-k}=\dbinom{n}{k}$, donc ce terme vaut $\dbinom{n}{k}^2$. **On obtient :**

      $$\dbinom{2n}{n}=\dbinom{n}{0}^2+\dbinom{n}{1}^2+\ldots+\dbinom{n}{n}^2$$

4.
   a. Le choix d'Alice n'est forcé que si elle a déjà fait ~n~ pas vers la droite, ou ~n~ pas vers le haut. Cela demande au moins ~n~ pas. **Ses ~n~ premiers choix sont donc libres**, et ceux de Bob aussi, pour la même raison.

      Chaque pas d'Alice augmente de ~1~ la somme de ses coordonnées, qui part de ~0~. Au bout de ~n~ minutes, cette somme vaut ~n~. Pour Bob, la somme part de ~2n~ et diminue de ~1~ à chaque pas : au bout de ~n~ minutes, elle vaut $2n-n=n$.

      Au bout de ~t~ minutes, même si ~t~ n'est pas entier, la somme vaut ~t~ pour Alice et ~2n-t~ pour Bob. S'ils sont au même point, alors ~t=2n-t~, donc ~t=n~. **Ils ne peuvent se rencontrer qu'à l'instant ~n~.**
   b. Pour Alice, il y a $2^n$ suites de ~n~ choix. Elles sont équiprobables, car chaque choix se fait à pile ou face, indépendamment des autres. Alice est au point $(k\,;n-k)$ si elle a fait exactement ~k~ pas vers la droite : c'est le cas pour $\dbinom{n}{k}$ suites. **La probabilité est $\dfrac{1}{2^n}\dbinom{n}{k}$.**

      Bob part de $(n\,;n)$. Il est au point $(k\,;n-k)$ s'il a fait ~n-k~ pas vers la gauche et ~k~ pas vers le bas : c'est encore le cas pour $\dbinom{n}{k}$ suites, parmi $2^n$. **La probabilité est la même.**
   c. Les choix d'Alice et de Bob sont indépendants. Ils se rencontrent au point $(k\,;n-k)$ avec la probabilité :

      $$\dfrac{1}{2^n}\dbinom{n}{k}\times\dfrac{1}{2^n}\dbinom{n}{k}=\dfrac{1}{4^n}\dbinom{n}{k}^2$$

      Ces événements, pour ~k~ de ~0~ à ~n~, sont disjoints : on ajoute leurs probabilités. D'après la question 3) d) :

      $$\begin{align*} p(n) &= \dfrac{1}{4^n}\left(\dbinom{n}{0}^2+\ldots+\dbinom{n}{n}^2\right) \\ &= \dfrac{1}{4^n}\dbinom{2n}{n} \end{align*}$$

      **Pour ~n=4~, $p(4)=\dfrac{70}{256}\approx0.273$.**

5.
   a. On a $\dbinom{2n}{n}=\dfrac{(2n)!}{n!\times n!}$. En passant de ~n~ à ~n+1~ :

      $$\begin{align*} \dbinom{2n+2}{n+1} &= \dfrac{(2n+2)(2n+1)\times(2n)!}{(n+1)^2\times n!\times n!} \\ &= \dfrac{2(2n+1)}{n+1}\dbinom{2n}{n} \end{align*}$$

      On divise par $4^{n+1}=4\times4^n$ :

      $$p(n+1)=\dfrac{2(2n+1)}{4(n+1)}\,p(n)=\dfrac{2n+1}{2n+2}\,p(n)$$

   b. On développe :

      $$\begin{align*} (2n+1)^2(n+2) &= (4n^2+4n+1)(n+2) \\ &= 4n^3+12n^2+9n+2 \end{align*}$$

      $$\begin{align*} 4(n+1)^3 &= 4(n^3+3n^2+3n+1) \\ &= 4n^3+12n^2+12n+4 \end{align*}$$

      La différence $4(n+1)^3-(2n+1)^2(n+2)$ vaut ~3n+2~, qui est positif. **Donc $(2n+1)^2(n+2)\leqslant4(n+1)^3$.** On divise par $4(n+1)^3(n+2)$, qui est strictement positif :

      $$\dfrac{(2n+1)^2}{(2n+2)^2}\times\dfrac{1}{n+1}\leqslant\dfrac{1}{n+2}$$

      La fonction racine carrée est croissante, donc :

      $$\dfrac{2n+1}{2n+2}\times\dfrac{1}{\sqrt{n+1}}\leqslant\dfrac{1}{\sqrt{n+2}}$$

      **Initialisation.** On a $p(1)=\dfrac{1}{4}\dbinom{2}{1}=\dfrac{1}{2}$ et $\dfrac{1}{\sqrt{2}}\approx0.707$ : l'inégalité est vraie pour ~n=1~.

      **Hérédité.** Soit $n\geqslant1$ un entier tel que $p(n)\leqslant\dfrac{1}{\sqrt{n+1}}$. On multiplie par $\dfrac{2n+1}{2n+2}$, qui est positif, puis on utilise l'inégalité précédente :

      $$p(n+1)\leqslant\dfrac{2n+1}{2n+2}\times\dfrac{1}{\sqrt{n+1}}\leqslant\dfrac{1}{\sqrt{n+2}}$$

      L'inégalité est vraie au rang ~n+1~.

      **Conclusion.** Par récurrence, **$p(n)\leqslant\dfrac{1}{\sqrt{n+1}}$ pour tout entier $n\geqslant1$**.
   c. On a $0\leqslant p(n)\leqslant\dfrac{1}{\sqrt{n+1}}$ et $\dfrac{1}{\sqrt{n+1}}$ tend vers ~0~. D'après le théorème des gendarmes, **$p(n)$ tend vers ~0~**. Plus le quadrillage est grand, moins Alice et Bob ont de chances de se rencontrer, et cette probabilité devient aussi petite que l'on veut.
