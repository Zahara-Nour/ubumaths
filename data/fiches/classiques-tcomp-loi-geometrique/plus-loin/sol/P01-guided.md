On calcule d'abord ~S_n~ par une formule, puis on cherche sa limite : c'est la définition de l'espérance. La seconde attente montre que cette limite n'est pas toujours un nombre.

1.
   a. Pour $p=\dfrac{1}{2}$, on a $P(X=k)=\dfrac{1}{2^k}$. On ajoute un terme à chaque étape :

      $$\begin{align*} S_1 &= 1\times\dfrac{1}{2}=\dfrac{1}{2} \\ S_2 &= \dfrac{1}{2}+2\times\dfrac{1}{4}=1 \\ S_3 &= 1+3\times\dfrac{1}{8}=\dfrac{11}{8} \\ S_4 &= \dfrac{11}{8}+4\times\dfrac{1}{16}=\dfrac{13}{8} \end{align*}$$

   b. On ajoute les produits $k\times P(X=k)$, pour ~k~ de ~1~ à ~n~ :

      ```python
      def somme(n, p):
          s = 0
          for k in range(1, n + 1):
              proba = (1 - p)**(k - 1) * p
              s = s + k * proba
          return s
      ```

   c. `somme(10, 0.5)` donne $S_{10}\approx1.9883$ et `somme(20, 0.5)` donne $S_{20}\approx2.0000$. **La suite semble se rapprocher de ~2~.** C'est cohérent avec le cours, car $\dfrac{1}{p}=2$ pour $p=\dfrac{1}{2}$.

2.
   a. Pour tout entier ~k~ de ~1~ à ~n~, le terme $k\times P(X=k)$ est égal à $kq^{k-1}p$. On met ~p~ en facteur dans la somme :

      $$S_n=p\left(1+2q+3q^2+\ldots+nq^{n-1}\right)$$

      Donc **~S_n=pU_n~**.

   b. Pour ~n=4~, on écrit les mêmes puissances de ~q~ les unes sous les autres :

      $$\begin{align*} U_4 &= 1+2q+3q^2+4q^3 \\ qU_4 &= q+2q^2+3q^3+4q^4 \end{align*}$$

      On soustrait :

      $$U_4-qU_4=1+q+q^2+q^3-4q^4$$

      Dans le cas général, pour ~k~ de ~1~ à ~n-1~, la puissance ~q^k~ apparaît ~k+1~ fois dans ~U_n~ et ~k~ fois dans ~qU_n~ : il en reste une. Le terme ~1~ n'est que dans ~U_n~, et le terme ~nq^n~ n'est que dans ~qU_n~. On obtient **la formule demandée**.

   c. D'une part, ~U_n-qU_n=(1-q)U_n~. Comme ~1-q=p~, c'est ~pU_n~, donc ~S_n~. D'autre part, comme $q\neq1$ :

      $$1+q+\ldots+q^{n-1}=\dfrac{1-q^n}{1-q}=\dfrac{1-q^n}{p}$$

      En remplaçant dans l'égalité de la question 2) b), on obtient :

      $$S_n=\dfrac{1-q^n}{p}-nq^n$$

      Pour $p=\dfrac{1}{2}$ et ~n=4~, on a $q^4=\dfrac{1}{16}$. La formule donne :

      $$\begin{align*} S_4 &= 2\times\dfrac{15}{16}-4\times\dfrac{1}{16} \\ &= \dfrac{15}{8}-\dfrac{2}{8}=\dfrac{13}{8} \end{align*}$$

      **C'est bien la valeur de la question 1) a).**

3.
   a. On a ~0<q<1~. La fonction racine carrée est strictement croissante, donc $\sqrt{0}<\sqrt{q}<\sqrt{1}$, c'est-à-dire ~0<r<1~. De plus, ~q=r^2~, donc $q^n=r^n\times r^n$ et $nq^n=(nr^n)\times r^n$.

   b. Comme ~0<r<1~, les puissances de ~r~ diminuent quand l'exposant augmente. Les nombres ~1~, ~r~, ~r^2~, …, $r^{n-1}$ ont tous un exposant inférieur à ~n~ : **chacun est supérieur à ~r^n~**. Il y en a ~n~, donc leur somme est supérieure à ~n~ fois ~r^n~ :

      $$nr^n\leqslant1+r+r^2+\ldots+r^{n-1}$$

      Cette somme est égale à $\dfrac{1-r^n}{1-r}$. Or $1-r^n\leqslant1$ et ~1-r>0~, donc :

      $$nr^n\leqslant\dfrac{1}{1-r}$$

   c. On multiplie l'inégalité de la question 3) b) par ~r^n~, qui est positif. D'après la question 3) a) :

      $$0\leqslant nq^n\leqslant\dfrac{r^n}{1-r}$$

      Le nombre ~r~ ne dépend pas de ~n~, et ~0<r<1~ : donc $\lim\limits_{n \to +\infty} r^n=0$, et le membre de droite tend vers ~0~. D'après le théorème des gendarmes :

      $$\lim\limits_{n \to +\infty} nq^n=0$$

   d. On reprend la formule de la question 2) c). Comme ~0<q<1~, ~q^n~ tend vers ~0~, donc $\dfrac{1-q^n}{p}$ tend vers $\dfrac{1}{p}$. De plus, ~nq^n~ tend vers ~0~. Par différence, ~(S_n)~ a une limite finie : **~X~ a une espérance, et $E(X)=\dfrac{1}{p}$.**

