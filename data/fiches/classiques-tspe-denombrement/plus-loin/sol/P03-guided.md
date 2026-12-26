Compter directement les files qui passent est difficile. L'idée est de compter les files bloquées, en les transformant par une symétrie en chemins faciles à compter.

1.
   a. Pour MMDD, les hauteurs sont ~1~, ~2~, ~1~, ~0~ : elles ne sont jamais négatives. Pour MDDM, les hauteurs sont ~1~, ~0~, $-1$, ~0~ : le troisième client paie avec ~10~ € alors que la caisse n'a plus de billet de ~5~ €. **La file MMDD passe, la file MDDM est bloquée.**

   b. Une file qui passe commence par M et finit par D.
      - Pour ~n=1~ : MD, donc **$c(1)=1$**.
      - Pour ~n=2~ : MMDD et MDMD, donc **$c(2)=2$**.
      - Pour ~n=3~ : MMMDDD, MMDMDD, MMDDMD, MDMMDD et MDMDMD, donc **$c(3)=5$**.

   c. Une file est un mot de ~2n~ lettres, déterminé par les places de ses ~n~ lettres M. Choisir ces places, c'est choisir une combinaison de ~n~ places parmi ~2n~. **Il y a donc $\dbinom{2n}{n}$ files.**

2.
   a. Les hauteurs du chemin bleu sont ~1~, ~0~, $-1$, … : il atteint $-1$ **après ~3~ clients**. On garde MDD et on échange les lettres de la suite MMMDD, qui devient DDDMM. **Le chemin réfléchi est MDDDDDMM, et il finit à la hauteur $-2$.**

   b. Une file bloquée contient autant de M que de D, donc son chemin finit à la hauteur ~0~. Après le premier passage à $-1$, il monte au total de ~1~, pour aller de $-1$ à ~0~. Une fois les lettres échangées, la suite descend au total de ~1~ : elle va de $-1$ à $-2$. **Le chemin réfléchi finit à la hauteur $-2$.**

      Il a ~2n~ pas. Pour finir à $-2$, il doit contenir deux D de plus que de M. Il contient donc **~n-1~ lettres M et ~n+1~ lettres D**, car la somme de ces deux nombres est ~2n~ et leur différence est ~2~.

   c. Ce chemin part de la hauteur ~0~ et finit à la hauteur ~n-1-(n+1)=-2~. Il varie de ~1~ à chaque pas : pour aller de ~0~ à $-2$, **il passe forcément par $-1$**.

      On garde le début jusqu'au premier passage à $-1$ et on échange M et D dans la suite. La suite allait de $-1$ à $-2$ ; elle va maintenant de $-1$ à ~0~. On obtient un chemin qui finit à ~0~, donc une file avec autant de M que de D. Elle est bloquée, puisqu'elle passe par $-1$.

      Le début n'a pas changé, donc le premier passage à $-1$ est au même endroit. Échanger deux fois les lettres redonne les lettres de départ : le chemin réfléchi de cette file est bien le chemin choisi. C'est la seule file possible, car le même échange permet de la retrouver à partir de son chemin réfléchi. **Chaque chemin de ce type provient donc d'une file bloquée et d'une seule.**

   d. Il y a autant de files bloquées que de mots formés de ~n-1~ lettres M et de ~n+1~ lettres D. Un tel mot est déterminé par les places de ses ~n+1~ lettres D parmi ~2n~. **Il y a donc $\dbinom{2n}{n+1}$ files bloquées.** Les files qui passent sont toutes les autres :

      $$c(n)=\dbinom{2n}{n}-\dbinom{2n}{n+1}$$

3.
   a. On utilise $(n+1)!=(n+1)\times n!$ et $(n-1)!=\dfrac{n!}{n}$ :

      $$\begin{align*} \dbinom{2n}{n+1} &= \dfrac{(2n)!}{(n+1)!\,(n-1)!} \\ &= \dfrac{n}{n+1}\times\dfrac{(2n)!}{n!\,n!} \\ &= \dfrac{n}{n+1}\dbinom{2n}{n} \end{align*}$$

      On reporte ce résultat et on met $\dbinom{2n}{n}$ en facteur :

      $$\begin{align*} c(n) &= \left(1-\dfrac{n}{n+1}\right)\dbinom{2n}{n} \\ &= \dfrac{1}{n+1}\dbinom{2n}{n} \end{align*}$$

   b. Pour ~n=3~, $\dfrac{1}{4}\dbinom{6}{3}=\dfrac{20}{4}=5$ : c'est bien le nombre de files de la liste. Ensuite :

      $$\begin{align*} c(4) &= \dfrac{1}{5}\dbinom{8}{4}=\dfrac{70}{5}=14 \\ c(5) &= \dfrac{1}{6}\dbinom{10}{5}=\dfrac{252}{6}=42 \\ c(6) &= \dfrac{1}{7}\dbinom{12}{6}=\dfrac{924}{7}=132 \end{align*}$$

   c. L'univers est l'ensemble des $\dbinom{2n}{n}$ files, équiprobables ; $c(n)$ d'entre elles passent. La probabilité est donc :

      $$\dfrac{c(n)}{\dbinom{2n}{n}}=\dfrac{1}{n+1}$$

      Pour ~20~ clients, ~n=10~ : $16\,796$ files passent sur $184\,756$, et **la probabilité est $\dfrac{1}{11}\approx0.091$**.

      Quand ~n~ tend vers $+\infty$, $\dfrac{1}{n+1}$ tend vers ~0~. **Plus la file est longue, plus il est probable que le caissier soit bloqué.**

