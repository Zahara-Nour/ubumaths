En cours, on admet qu'une variable aléatoire qui suit la loi géométrique de paramètre ~p~ a pour espérance $\dfrac{1}{p}$. On va le démontrer, puis étudier une autre attente.

Dans tout l'exercice, ~p~ est un réel tel que ~0<p<1~, et ~q=1-p~. On répète une épreuve de façon identique et indépendante ; à chaque fois, le succès a la probabilité ~p~. On note ~X~ le rang du premier succès : ~X~ suit la loi géométrique de paramètre ~p~, notée $\mathcal{G}(p)$. Pour tout entier $k\geqslant1$, on a donc $P(X=k)=q^{k-1}p$.

**Une moyenne avec une infinité de valeurs.** Quand une variable aléatoire a un nombre fini de valeurs, son espérance est la somme des produits « valeur × probabilité ». Mais ~X~ peut prendre toutes les valeurs ~1~, ~2~, ~3~, … : on ne peut pas ajouter une infinité de nombres. On s'arrête donc à la valeur ~n~, puis on regarde ce que devient la somme quand ~n~ grandit. Pour tout entier $n\geqslant1$, on pose :

$$S_n=1\times P(X=1)+2\times P(X=2)+\ldots+n\times P(X=n)$$

**Définition.** Si la suite ~(S_n)~ a une limite finie, cette limite est l'**espérance** de ~X~, notée $E(X)$. Sinon, on dit que ~X~ n'a pas d'espérance finie. La définition est la même pour toute variable aléatoire dont les valeurs sont des entiers strictement positifs.

Cette définition prolonge celle que l'on connaît. Par exemple, si les seules valeurs possibles sont ~1~, ~2~ et ~3~, les sommes ne changent plus à partir de ~n=3~ : leur limite est l'espérance habituelle.

1. **Observer.** Dans cette question, $p=\dfrac{1}{2}$.
   a. Calculer ~S_1~, ~S_2~, ~S_3~ et ~S_4~. Donner des fractions irréductibles.
   b. Écrire une fonction Python `somme(n, p)` qui renvoie la valeur de ~S_n~.
   c. Avec ce programme ou la calculatrice, donner une valeur approchée de ~S_{10}~ et de ~S_{20}~ (arrondir à $10^{-4}$ près). De quel nombre la suite ~(S_n)~ semble-t-elle se rapprocher ? Est-ce cohérent avec le cours ?
2. **Une formule pour ~S_n~.** On revient au cas général. Pour tout entier $n\geqslant1$, on pose :

   $$U_n=1+2q+3q^2+\ldots+nq^{n-1}$$

   a. Justifier que ~S_n=pU_n~.
   b. Écrire ~U_4~, puis ~qU_4~, et calculer ~U_4-qU_4~. Montrer de même que, pour tout entier $n\geqslant1$ :

      $$U_n-qU_n=1+q+q^2+\ldots+q^{n-1}-nq^n$$

   c. En déduire que :

      $$S_n=\dfrac{1-q^n}{p}-nq^n$$

      Vérifier cette formule pour $p=\dfrac{1}{2}$ et ~n=4~.
3. **La limite de ~(S_n)~.** Dans le produit ~nq^n~, le facteur ~n~ tend vers $+\infty$ et le facteur ~q^n~ tend vers ~0~ : les règles sur les limites ne permettent pas de conclure. On pose $r=\sqrt{q}$.
   a. Justifier que ~0<r<1~ et que $nq^n=(nr^n)\times r^n$.
   b. Comparer ~r^n~ à chacun des ~n~ nombres ~1~, ~r~, ~r^2~, …, $r^{n-1}$. En déduire que :

      $$nr^n\leqslant1+r+r^2+\ldots+r^{n-1}$$

      puis que $nr^n\leqslant\dfrac{1}{1-r}$.
   c. Encadrer ~nq^n~, puis déterminer sa limite.
   d. Conclure : ~X~ a-t-elle une espérance ? Si oui, laquelle ?
4. **Une seconde idée : regarder la première épreuve.** On suppose que ~X~ a une espérance finie, notée ~m~ : c'est le nombre moyen d'épreuves à faire. La première épreuve laisse deux cas. Si c'est un succès, on s'arrête. Si c'est un échec, une épreuve est faite et tout recommence comme au début, car les épreuves sont indépendantes. On admet que ~m~ est la moyenne des nombres moyens d'épreuves de ces deux cas, chacun multiplié par la probabilité du cas.
   a. Donner, dans chaque cas, le nombre moyen d'épreuves faites en tout. En déduire que :

      $$m=p\times1+q\times(1+m)$$

   b. Résoudre cette équation d'inconnue ~m~.
   c. Ce raisonnement est très court. Suffit-il, à lui seul, pour démontrer que ~X~ a une espérance ?
5. **Une autre attente.** Une urne contient une boule rouge et une boule noire. On tire une boule au hasard. Si elle est rouge, on s'arrête. Si elle est noire, on la remet dans l'urne, on ajoute une autre boule noire, puis on recommence. On note ~Y~ le nombre de tirages effectués.
   a. On suppose que les premiers tirages n'ont donné que des boules noires. Quelle est la composition de l'urne juste avant le deuxième tirage ? avant le troisième ? avant le tirage numéro ~i~ ?
   b. Montrer que, pour tout entier $k\geqslant1$, $P(Y>k)=\dfrac{1}{k+1}$. Que devient cette probabilité quand ~k~ tend vers $+\infty$ ? Interpréter.
   c. Montrer que, pour tout entier $k\geqslant1$, $P(Y=k)=\dfrac{1}{k(k+1)}$.
6. **Le nombre moyen de tirages.** Pour appliquer la définition à ~Y~, on pose, pour tout entier $n\geqslant1$ :

   $$T_n=1\times P(Y=1)+2\times P(Y=2)+\ldots+n\times P(Y=n)$$

   a. Montrer que $T_n=\dfrac{1}{2}+\dfrac{1}{3}+\ldots+\dfrac{1}{n+1}$.
   b. Soit ~k~ un entier, $k\geqslant1$. Combien y a-t-il de termes dans la somme $\dfrac{1}{k+1}+\dfrac{1}{k+2}+\ldots+\dfrac{1}{2k}$ ? Montrer que cette somme est supérieure ou égale à $\dfrac{1}{2}$.
   c. En déduire que $T_3\geqslant1$, puis minorer de même ~T_7~ et ~T_{15}~.
   d. La variable aléatoire ~Y~ a-t-elle une espérance finie ?
   e. Pour calculer le nombre moyen de tirages, un élève commence par : « Soit ~m~ l'espérance de ~Y~. » Que lui répondre ?
