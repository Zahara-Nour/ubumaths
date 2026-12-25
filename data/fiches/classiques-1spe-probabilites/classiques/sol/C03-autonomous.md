Une décomposition n'est pas une issue : certaines décompositions sont réalisées par plus d'issues que d'autres.

1. Avec des dés de trois couleurs, une issue est un triplet de numéros. Il y a ~6^3=216~ issues, équiprobables car les dés sont équilibrés et indépendants.

   Une décomposition en trois nombres différents correspond à ~6~ issues (~3~ choix pour le premier dé, puis ~2~ pour le deuxième). Avec deux nombres égaux, elle correspond à ~3~ issues (on choisit le dé qui donne l'autre nombre). Avec trois nombres égaux, à une seule issue.

   | Somme $9$ | Issues | Somme $10$ | Issues |
   | --- | --- | --- | --- |
   | $1+2+6$ | $6$ | $1+3+6$ | $6$ |
   | $1+3+5$ | $6$ | $1+4+5$ | $6$ |
   | $1+4+4$ | $3$ | $2+2+6$ | $3$ |
   | $2+2+5$ | $3$ | $2+3+5$ | $6$ |
   | $2+3+4$ | $6$ | $2+4+4$ | $3$ |
   | $3+3+3$ | $1$ | $3+3+4$ | $3$ |
   | Total | $25$ | Total | $27$ |

   Donc **$P(S=9)=\dfrac{25}{216}$** et **$P(S=10)=\dfrac{27}{216}=\dfrac{1}{8}$**. Il y a autant de décompositions, mais elles **ne sont pas équiprobables** : ~3+3+3~ correspond à une seule issue.

2. On parcourt toutes les issues et on compte celles dont la somme est ~s~.

   ```python
   def total(s):
       t = 0
       for a in range(1, 7):
           for b in range(1, 7):
               for c in range(1, 7):
                   if a + b + c == s:
                       t = t + 1
       return t
   ```

   `total(9)` doit donner ~25~.

3. Si les dés donnent ~a~, ~b~ et ~c~, les faces cachées portent ~7-a~, ~7-b~ et ~7-c~ : leur somme est ~21-S~. Elles donnent, elles aussi, un lancer de trois dés équilibrés, donc ~21-S~ a la même loi que ~S~. Or ~S=11~ quand ~21-S=10~, et ~S=12~ quand ~21-S=9~. Donc **$P(S=11)=\dfrac{1}{8}$** et **$P(S=12)=\dfrac{25}{216}$**.

   L'espérance du numéro d'un dé est $\dfrac{1+2+3+4+5+6}{6}=3.5$. Par linéarité, **$E(S)=3\times3.5=10.5$**.

4. ~Y~ vaut ~1~ avec la probabilité $\dfrac{1}{8}$, donc $E(Y)=\dfrac{1}{8}$. Comme ~Y^2=Y~ :

   $$\begin{align*} V(Y) &= E(Y^2)-E(Y)^2 \\ &= \dfrac{1}{8}-\dfrac{1}{64} \\ &= \dfrac{7}{64} \end{align*}$$

   L'écart entre les deux probabilités est $\dfrac{27}{216}-\dfrac{25}{216}=\dfrac{1}{108}$. On veut $\dfrac{2\sigma}{\sqrt{n}}<\dfrac{1}{108}$, c'est-à-dire $\sqrt{n}>216\sigma$. Les deux membres sont positifs, donc cela revient à :

   $$n>216^2\times\dfrac{7}{64}=5103$$

   Il faut **au moins ~5104~ lancers**. Mille lancers ne suffisent pas : on aurait $\dfrac{2\sigma}{\sqrt{1000}}\approx0.021$, plus du double de $\dfrac{1}{108}\approx0.009$.