4.
   a. La file passe, donc elle commence par M : le chemin est à la hauteur ~1~. Il finit à la hauteur ~0~, donc il y revient au moins une fois ; la lettre qui le ramène à ~0~ pour la première fois est un D. On appelle X le morceau situé entre ce premier M et ce D, et Y le morceau situé après ce D.

      Le morceau X part de la hauteur ~1~, finit à la hauteur ~1~ et ne descend jamais sous ~1~, car il n'y a pas de retour à ~0~ plus tôt. Vu depuis la hauteur ~1~, c'est le chemin d'une file qui passe. Le morceau Y part de ~0~, finit à ~0~ et n'est jamais négatif : c'est aussi une file qui passe. **La file s'écrit bien M, X, D, Y.**

   b. Il y a ~2n+2~ clients en tout, dont le premier M et le D du premier retour. Il reste donc ~2n+2-2-2k=2(n-k)~ clients : **Y compte ~2(n-k)~ clients**, et ~k~ peut prendre toutes les valeurs entières de ~0~ à ~n~.

      Réciproquement, si X et Y sont deux files qui passent, la file M, X, D, Y passe, et son premier retour à ~0~ est ce D. Pour ~k~ fixé, on choisit X de $c(k)$ façons, puis Y de $c(n-k)$ façons : d'après le principe multiplicatif, il y a $c(k)\times c(n-k)$ files.

      Les cas ~k=0~, ~k=1~, …, ~k=n~ sont disjoints. D'après le principe additif, on ajoute ces nombres :

      $$\begin{align*} c(n+1) &= c(0)\times c(n) \\ &+c(1)\times c(n-1) \\ &+\ldots+c(n)\times c(0) \end{align*}$$

   c. Avec ~n=3~ :

      $$\begin{align*} c(4) &= 1\times5+1\times2+2\times1+5\times1 \\ &= 5+2+2+5 \\ &= 14 \end{align*}$$

5.
   a. On remplace chaque parenthèse ouvrante par M et chaque parenthèse fermante par D. La hauteur est alors le nombre de parenthèses ouvertes qui ne sont pas encore refermées. L'écriture est correcte quand ce nombre n'est jamais négatif et finit à ~0~ : c'est exactement la condition d'une file qui passe. **Il y a donc $c(n)$ écritures correctes.**

      Pour ~n=3~, on traduit les cinq files : `((()))`, `(()())`, `(())()`, `()(())` et `()()()`.

   b. Un quadrilatère se découpe en traçant l'une de ses deux diagonales : **$t(4)=2$**. Un pentagone se découpe en ~3~ triangles, avec ~2~ diagonales qui ne se coupent pas à l'intérieur. Deux telles diagonales partent forcément d'un même sommet, et il y a ~5~ sommets : **$t(5)=5$**.

   c. Le côté fixé a deux extrémités. Il reste ~n+1~ sommets, parmi lesquels se trouve le troisième sommet du triangle. Les ~n~ autres sont répartis de part et d'autre du triangle : ~k~ d'un côté, ~n-k~ de l'autre, avec ~k~ de ~0~ à ~n~.

      Du premier côté, il reste à découper le polygone formé par ces ~k~ sommets et par ~2~ sommets du triangle : il a ~k+2~ côtés, donc $t(k+2)$ découpages. (Pour ~k=0~, c'est un segment, un côté du polygone : la convention $t(2)=1$ convient.) De l'autre côté, il y a de même $t(n-k+2)$ découpages. D'après le principe multiplicatif, il y a $t(k+2)\times t(n-k+2)$ découpages pour ~k~ fixé.

      Chaque valeur de ~k~ correspond à un troisième sommet différent, donc ces cas sont disjoints. On les ajoute, pour ~k~ de ~0~ à ~n~ :

      $$\begin{align*} t(n+3) &= t(2)\times t(n+2) \\ &+t(3)\times t(n+1) \\ &+\ldots+t(n+2)\times t(2) \end{align*}$$

      On pose $s(n)=t(n+2)$. Alors $s(0)=1=c(0)$, et la relation s'écrit :

      $$\begin{align*} s(n+1) &= s(0)\times s(n) \\ &+s(1)\times s(n-1) \\ &+\ldots+s(n)\times s(0) \end{align*}$$

      C'est la relation de la question 4). Elle calcule chaque terme à partir de tous les précédents : les deux suites ont le même premier terme, donc le même deuxième, puis le même troisième, et ainsi de suite. **Pour tout entier naturel ~n~, $t(n+2)=c(n)$.**

      Pour un hexagone, $t(6)=c(4)=14$ : **il y a ~14~ découpages**.

6. À chaque tour, on ajoute le produit $c(k)\times c(n-k)$.

   ```python
   def catalan(m):
       c = [1]
       for n in range(m):
           somme = 0
           for k in range(n + 1):
               somme = somme + c[k] * c[n - k]
           c.append(somme)
       return c

   print(catalan(10))
   ```

   Le programme affiche les nombres ~1~, ~1~, ~2~, ~5~, ~14~, ~42~, ~132~, ~429~, $1\,430$, $4\,862$ et $16\,796$. **On retrouve les valeurs de la question 3)**, dont $c(10)=16\,796$.
