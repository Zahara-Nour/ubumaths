Un polynôme du second degré n'a pas toujours de racine réelle. Qu'en est-il des polynômes de degré ~3~, ~5~, ~7~… ? Il n'existe pas de formule simple pour calculer leurs racines, mais on peut prouver qu'il y en a, puis les localiser. Tous les coefficients sont des nombres réels, et une racine est ici un réel ~x~ tel que ~P(x)=0~.

1. Démontrer que tout polynôme de degré impair a au moins une racine réelle. On commencera par expliquer pourquoi on peut supposer que le coefficient du terme de plus haut degré est ~1~, et on dira où sert le mot « impair ».
2. Un polynôme de degré pair peut-il n'avoir aucune racine réelle ? Démontrer que, si ~P~ est un polynôme de degré pair dont le coefficient du terme de plus haut degré est ~1~ et si ~P(0)<0~, alors ~P~ a au moins deux racines, une strictement négative et une strictement positive.
3. Un exemple. On considère le polynôme ~P~ défini par ~P(x)=x^5-3x^2+1~. Démontrer que ~P~ a exactement trois racines réelles.
4. Où chercher les racines ? Soit ~n~ un entier impair et ~P~ un polynôme de la forme :

   $$P(x)=x^n+a_{n-1}x^{n-1}+\cdots+a_1x+a_0$$

   On pose :

   $$M=1+|a_{n-1}|+\cdots+|a_1|+|a_0|$$

   On rappelle que la valeur absolue d'une somme est inférieure ou égale à la somme des valeurs absolues.
   a. Démontrer que ~P(-M)<0~ et que ~P(M)>0~.
   b. Écrire un programme Python qui encadre par dichotomie, dans un intervalle d'amplitude ~0.001~ au plus, une racine du polynôme de la question 3), en partant de l'intervalle $[-M\,;M]$. Laquelle des trois racines obtient-on, et pourquoi ? Trouver aussi une valeur approchée des deux autres à ~0.001~ près.
