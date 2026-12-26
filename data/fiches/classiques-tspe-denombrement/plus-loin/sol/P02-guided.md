On compte tout, puis on corrige ce qui a été compté trop de fois, puis on corrige la correction, et ainsi de suite. La formule du crible dit que ces corrections finissent par tomber juste.

1.
   a. Dans la somme $|A|+|B|$, un élément qui appartient à un seul des deux ensembles est compté une fois. Un élément de $A\cap B$ est compté deux fois. En retranchant $|A\cap B|$, chaque élément de la réunion est compté exactement une fois : **$|A\cup B|=|A|+|B|-|A\cap B|$**.

   b. On applique la formule aux deux ensembles $A\cup B$ et ~C~ :

      $$\begin{align*} |A\cup B\cup C| &= |A\cup B|+|C| \\ &-|(A\cup B)\cap C| \end{align*}$$

      L'ensemble $(A\cup B)\cap C$ est la réunion de $A\cap C$ et de $B\cap C$. L'intersection de ces deux ensembles est $A\cap B\cap C$. Donc :

      $$\begin{align*} |(A\cup B)\cap C| &= |A\cap C|+|B\cap C| \\ &-|A\cap B\cap C| \end{align*}$$

      On remplace, avec $|A\cup B|=|A|+|B|-|A\cap B|$. Retrancher la dernière égalité change ses signes :

      $$\begin{align*} |A\cup B\cup C| &= |A|+|B|+|C| \\ &-|A\cap B|-|A\cap C|-|B\cap C| \\ &+|A\cap B\cap C| \end{align*}$$

   c. Le nombre de multiples de ~2~ de ~1~ à $1\,000$ est la partie entière de $\dfrac{1\,000}{2}$. On procède de même pour les autres.

      | Multiples de | $2$ | $3$ | $5$ |
      | --- | --- | --- | --- |
      | Nombre | $500$ | $333$ | $200$ |

      | Multiples de | $6$ | $10$ | $15$ | $30$ |
      | --- | --- | --- | --- | --- |
      | Nombre | $166$ | $100$ | $66$ | $33$ |

      La formule donne :

      $$\begin{align*} |A\cup B\cup C| &= 500+333+200 \\ &-166-100-66+33 \\ &= 734 \end{align*}$$

      **~734~ entiers sont multiples de ~2~, de ~3~ ou de ~5~.** Il en reste $1\,000-734=266$ : **~266~ entiers ne sont multiples d'aucun des trois.**

2.
   a. L'élément ~x~ appartient à ~3~ ensembles, donc il est compté ~3~ fois dans les ensembles seuls. Il appartient à une intersection de deux ensembles quand ces deux ensembles sont choisis parmi ces ~3~ : cela fait $\dbinom{3}{2}=3$ intersections. Il appartient à une seule intersection de trois ensembles, et à aucune intersection de quatre ensembles ou plus.

      Le bilan est ~3-3+1=1~ : **~x~ est compté exactement une fois**.

   b. L'élément ~x~ appartient à l'intersection de ~k~ ensembles si, et seulement si, ces ~k~ ensembles sont choisis parmi les ~r~ qui le contiennent. Il y a donc $\dbinom{r}{k}$ intersections de ~k~ ensembles qui contiennent ~x~, et aucune si ~k>r~. La formule ajoute ces nombres quand ~k~ est impair et les retranche quand ~k~ est pair. **Le bilan est bien $\dbinom{r}{1}-\dbinom{r}{2}+\dbinom{r}{3}-\ldots\pm\dbinom{r}{r}$.**

   c. Changer la présence de ~s~ augmente ou diminue le nombre d'éléments de ~1~. Une partie de cardinal pair est donc associée à une partie de cardinal impair, et inversement.

      De plus, si l'on change deux fois la présence de ~s~, on revient à la partie de départ. Les parties sont donc groupées par paires, formées chacune d'une partie de cardinal pair et d'une partie de cardinal impair. **Il y a autant de parties de cardinal pair que de parties de cardinal impair.**

   d. L'ensemble ~S~ a $\dbinom{r}{k}$ parties à ~k~ éléments. D'après la question 2) c), la somme de ces nombres pour ~k~ pair est égale à leur somme pour ~k~ impair :

      $$\dbinom{r}{0}+\dbinom{r}{2}+\ldots=\dbinom{r}{1}+\dbinom{r}{3}+\ldots$$

      On fait passer à droite tous les termes de gauche, sauf le premier :

      $$\dbinom{r}{0}=\dbinom{r}{1}-\dbinom{r}{2}+\dbinom{r}{3}-\ldots\pm\dbinom{r}{r}$$

      Or $\dbinom{r}{0}=1$ : **~x~ est compté exactement une fois**.

      Ce résultat est vrai pour chaque élément de la réunion. Un élément qui n'est dans aucun des ensembles n'est jamais compté. **Le total est donc le nombre d'éléments de la réunion : la formule du crible est démontrée.**