4.
   a. Si la première épreuve est un succès (probabilité ~p~), on a fait ~1~ épreuve. Si c'est un échec (probabilité ~q~), une épreuve est déjà faite et il en faut encore ~m~ en moyenne, soit ~1+m~ en tout. On multiplie chaque moyenne par la probabilité de son cas, puis on ajoute :

      $$m=p\times1+q\times(1+m)$$

   b. On développe, puis on utilise ~p+q=1~ :

      $$\begin{align*} m &= p+q+qm \\ m-qm &= 1 \\ pm &= 1 \end{align*}$$

      Comme $p\neq0$, on obtient **$m=\dfrac{1}{p}$**.

   c. **Non.** On a supposé dès le départ que ~X~ a une espérance finie ~m~. Le calcul montre seulement ceci : si l'espérance existe, elle vaut $\dfrac{1}{p}$. C'est la question 3) qui démontre qu'elle existe.

5.
   a. À chaque boule noire tirée, l'urne gagne une boule noire. Avant le deuxième tirage, elle contient **une rouge et deux noires** ; avant le troisième, **une rouge et trois noires**. Avant le tirage numéro ~i~, on a ajouté ~i-1~ boules noires : l'urne contient **une rouge et ~i~ noires**.

   b. D'après la question 5) a), si les tirages précédents ont donné des noires, le tirage numéro ~i~ donne une noire avec la probabilité $\dfrac{i}{i+1}$. Voici l'arbre des trois premiers tirages (R pour rouge, N pour noire) :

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

      Quand ~k~ tend vers $+\infty$, cette probabilité **tend vers ~0~**. La probabilité d'avoir tiré la boule rouge en ~k~ tirages au plus est $1-\dfrac{1}{k+1}$ : elle est aussi proche de ~1~ que l'on veut, si ~k~ est assez grand. **On est presque sûr de finir par tirer la rouge.**

   c. Pour ~k=1~, $P(Y=1)=\dfrac{1}{2}$, et la formule donne bien $\dfrac{1}{1\times2}$. Pour $k\geqslant2$, l'évènement $\{Y>k-1\}$ est formé des évènements incompatibles $\{Y=k\}$ et $\{Y>k\}$. Donc :

      $$\begin{align*} P(Y=k) &= P(Y>k-1)-P(Y>k) \\ &= \dfrac{1}{k}-\dfrac{1}{k+1} \\ &= \dfrac{k+1-k}{k(k+1)}=\dfrac{1}{k(k+1)} \end{align*}$$

6.
   a. Pour tout entier ~k~ de ~1~ à ~n~, on simplifie par ~k~ :

      $$k\times P(Y=k)=\dfrac{k}{k(k+1)}=\dfrac{1}{k+1}$$

      On ajoute ces termes pour ~k~ de ~1~ à ~n~ : **$T_n=\dfrac{1}{2}+\dfrac{1}{3}+\ldots+\dfrac{1}{n+1}$**.

   b. Les dénominateurs vont de ~k+1~ à ~2k~ : il y a **~k~ termes**. Chaque dénominateur est inférieur ou égal à ~2k~, donc chaque terme est supérieur ou égal à $\dfrac{1}{2k}$. La somme est donc supérieure ou égale à $k\times\dfrac{1}{2k}=\dfrac{1}{2}$.

   c. On a $T_1=\dfrac{1}{2}$. On applique la question 6) b) avec ~k=2~, puis ~k=4~, puis ~k=8~ :

      $$\begin{align*} T_3 &= T_1+\dfrac{1}{3}+\dfrac{1}{4}\geqslant\dfrac{1}{2}+\dfrac{1}{2} \\ T_7 &= T_3+\dfrac{1}{5}+\ldots+\dfrac{1}{8}\geqslant1+\dfrac{1}{2} \\ T_{15} &= T_7+\dfrac{1}{9}+\ldots+\dfrac{1}{16}\geqslant\dfrac{3}{2}+\dfrac{1}{2} \end{align*}$$

      Donc **$T_3\geqslant1$, $T_7\geqslant\dfrac{3}{2}$ et $T_{15}\geqslant2$**.

   d. On peut continuer sans fin : avec ~k=16~, ~k=32~ et ainsi de suite, on ajoute chaque fois au moins $\dfrac{1}{2}$. La suite ~(T_n)~ finit donc par dépasser n'importe quel nombre. De plus, elle est croissante, car on n'ajoute que des termes positifs : une fois un nombre dépassé, elle reste au-dessus. Elle ne peut donc pas avoir de limite finie. **~Y~ n'a pas d'espérance finie** : on est presque sûr de tirer la boule rouge, mais le nombre moyen de tirages n'existe pas.

   e. **Cette phrase suppose que l'espérance de ~Y~ existe, et c'est faux.** Tout calcul fait ensuite avec ~m~ n'aurait aucun sens. Avant de calculer une espérance en lui donnant un nom, il faut savoir qu'elle existe.
