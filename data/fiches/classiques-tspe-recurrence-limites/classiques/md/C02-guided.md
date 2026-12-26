Une quantité augmente de ~1~ % à chaque étape. Finit-elle par dépasser n'importe quel nombre ? Une inégalité qui porte le nom de Jacques Bernoulli permet de répondre, et donne la limite de toutes les suites $(q^n)$.

1. L'inégalité de Bernoulli. Soit ~x~ un réel tel que ~x> -1~. On veut démontrer par récurrence que, pour tout entier naturel ~n~, ~(1+x)^n>=1+n x~.
   a. Vérifier l'inégalité pour ~n=0~.
   b. Soit ~n~ un entier naturel tel que ~(1+x)^n>=1+n x~. Montrer que ~(1+x)^{n+1}>=(1+n x)(1+x)~. Où utilise-t-on l'hypothèse ~x> -1~ ?
   c. Développer ~(1+n x)(1+x)~, puis conclure.
2. Le cas ~q>1~. On pose ~x=q-1~.
   a. Montrer que, pour tout entier naturel ~n~, ~q^n>=1+n x~.
   b. En déduire la limite de la suite $(q^n)$.
3. Le cas ~-1<q<=1~.
   a. On suppose que ~0<q<1~. En appliquant la question 2) au nombre $\dfrac{1}{q}$, déterminer la limite de $(q^n)$.
   b. On suppose que ~-1<q<0~. Justifier que, pour tout entier naturel ~n~, $-\left|q\right|^n\leqslant q^n\leqslant\left|q\right|^n$. En déduire la limite de $(q^n)$.
   c. Que dire de la suite $(q^n)$ si ~q=0~ ? si ~q=1~ ?
4. Le cas ~q<=-1~.
   a. On suppose que ~q=-1~. Que valent les termes de rang pair ? de rang impair ? La suite $(q^n)$ a-t-elle une limite ?
   b. On suppose que ~q< -1~. Pour tout entier naturel ~p~, on a $q^{2p}=\left(q^2\right)^p$ et $q^{2p+1}=q\times\left(q^2\right)^p$. En déduire les limites des suites $\left(q^{2p}\right)$ et $\left(q^{2p+1}\right)$. La suite $(q^n)$ a-t-elle une limite ?
5. Résumer dans un tableau le comportement de la suite $(q^n)$ selon la valeur du réel ~q~.
6. Une quantité vaut ~1~ au départ et augmente de ~1~ % à chaque étape : après ~n~ étapes, elle vaut $1.01^n$.
   a. D'après l'inégalité de Bernoulli, à partir de quel rang est-on certain que $1.01^n>1000$ ?
   b. Écrire un programme Python qui affiche le premier entier ~n~ tel que $1.01^n>1000$.
   c. Comparer les deux résultats. À quoi l'inégalité de Bernoulli sert-elle, et que ne dit-elle pas ?
