On compte les files bloquées plutôt que celles qui passent : la réflexion les transforme en chemins faciles à compter.

1. **La liste.** Pour ~n=3~, les files qui passent sont MMMDDD, MMDMDD, MMDDMD, MDMMDD et MDMDMD : **il y en a ~5~**.

   **D'une file bloquée à un chemin qui finit à $-2$.** Une file bloquée contient autant de M que de D : son chemin finit à la hauteur ~0~. Après le premier passage à $-1$, il monte au total de ~1~. Une fois les lettres échangées, cette partie descend au total de ~1~ : **le nouveau chemin finit à $-2$**.

   **Le retour.** On prend un chemin de ~2n~ pas qui finit à $-2$. Il part de ~0~ et varie de ~1~ à chaque pas, donc il passe par $-1$. On garde le début jusqu'au premier passage à $-1$ et on échange les lettres de la suite, qui va maintenant de $-1$ à ~0~. On obtient une file avec autant de M que de D, bloquée car elle passe par $-1$. Le premier passage à $-1$ n'a pas bougé, et échanger deux fois les lettres redonne les lettres de départ. La réflexion de cette file est donc bien le chemin choisi, et c'est la seule file possible. **Les files bloquées correspondent exactement aux chemins qui finissent à $-2$.**

   **Les nombres.** Un chemin de ~2n~ pas qui finit à $-2$ contient deux D de plus que de M : ~n+1~ lettres D et ~n-1~ lettres M. Il est déterminé par les places de ses D, donc il y a $\dbinom{2n}{n+1}$ files bloquées. En tout, une file est déterminée par les places de ses ~n~ lettres M : il y en a $\dbinom{2n}{n}$. Donc :

   $$c(n)=\dbinom{2n}{n}-\dbinom{2n}{n+1}$$

   Avec $(n+1)!=(n+1)\times n!$ et $(n-1)!=\dfrac{n!}{n}$ :

   $$\begin{align*} \dbinom{2n}{n+1} &= \dfrac{(2n)!}{(n+1)!\,(n-1)!} \\ &= \dfrac{n}{n+1}\dbinom{2n}{n} \end{align*}$$

   On met $\dbinom{2n}{n}$ en facteur :

   $$\begin{align*} c(n) &= \left(1-\dfrac{n}{n+1}\right)\dbinom{2n}{n} \\ &= \dfrac{1}{n+1}\dbinom{2n}{n} \end{align*}$$

   Pour ~n=3~, on retrouve $\dfrac{20}{4}=5$.

2. L'univers est l'ensemble des $\dbinom{2n}{n}$ files, équiprobables, et $c(n)$ d'entre elles passent. **La probabilité que la file passe est donc $\dfrac{1}{n+1}$.**

   Pour ~20~ clients, ~n=10~ : **la probabilité est $\dfrac{1}{11}\approx0.091$** ($16\,796$ files sur $184\,756$). Quand ~n~ tend vers $+\infty$, elle **tend vers ~0~** : une longue file est presque toujours bloquée.

3. Une file de ~2n+2~ clients qui passe commence par M et revient à la hauteur ~0~ au moins une fois, à la fin. La lettre du premier retour est un D. On note X la partie située entre ce premier M et ce D, et Y la partie située après ce D.

   La partie X va de la hauteur ~1~ à la hauteur ~1~ sans descendre sous ~1~, sinon il y aurait un retour plus tôt : vue depuis la hauteur ~1~, c'est une file qui passe. La partie Y va de ~0~ à ~0~ sans être négative : c'est aussi une file qui passe. Réciproquement, si X et Y sont deux files qui passent, la file M, X, D, Y passe, et son premier retour à ~0~ est ce D.

   Si X compte ~2k~ clients, Y en compte ~2n+2-2-2k=2(n-k)~, avec ~k~ de ~0~ à ~n~. D'après le principe multiplicatif, il y a $c(k)\times c(n-k)$ files pour ~k~ fixé. Ces cas sont disjoints. D'après le principe additif :

   $$\begin{align*} c(n+1) &= c(0)\times c(n) \\ &+c(1)\times c(n-1) \\ &+\ldots+c(n)\times c(0) \end{align*}$$

4. On prend un polygone à ~n+3~ côtés et on fixe un côté. Dans un découpage, ce côté appartient à un seul triangle, dont le troisième sommet est l'un des ~n+1~ autres sommets. Il reste ~n~ sommets, répartis de part et d'autre du triangle : ~k~ d'un côté, ~n-k~ de l'autre, avec ~k~ de ~0~ à ~n~.

   Du premier côté, il reste à découper un polygone formé par ces ~k~ sommets et ~2~ sommets du triangle : il a ~k+2~ côtés. (Pour ~k=0~, c'est un segment, et $t(2)=1$ convient.) De l'autre côté, il reste un polygone à ~n-k+2~ côtés. Il y a donc $t(k+2)\times t(n-k+2)$ découpages pour ~k~ fixé. Chaque valeur de ~k~ correspond à un troisième sommet différent : les cas sont disjoints, on les ajoute.

   $$\begin{align*} t(n+3) &= t(2)\times t(n+2) \\ &+t(3)\times t(n+1) \\ &+\ldots+t(n+2)\times t(2) \end{align*}$$

   On pose $s(n)=t(n+2)$. Alors $s(0)=1=c(0)$, et la relation s'écrit :

   $$\begin{align*} s(n+1) &= s(0)\times s(n) \\ &+s(1)\times s(n-1) \\ &+\ldots+s(n)\times s(0) \end{align*}$$

   C'est la relation de la question 3). Elle calcule chaque terme à partir de tous les précédents, et les deux suites ont le même premier terme : elles sont donc égales. **Pour tout entier naturel ~n~, $t(n+2)=c(n)$.**

   Pour un hexagone :

   $$t(6)=c(4)=\dfrac{1}{5}\dbinom{8}{4}=\dfrac{70}{5}=14$$

   **Il y a ~14~ découpages d'un hexagone.**
