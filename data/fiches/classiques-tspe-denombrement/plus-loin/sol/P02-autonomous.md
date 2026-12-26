On compte tout, puis on corrige les répétitions, puis on corrige la correction, et ainsi de suite. Il s'agit de prouver que ces corrections tombent juste, puis de s'en servir.

1. **La formule.** On applique la formule pour deux ensembles à $A\cup B$ et ~C~ :

   $$\begin{align*} |A\cup B\cup C| &= |A\cup B|+|C| \\ &-|(A\cup B)\cap C| \end{align*}$$

   L'ensemble $(A\cup B)\cap C$ est la réunion de $A\cap C$ et de $B\cap C$, dont l'intersection est $A\cap B\cap C$. Donc :

   $$\begin{align*} |(A\cup B)\cap C| &= |A\cap C|+|B\cap C| \\ &-|A\cap B\cap C| \end{align*}$$

   On remplace, avec $|A\cup B|=|A|+|B|-|A\cap B|$ :

   $$\begin{align*} |A\cup B\cup C| &= |A|+|B|+|C| \\ &-|A\cap B|-|A\cap C|-|B\cap C| \\ &+|A\cap B\cap C| \end{align*}$$

   **Les entiers de ~1~ à $1\,000$.** On note ~A~, ~B~ et ~C~ les ensembles des multiples de ~2~, de ~3~ et de ~5~. Le nombre de multiples de ~2~ est la partie entière de $\dfrac{1\,000}{2}$, et de même pour les autres. On obtient ~500~, ~333~ et ~200~ éléments, puis ~166~ multiples de ~6~, ~100~ multiples de ~10~, ~66~ multiples de ~15~ et ~33~ multiples de ~30~.

   $$\begin{align*} |A\cup B\cup C| &= 500+333+200 \\ &-166-100-66+33 \\ &= 734 \end{align*}$$

   Or $1\,000-734=266$. **~266~ entiers ne sont multiples d'aucun des trois nombres.**

2. **Autant de parties paires que de parties impaires.** Enlever ou ajouter ~s~ change le nombre d'éléments de ~1~ : une partie de cardinal pair est associée à une partie de cardinal impair, et inversement. Si l'on recommence, on revient à la partie de départ. Les parties de ~S~ sont donc groupées par paires, formées chacune d'une partie de cardinal pair et d'une partie de cardinal impair. **Il y en a autant de chaque sorte.**

   Comme ~S~ a $\dbinom{r}{k}$ parties à ~k~ éléments :

   $$\dbinom{r}{0}+\dbinom{r}{2}+\ldots=\dbinom{r}{1}+\dbinom{r}{3}+\ldots$$

   **La formule du crible.** Soit ~x~ un élément de la réunion, qui appartient à exactement ~r~ ensembles, avec $r\geqslant1$. Il appartient à l'intersection de ~k~ ensembles si, et seulement si, ces ~k~ ensembles sont choisis parmi les ~r~ qui le contiennent : cela fait $\dbinom{r}{k}$ intersections, et aucune si ~k>r~. La formule ajoute ces nombres si ~k~ est impair, les retranche si ~k~ est pair. L'élément ~x~ est donc compté au total :

   $$\dbinom{r}{1}-\dbinom{r}{2}+\dbinom{r}{3}-\ldots\pm\dbinom{r}{r}$$

   D'après l'égalité précédente, où l'on fait passer à droite tous les termes de gauche sauf le premier, ce nombre est égal à $\dbinom{r}{0}=1$. **Chaque élément de la réunion est compté exactement une fois**, et un élément qui n'est dans aucun ensemble n'est jamais compté. Le total est donc le nombre d'éléments de la réunion.

3. **Cinq cadeaux, trois enfants.** Une distribution est un ~5~-uplet : pour chaque cadeau, on choisit l'enfant qui le reçoit. Il y en a $3^5=243$ en tout. On note $A_i$ l'ensemble des distributions où l'enfant ~i~ ne reçoit rien.

   Si un enfant donné ne reçoit rien, chaque cadeau va à l'un des deux autres : $2^5=32$ distributions. Si deux enfants donnés ne reçoivent rien, tout va au troisième : ~1~ distribution. Les trois enfants ne peuvent pas tous ne rien recevoir. Donc :

   $$|A_1\cup A_2\cup A_3|=3\times32-3\times1+0=93$$

   Comme $243-93=150$, **il y a ~150~ distributions qui conviennent**.

   **Six cadeaux, quatre enfants.** Il y a $4^6=4\,096$ distributions en tout. On choisit ~k~ enfants qui ne reçoivent rien de $\dbinom{4}{k}$ façons, et il y a alors $(4-k)^6$ distributions. Le nombre de distributions où un enfant au moins ne reçoit rien est :

   $$\begin{align*} & 4\times3^6-6\times2^6+4\times1^6-0 \\ &= 2\,916-384+4 \\ &= 2\,536 \end{align*}$$

   Comme $4\,096-2\,536=1\,560$, **il y a $1\,560$ distributions qui conviennent**.

4. **Dix lancers.** L'univers est l'ensemble des ~10~-uplets d'entiers de ~1~ à ~6~ : il a $6^{10}=60\,466\,176$ issues, équiprobables, car le dé est équilibré et les lancers sont indépendants. Pour chaque face ~j~, on note $B_j$ l'ensemble des issues où la face ~j~ n'apparaît pas.

   On choisit ~k~ faces de $\dbinom{6}{k}$ façons, et $(6-k)^{10}$ issues ne contiennent aucune de ces faces. D'après la formule du crible, le nombre d'éléments de la réunion des ensembles $B_j$ est :

   $$\begin{align*} &6\times5^{10}-15\times4^{10}+20\times3^{10} \\ &-15\times2^{10}+6\times1^{10}-0 \end{align*}$$

   On retranche ce nombre à $6^{10}$ pour obtenir les issues où les six faces apparaissent :

   $$\begin{align*} &6^{10}-6\times5^{10}+15\times4^{10} \\ &-20\times3^{10}+15\times2^{10}-6 \\ &= 16\,435\,440 \end{align*}$$

   La probabilité cherchée est donc :

   $$\dfrac{16\,435\,440}{60\,466\,176}\approx0.272$$

   **On a environ ~27~ % de chances de voir les six faces en dix lancers.**

   **Le nombre de lancers.** Pour ~m~ lancers, on remplace l'exposant ~10~ par ~m~. Le programme suivant cherche le premier ~m~ qui convient ; `comb(6, k)` renvoie $\dbinom{6}{k}$.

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

   La probabilité est d'environ ~0.438~ pour ~12~ lancers et ~0.514~ pour ~13~ lancers. **Il faut ~13~ lancers.**
