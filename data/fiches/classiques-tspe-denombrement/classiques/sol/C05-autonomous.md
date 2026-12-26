Un chemin se code par un mot formé de D (droite) et de H (haut) : compter des chemins, c'est choisir des places dans un mot.

1. Un chemin de ~O~ au point $(a\,;b)$ compte exactement ~a~ pas D et ~b~ pas H, dans un ordre quelconque. Son code est donc un mot de ~a+b~ lettres, dont ~a~ lettres D, et chaque mot de ce type donne un seul chemin. Le mot est fixé dès que l'on connaît les places des D : c'est une combinaison de ~a~ places parmi ~a+b~. **Il y a $\dbinom{a+b}{a}$ chemins.**

   **De ~O~ à ~B~**, il y a donc $\dbinom{10}{6}=\dbinom{10}{4}=210$ chemins.

   **Par ~A~.** Il y a $\dbinom{6}{4}=15$ chemins de ~O~ à ~A~. De ~A~ à ~B~, il reste ~2~ pas D et ~2~ pas H : $\dbinom{4}{2}=6$ chemins. D'après le principe multiplicatif, $15\times6=90$ chemins passent par ~A~.

   **Les autres**, au nombre de $210-90=120$, évitent ~A~.

2.
   a. **Première façon.** On choisit les places des ~r~ pas vers le haut parmi les ~m+n~ pas : $\dbinom{m+n}{r}$ chemins.

      **Seconde façon.** On note ~k~ le nombre de pas vers le haut parmi les ~m~ premiers pas : c'est un entier de ~0~ à ~r~. Pour un ~k~ fixé, on choisit ces ~k~ pas parmi ~m~, puis les ~r-k~ autres pas vers le haut parmi les ~n~ derniers : $\dbinom{m}{k}\dbinom{n}{r-k}$ chemins (principe multiplicatif). Les cas ~k=0~, ~k=1~, …, ~k=r~ sont disjoints et couvrent tout : on ajoute (principe additif).

      Les deux façons comptent les mêmes chemins, donc :

      $$\begin{align*} \dbinom{m+n}{r} &= \dbinom{m}{0}\dbinom{n}{r}+\dbinom{m}{1}\dbinom{n}{r-1} \\ &+\ldots+\dbinom{m}{r}\dbinom{n}{0} \end{align*}$$

   b. On prend ~m=n=r~. Le terme numéro ~k~ est $\dbinom{n}{k}\dbinom{n}{n-k}$. Par symétrie, $\dbinom{n}{n-k}=\dbinom{n}{k}$, donc ce terme vaut $\dbinom{n}{k}^2$. **On obtient :**

      $$\dbinom{n}{0}^2+\dbinom{n}{1}^2+\ldots+\dbinom{n}{n}^2=\dbinom{2n}{n}$$

3.
   a. La somme des coordonnées d'Alice part de ~0~ et augmente de ~1~ par minute. Celle de Bob part de ~2n~ et diminue de ~1~ par minute. Au bout de ~t~ minutes, elles valent ~t~ et ~2n-t~. S'ils sont au même point, alors ~t=2n-t~, donc ~t=n~. **Ils ne peuvent se rencontrer qu'au bout de ~n~ minutes.**

      Un choix d'Alice n'est forcé que si elle a déjà fait ~n~ pas dans une même direction : ses ~n~ premiers choix sont donc libres. De même pour Bob. Pour chacun, les $2^n$ suites de ~n~ choix sont équiprobables, puisque l'on joue à pile ou face de façon indépendante.

      Au bout de ~n~ minutes, Alice est au point $(k\,;n-k)$ si elle a fait ~k~ pas vers la droite : c'est le cas pour $\dbinom{n}{k}$ suites. Bob y est s'il a fait ~k~ pas vers le bas et ~n-k~ vers la gauche : c'est encore $\dbinom{n}{k}$ suites. Leurs choix sont indépendants, donc ils sont tous les deux en ce point avec la probabilité :

      $$\dfrac{1}{2^n}\dbinom{n}{k}\times\dfrac{1}{2^n}\dbinom{n}{k}=\dfrac{1}{4^n}\dbinom{n}{k}^2$$

      Ces événements, pour ~k~ de ~0~ à ~n~, sont disjoints : on ajoute leurs probabilités. D'après la question 2) b) :

      $$p(n)=\dfrac{1}{4^n}\dbinom{2n}{n}$$

      **Pour ~n=4~, $p(4)=\dfrac{70}{256}\approx0.273$.**
   b. On a $\dbinom{2n}{n}=\dfrac{(2n)!}{n!\times n!}$. En passant de ~n~ à ~n+1~, le numérateur est multiplié par $(2n+1)(2n+2)$, le dénominateur par $(n+1)^2$, et $4^n$ par ~4~ :

      $$\dfrac{p(n+1)}{p(n)}=\dfrac{(2n+1)(2n+2)}{4(n+1)^2}=\dfrac{2n+1}{2n+2}$$

      On démontre l'inégalité par récurrence.

      **Initialisation.** On a $p(1)=\dfrac{1}{4}\dbinom{2}{1}=\dfrac{1}{2}$ et $\dfrac{1}{\sqrt{2}}\approx0.707$ : elle est vraie pour ~n=1~.

      **Hérédité.** Soit $n\geqslant1$ un entier tel que $p(n)\leqslant\dfrac{1}{\sqrt{n+1}}$. Alors :

      $$p(n+1)\leqslant\dfrac{2n+1}{2n+2}\times\dfrac{1}{\sqrt{n+1}}$$

      Il suffit de montrer que ce majorant est inférieur ou égal à $\dfrac{1}{\sqrt{n+2}}$. Tout est positif : on compare les carrés, ce qui revient à montrer que $(2n+1)^2(n+2)\leqslant4(n+1)^3$. On développe :

      $$\begin{align*} (2n+1)^2(n+2) &= 4n^3+12n^2+9n+2 \\ 4(n+1)^3 &= 4n^3+12n^2+12n+4 \end{align*}$$

      La différence vaut ~3n+2~, qui est positif : l'inégalité est vraie. Donc $p(n+1)\leqslant\dfrac{1}{\sqrt{n+2}}$.

      **Conclusion.** Par récurrence, **$p(n)\leqslant\dfrac{1}{\sqrt{n+1}}$ pour tout entier $n\geqslant1$**.

      Comme $0\leqslant p(n)$ et que $\dfrac{1}{\sqrt{n+1}}$ tend vers ~0~, le théorème des gendarmes donne : **$p(n)$ tend vers ~0~**. Plus le quadrillage est grand, moins Alice et Bob ont de chances de se rencontrer, et cette probabilité devient aussi petite que l'on veut.
