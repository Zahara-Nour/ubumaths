On calcule d'abord ~S_n~ par une formule, puis on cherche sa limite : c'est la définition de l'espérance. La seconde attente montre que cette limite n'est pas toujours un nombre.

1. Pour tout entier ~k~ de ~1~ à ~n~, $k\times P(X=k)=kq^{k-1}p$. En mettant ~p~ en facteur dans la somme, on obtient ~S_n=pU_n~. On écrit ensuite :

   $$\begin{align*} U_n &= 1+2q+3q^2+\ldots+nq^{n-1} \\ qU_n &= q+2q^2+3q^3+\ldots+nq^n \end{align*}$$

   Pour ~k~ de ~1~ à ~n-1~, la puissance ~q^k~ apparaît ~k+1~ fois dans ~U_n~ et ~k~ fois dans ~qU_n~ : dans la différence, il en reste une. Le terme ~1~ n'est que dans ~U_n~, et ~nq^n~ n'est que dans ~qU_n~. Donc :

   $$U_n-qU_n=1+q+q^2+\ldots+q^{n-1}-nq^n$$

   Or ~U_n-qU_n=(1-q)U_n~, c'est-à-dire ~pU_n~, donc ~S_n~. De plus, comme $q\neq1$, la somme $1+q+\ldots+q^{n-1}$ vaut $\dfrac{1-q^n}{1-q}$, c'est-à-dire $\dfrac{1-q^n}{p}$. Donc :

   $$S_n=\dfrac{1-q^n}{p}-nq^n$$

   **Vérification.** Pour $p=\dfrac{1}{2}$, on calcule ~S_4~ avec la définition, puis avec la formule :

   $$\begin{align*} S_4 &= 1\times\dfrac{1}{2}+2\times\dfrac{1}{4}+3\times\dfrac{1}{8}+4\times\dfrac{1}{16} \\ &= \dfrac{8+8+6+4}{16}=\dfrac{13}{8} \\ S_4 &= 2\times\dfrac{15}{16}-4\times\dfrac{1}{16} \\ &= \dfrac{15}{8}-\dfrac{2}{8}=\dfrac{13}{8} \end{align*}$$

   **Les deux résultats sont égaux.**

2. **Une majoration.** Comme ~0<q<1~, on a ~0<r<1~. Les puissances de ~r~ diminuent donc quand l'exposant augmente : chacun des ~n~ nombres ~1~, ~r~, ~r^2~, …, $r^{n-1}$ est supérieur à ~r^n~. Leur somme est donc supérieure à ~n~ fois ~r^n~ :

   $$nr^n\leqslant1+r+r^2+\ldots+r^{n-1}$$

   Cette somme est égale à $\dfrac{1-r^n}{1-r}$. Comme $1-r^n\leqslant1$ et ~1-r>0~, on obtient $nr^n\leqslant\dfrac{1}{1-r}$.

   **La limite de ~nq^n~.** On a ~q=r^2~, donc $nq^n=(nr^n)\times r^n$. On multiplie l'inégalité précédente par ~r^n~, qui est positif :

   $$0\leqslant nq^n\leqslant\dfrac{r^n}{1-r}$$

   Le nombre ~r~ ne dépend pas de ~n~ et ~0<r<1~, donc ~r^n~ tend vers ~0~, et le membre de droite aussi. D'après le théorème des gendarmes :

   $$\lim\limits_{n \to +\infty} nq^n=0$$

   **Conclusion.** Comme ~q^n~ tend vers ~0~, $\dfrac{1-q^n}{p}$ tend vers $\dfrac{1}{p}$. Par différence, ~(S_n)~ a une limite finie : **~X~ a une espérance, et $E(X)=\dfrac{1}{p}$.**

