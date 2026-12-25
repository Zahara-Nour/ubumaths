Hugo Steinhaus a imaginé ce problème en hommage à son ami Stefan Banach. Un mathématicien a une boîte de ~n~ allumettes dans sa poche gauche et une autre, identique, dans sa poche droite ($n\geqslant 1$). Chaque fois qu'il a besoin d'une allumette, il choisit une poche au hasard, avec une chance sur deux pour chacune, indépendamment des fois précédentes. Il ouvre la boîte et prend une allumette.

Un jour, il ouvre une boîte et la trouve **vide**. On s'arrête là, et on note ~K~ le nombre d'allumettes qui restent dans l'autre boîte. Attention : quand il prend la dernière allumette d'une boîte, il ne remarque rien et range la boîte vide dans sa poche. On ne s'arrête que le jour où il rouvre cette boîte.

1. Montrer que, pour tout entier ~k~ tel que $0\leqslant k\leqslant n$ :

   $$P(K=k)=\binom{2n-k}{n}\left(\dfrac{1}{2}\right)^{2n-k}$$

   On pourra chercher combien de fois il a choisi chaque poche avant d'ouvrir la boîte vide.
2. En comparant $P(K=k+1)$ et $P(K=k)$, déterminer les valeurs les plus probables de ~K~.
3. On prend ~n=50~. À l'aide d'un programme en Python, calculer $E(K)$ et déterminer le plus petit entier ~k~ tel que $P(K\leqslant k)\geqslant 0.5$. Interpréter. Après `from math import comb`, l'instruction `comb(a, b)` donne le coefficient binomial $\binom{a}{b}$.
