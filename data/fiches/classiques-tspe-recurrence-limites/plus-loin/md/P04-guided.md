Peut-on ranger tous les nombres d'un ensemble dans une liste, même sans fin ? En 1874, Georg Cantor a démontré que c'est impossible pour les nombres réels, avec des intervalles emboîtés comme dans cet exercice.

**Définition.** **Numéroter** un ensemble, c'est trouver une suite ~(x_n)~, définie pour ~n>=1~, dont les termes sont des éléments de cet ensemble et où **chacun** de ses éléments apparaît au moins une fois. Par exemple, la suite des entiers pairs, ~0~, ~2~, ~4~, ~6~…, de terme général ~x_n=2n-2~, numérote l'ensemble des entiers naturels pairs : l'entier pair ~2k~ y a le numéro ~k+1~.

1. **Les entiers relatifs.** On range les entiers relatifs dans l'ordre suivant : ~0~, ~1~, ~-1~, ~2~, ~-2~, ~3~, ~-3~… Le premier terme est ~x_1=0~.
   a. Quel est le numéro de ~100~ ? Et celui de ~-100~ ?
   b. Exprimer ~x_{2k}~ en fonction de ~k~ pour ~k>=1~, et ~x_{2k+1}~ en fonction de ~k~ pour ~k>=0~. En déduire qu'on a bien numéroté l'ensemble des entiers relatifs.
2. **Les fractions.** On considère toutes les fractions $\dfrac{p}{q}$, où ~p~ et ~q~ sont des entiers supérieurs ou égaux à ~1~. On les range par somme ~p+q~ croissante et, quand la somme est la même, par numérateur ~p~ croissant. La liste commence ainsi :

   $$\dfrac{1}{1},\ \dfrac{1}{2},\ \dfrac{2}{1},\ \dfrac{1}{3},\ \dfrac{2}{2},\ \dfrac{3}{1},\ \ldots$$

   a. Écrire les quatre fractions suivantes de la liste.
   b. Soit ~s~ un entier supérieur ou égal à ~2~. Combien de fractions de la liste ont une somme ~p+q~ égale à ~s~ ?
   c. En déduire que la fraction $\dfrac{p}{q}$, de somme ~s=p+q~, a pour numéro :

      $$\dfrac{(s-1)(s-2)}{2}+p$$

   d. Quel est le numéro de $\dfrac{3}{4}$ ? Quelle est la 50e fraction de la liste ?
   e. Pourquoi peut-on en déduire que les nombres rationnels strictement positifs se numérotent ?
3. **Une construction pour les réels.** On veut démontrer que les réels de l'intervalle $[0\,;1]$ ne se numérotent pas. On raisonne par l'absurde : on suppose qu'une suite ~(x_n)~, définie pour ~n>=1~, les contient tous. On construit alors des intervalles ~I_0~, ~I_1~, ~I_2~…, chacun contenu dans le précédent. On part de $I_0=[0\,;1]$. Pour passer de ~I_n~ à ~I_{n+1}~, on applique cette règle :

   - on coupe ~I_n~ en trois intervalles fermés de même longueur (deux intervalles voisins ont une extrémité commune) ;
   - si le premier des trois ne contient pas ~x_{n+1}~, on le garde : c'est ~I_{n+1}~ ;
   - sinon, on garde le dernier des trois.

   a. Pour s'entraîner : on suppose que la liste commence par ~x_1=0.5~, ~x_2=0.2~ et ~x_3=0~. Déterminer ~I_1~, ~I_2~ et ~I_3~.
   b. On revient au cas général. Justifier que ~x_{n+1}~ ne peut pas appartenir à la fois au premier et au dernier des trois intervalles. En déduire que ~x_{n+1}~ n'appartient pas à ~I_{n+1}~.
   c. Démontrer par récurrence que ~I_n~ a pour longueur $\dfrac{1}{3^n}$ pour tout entier naturel ~n~.
4. **Un réel oublié.** Pour tout entier naturel ~n~, on note $I_n=[a_n\,;b_n]$.
   a. Justifier que la suite ~(a_n)~ est croissante, que la suite ~(b_n)~ est décroissante et que $a_n\leqslant b_n\leqslant1$. En déduire que ~(a_n)~ converge. On note $\ell$ sa limite.
   b. On fixe un entier naturel ~n~. Démontrer que, pour tout entier ~m>=n~ :

      $$a_n\leqslant a_m\leqslant b_n$$

      En déduire que $\ell$ appartient à ~I_n~.
   c. Le nombre $\ell$ appartient donc à tous les intervalles ~I_n~. Démontrer que $\ell$ est différent de ~x_n~ pour tout entier ~n>=1~, puis conclure.
5. **Les irrationnels.**
   a. En utilisant la question 2), expliquer comment numéroter les nombres rationnels de l'intervalle $[0\,;1]$.
   b. On suppose qu'une suite ~(y_n)~, définie pour ~n>=1~, numérote les nombres irrationnels de $[0\,;1]$. Aboutir à une contradiction. Que peut-on en conclure ?