3. Si la première épreuve est un succès (probabilité ~p~), on a fait ~1~ épreuve. Si c'est un échec (probabilité ~q~), une épreuve est faite et il en faut encore ~m~ en moyenne, soit ~1+m~ en tout. Donc :

   $$m=p\times1+q\times(1+m)$$

   On développe, puis on utilise ~p+q=1~ :

   $$\begin{align*} m &= p+q+qm \\ m-qm &= 1 \\ pm &= 1 \end{align*}$$

   Comme $p\neq0$, on retrouve **$m=\dfrac{1}{p}$**.

   **Ce raisonnement ne suffit pas.** On a supposé dès le départ que ~X~ a une espérance finie. Le calcul montre seulement ceci : si l'espérance existe, elle vaut $\dfrac{1}{p}$. C'est la question 2) qui démontre qu'elle existe.

4.
   a. Tant que l'on tire des noires, l'urne gagne une boule noire à chaque tirage. Avant le tirage numéro ~i~, elle contient donc une rouge et ~i~ noires, et ce tirage donne une noire avec la probabilité $\dfrac{i}{i+1}$. Voici l'arbre des trois premiers tirages (R pour rouge, N pour noire) :

      ```probtree
      R:1/2
      N:1/2
        R:1/3
        N:2/3
          R:1/4
          N:3/4
      ```

      L'évènement $\{Y>k\}$ signifie que les ~k~ premiers tirages donnent tous une noire. On multiplie les probabilités le long du chemin ; chaque numérateur se simplifie avec le dénominateur précédent :

      $$P(Y>k)=\dfrac{1}{2}\times\dfrac{2}{3}\times\ldots\times\dfrac{k}{k+1}=\dfrac{1}{k+1}$$

      Pour ~k=1~, $P(Y=1)=\dfrac{1}{2}$. Pour $k\geqslant2$, l'évènement $\{Y>k-1\}$ est formé des évènements incompatibles $\{Y=k\}$ et $\{Y>k\}$, donc :

      $$\begin{align*} P(Y=k) &= P(Y>k-1)-P(Y>k) \\ &= \dfrac{1}{k}-\dfrac{1}{k+1} \\ &= \dfrac{1}{k(k+1)} \end{align*}$$

      Cette formule donne aussi $\dfrac{1}{2}$ pour ~k=1~ : **elle est vraie pour tout entier $k\geqslant1$**.

      La probabilité d'avoir tiré la boule rouge en ~k~ tirages au plus est $1-\dfrac{1}{k+1}$, qui tend vers ~1~ quand ~k~ tend vers $+\infty$. **On est donc presque sûr de finir par la tirer.**

   b. On applique la définition. Pour tout entier $k\geqslant1$, $k\times P(Y=k)=\dfrac{1}{k+1}$. La somme à étudier, notée ~T_n~, est donc :

      $$T_n=\dfrac{1}{2}+\dfrac{1}{3}+\ldots+\dfrac{1}{n+1}$$

      La somme $\dfrac{1}{k+1}+\dfrac{1}{k+2}+\ldots+\dfrac{1}{2k}$ a ~k~ termes, tous supérieurs ou égaux à $\dfrac{1}{2k}$. Elle est donc supérieure ou égale à $k\times\dfrac{1}{2k}=\dfrac{1}{2}$. Avec ~k=2~, puis ~k=4~, puis ~k=8~ :

      $$\begin{align*} T_3 &= T_1+\dfrac{1}{3}+\dfrac{1}{4}\geqslant\dfrac{1}{2}+\dfrac{1}{2} \\ T_7 &= T_3+\dfrac{1}{5}+\ldots+\dfrac{1}{8}\geqslant1+\dfrac{1}{2} \\ T_{15} &= T_7+\dfrac{1}{9}+\ldots+\dfrac{1}{16}\geqslant\dfrac{3}{2}+\dfrac{1}{2} \end{align*}$$

      On peut continuer sans fin, en doublant ~k~ : on ajoute chaque fois au moins $\dfrac{1}{2}$. La suite ~(T_n)~ finit donc par dépasser n'importe quel nombre. Comme elle est croissante, elle reste ensuite au-dessus : elle n'a pas de limite finie. **~Y~ n'a pas d'espérance finie.** On est presque sûr de tirer la boule rouge, mais le nombre moyen de tirages n'existe pas.

      Pour ~Y~, écrire « soit ~m~ l'espérance » comme à la question 3) n'aurait donc aucun sens : il faut d'abord savoir qu'elle existe.