3.
   a. Pour chacun des ~5~ cadeaux, on choisit l'enfant qui le reçoit. Une distribution est un ~5~-uplet d'éléments d'un ensemble à ~3~ éléments : il y en a **$3^5=243$**.

   b. Si l'enfant ~1~ ne reçoit rien, chaque cadeau va à l'un des ~2~ autres : **$|A_1|=2^5=32$**. Si les enfants ~1~ et ~2~ ne reçoivent rien, tous les cadeaux vont à l'enfant ~3~ : **$|A_1\cap A_2|=1$**. Les cadeaux sont forcément donnés à quelqu'un : **$|A_1\cap A_2\cap A_3|=0$**.

   c. Les trois enfants jouent le même rôle : les trois ensembles ont ~32~ éléments chacun, et les trois intersections de deux ensembles en ont ~1~ chacune. Le nombre de distributions où un enfant au moins ne reçoit rien est :

      $$|A_1\cup A_2\cup A_3|=3\times32-3\times1+0=93$$

      Les autres distributions conviennent : $243-93=150$. **Il y a ~150~ distributions où chaque enfant reçoit au moins un cadeau.**

   d. Il y a $4^6=4\,096$ distributions en tout. Si ~k~ enfants choisis ne reçoivent rien, chaque cadeau va à l'un des ~4-k~ autres : il y a $(4-k)^6$ distributions. On peut choisir ces ~k~ enfants de $\dbinom{4}{k}$ façons, c'est-à-dire ~4~, ~6~, ~4~ et ~1~ façons pour ~k~ égal à ~1~, ~2~, ~3~ et ~4~. Le nombre de distributions où un enfant au moins ne reçoit rien est :

      $$\begin{align*} & 4\times3^6-6\times2^6+4\times1^6-0 \\ &= 2\,916-384+4 \\ &= 2\,536 \end{align*}$$

      Comme $4\,096-2\,536=1\,560$, **il y a $1\,560$ distributions où chaque enfant reçoit au moins un cadeau**.

4.
   a. L'univers est l'ensemble des ~10~-uplets d'entiers de ~1~ à ~6~. Il contient **$6^{10}=60\,466\,176$ issues**, équiprobables, car le dé est équilibré et les lancers sont indépendants.

   b. À chaque lancer, il reste ~6-k~ faces possibles. **Il y a $(6-k)^{10}$ issues** qui ne contiennent aucune des ~k~ faces choisies.

   c. Pour chaque face ~j~, on note $B_j$ l'ensemble des issues où la face ~j~ n'apparaît pas. On cherche le nombre d'issues qui ne sont dans aucun des ensembles $B_1$, …, $B_6$.

      Il y a $\dbinom{6}{k}$ façons de choisir ~k~ faces, donc $\dbinom{6}{k}$ intersections de ~k~ ensembles, qui ont chacune $(6-k)^{10}$ éléments. Les coefficients sont ~6~, ~15~, ~20~, ~15~, ~6~ et ~1~. D'après la formule du crible, le nombre d'éléments de la réunion est :

      $$\begin{align*} &6\times5^{10}-15\times4^{10}+20\times3^{10} \\ &-15\times2^{10}+6\times1^{10}-0 \end{align*}$$

      On retranche ce nombre à $6^{10}$ :

      $$\begin{align*} &6^{10}-6\times5^{10}+15\times4^{10} \\ &-20\times3^{10}+15\times2^{10}-6 \\ &= 16\,435\,440 \end{align*}$$

      Les issues sont équiprobables. La probabilité cherchée est donc :

      $$\dfrac{16\,435\,440}{60\,466\,176}\approx0.272$$

      **En dix lancers, on a environ ~27~ % de chances seulement de voir les six faces.**

5.
   a. Comme à la question 4), avec ~m~ lancers, le terme de rang ~k~ est $\dbinom{6}{k}(6-k)^m$. Le terme de rang ~0~ est $6^m$, le nombre total d'issues.

      ```python
      from math import comb

      def proba(m):
          total = 0
          for k in range(0, 7):
              signe = (-1) ** k
              nombre = comb(6, k) * (6 - k) ** m
              total = total + signe * nombre
          return total / 6 ** m

      m = 6
      while proba(m) <= 0.5:
          m = m + 1
      print(m, proba(m))
      ```

   b. Le programme affiche ~13~ et une probabilité d'environ ~0.514~. Pour ~12~ lancers, la probabilité n'est que d'environ ~0.438~. **Il faut ~13~ lancers pour avoir plus d'une chance sur deux de voir les six faces.**
