Une décomposition n'est pas une issue : certaines décompositions sont réalisées par plus d'issues que d'autres.

1.
   a. On range les nombres dans l'ordre croissant pour n'en oublier aucune : ~1+2+6~ ; ~1+3+5~ ; ~1+4+4~ ; ~2+2+5~ ; ~2+3+4~ ; ~3+3+3~. Il y a **~6~ façons**.
   b. De même : ~1+3+6~ ; ~1+4+5~ ; ~2+2+6~ ; ~2+3+5~ ; ~2+4+4~ ; ~3+3+4~. Il y a aussi **~6~ façons**.

2.
   a. Chaque dé donne ~6~ résultats, donc il y a ~6^3=216~ issues. Les dés sont équilibrés et indépendants : chaque triplet a la probabilité $\left(\dfrac{1}{6}\right)^3=\dfrac{1}{216}$. Les issues sont **équiprobables**.
   b. Pour ~1+2+6~, il y a ~3~ choix pour le dé rouge, puis ~2~ pour le dé vert, et le dernier numéro va au dé bleu : **~6~ issues**. Pour ~1+4+4~, il suffit de choisir le dé qui donne ~1~ : **~3~ issues**. Pour ~3+3+3~, les trois dés donnent ~3~ : **une seule issue**.
   c. On compte les issues de chaque décomposition.

      | Somme $9$ | Issues | Somme $10$ | Issues |
      | --- | --- | --- | --- |
      | $1+2+6$ | $6$ | $1+3+6$ | $6$ |
      | $1+3+5$ | $6$ | $1+4+5$ | $6$ |
      | $1+4+4$ | $3$ | $2+2+6$ | $3$ |
      | $2+2+5$ | $3$ | $2+3+5$ | $6$ |
      | $2+3+4$ | $6$ | $2+4+4$ | $3$ |
      | $3+3+3$ | $1$ | $3+3+4$ | $3$ |
      | Total | $25$ | Total | $27$ |

      Les issues sont équiprobables, donc **$P(S=9)=\dfrac{25}{216}$** et **$P(S=10)=\dfrac{27}{216}=\dfrac{1}{8}$**.

      Il y a autant de décompositions, mais elles **ne sont pas équiprobables** : ~3+3+3~ correspond à une seule issue, alors que toutes les décompositions de ~10~ en ont au moins ~3~.

3. On teste si la somme des trois numéros est ~s~.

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

   `total(9)` doit renvoyer ~25~ et `total(10)` doit renvoyer ~27~.

4.
   a. Les faces cachées portent les numéros ~7-a~, ~7-b~ et ~7-c~. Leur somme est ~21-(a+b+c)~, c'est-à-dire **~21-S~**.
   b. Les faces cachées donnent, elles aussi, un lancer de trois dés équilibrés : ~21-S~ a donc la même loi que ~S~. Or ~S=11~ quand ~21-S=10~, et ~S=12~ quand ~21-S=9~. Donc **$P(S=11)=\dfrac{27}{216}=\dfrac{1}{8}$** et **$P(S=12)=\dfrac{25}{216}$**.
   c. Pour un dé, l'espérance est :

      $$\dfrac{1+2+3+4+5+6}{6}=\dfrac{21}{6}=3.5$$

      ~S~ est la somme des trois numéros. Par linéarité de l'espérance, **$E(S)=3\times3.5=10.5$**. C'est bien le milieu entre ~10~ et ~11~.

5.
   a. L'écart est $\dfrac{27}{216}-\dfrac{25}{216}=\dfrac{1}{108}$, soit environ ~0.009~ : **moins de ~1~ %**.

      $E(Y)=1\times\dfrac{1}{8}+0\times\dfrac{7}{8}=\dfrac{1}{8}$. Comme ~Y^2=Y~, on a aussi $E(Y^2)=\dfrac{1}{8}$, donc :

      $$\begin{align*} V(Y) &= E(Y^2)-E(Y)^2 \\ &= \dfrac{1}{8}-\dfrac{1}{64} \\ &= \dfrac{7}{64} \end{align*}$$

   b. $\sigma=\sqrt{\dfrac{7}{64}}=\dfrac{\sqrt{7}}{8}$. Pour ~n=1000~ :

      $$\dfrac{2\sigma}{\sqrt{1000}}\approx0.021$$

      C'est plus du double de l'écart $\dfrac{1}{108}\approx0.009$. **Mille lancers ne suffisent pas** : les variations dues au hasard peuvent cacher la différence.

   c. On cherche les entiers ~n~ tels que $\dfrac{2\sigma}{\sqrt{n}}<\dfrac{1}{108}$, c'est-à-dire $\sqrt{n}>216\sigma$. Les deux membres sont positifs, donc cela revient à :

      $$n>216^2\times\dfrac{7}{64}=5103$$

      Il faut **au moins ~5104~ lancers**. Les joueurs qui ont remarqué la différence avaient beaucoup joué !
