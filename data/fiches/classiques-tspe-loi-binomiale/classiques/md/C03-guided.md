Hugo Steinhaus a imaginé ce problème en hommage à son ami Stefan Banach. Un mathématicien a une boîte de ~n~ allumettes dans sa poche gauche et une autre, identique, dans sa poche droite ($n\geqslant 1$). Chaque fois qu'il a besoin d'une allumette, il choisit une poche au hasard, avec une chance sur deux pour chacune, indépendamment des fois précédentes. Il ouvre la boîte et prend une allumette.

Un jour, il ouvre une boîte et la trouve **vide**. On s'arrête là, et on note ~K~ le nombre d'allumettes qui restent dans l'autre boîte. Attention : quand il prend la dernière allumette d'une boîte, il ne remarque rien et range la boîte vide dans sa poche. On ne s'arrête que le jour où il rouvre cette boîte.

1. Un exemple avec ~n=2~. On écrit la suite des poches choisies, G pour gauche et D pour droite, jusqu'à l'ouverture d'une boîte vide.
   a. Expliquer pourquoi la suite GDGG donne ~K=1~.
   b. Quelles suites donnent ~K=2~ ? Montrer que $P(K=2)=\dfrac{1}{4}$.
   c. Écrire toutes les suites qui donnent ~K=1~, puis calculer $P(K=1)$ et $P(K=0)$.
2. Le cas général. Soit ~k~ un entier tel que $0\leqslant k\leqslant n$. On cherche d'abord la probabilité que la boîte trouvée vide soit celle de **gauche** et qu'il reste ~k~ allumettes à droite.
   a. Avant l'ouverture de la boîte vide, combien de fois a-t-il choisi la poche gauche ? La poche droite ? Combien de choix a-t-il faits en tout ?
   b. On note ~X~ le nombre de fois où il choisit la poche gauche parmi les ~2n-k~ premiers choix. Donner la loi de ~X~, puis exprimer $P(X=n)$.
   c. En déduire que $P(K=k)=\binom{2n-k}{n}\left(\dfrac{1}{2}\right)^{2n-k}$.
3. Le cas ~n=4~.
   a. Donner la loi de ~K~ sous la forme d'un tableau. Vérifier que la somme des probabilités vaut ~1~.
   b. Calculer $E(K)$ et interpréter le résultat.
4. Les valeurs les plus probables. On revient au cas général. Soit ~k~ un entier tel que $0\leqslant k\leqslant n-1$.
   a. Montrer que $\dfrac{P(K=k+1)}{P(K=k)}=\dfrac{2(n-k)}{2n-k}$.
   b. Comparer ce quotient à ~1~. Quelles sont les valeurs les plus probables de ~K~ ?
5. De vraies boîtes : ~n=50~. Après `from math import comb`, l'instruction Python `comb(a, b)` donne le coefficient binomial $\binom{a}{b}$.
   a. Écrire une fonction `proba(n, k)` qui renvoie $P(K=k)$. Calculer $P(K=0)$ pour ~n=50~.
   b. Écrire une fonction `seuil(n, c)` qui renvoie le plus petit entier ~k~ tel que $P(K\leqslant k)\geqslant c$. L'utiliser avec ~c=0.5~, puis avec ~c=0.95~. Interpréter.
   c. Calculer $E(K)$ à l'aide d'un programme.
