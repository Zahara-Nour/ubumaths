On considère la suite ~(u_n)~ définie par ~u_0=3~ et, pour tout entier naturel ~n~ :

$$u_{n+1}=\dfrac{4u_n-2}{u_n+1}$$

Une telle suite est dite **homographique** : on passe d'un terme au suivant par un quotient de deux expressions du premier degré. Pour l'étudier, on cherche les **points fixes**, c'est-à-dire les nombres que la relation ne change pas : si un terme est égal à un point fixe, tous les suivants le sont aussi.

1. Premiers pas.
   a. Calculer ~u_1~ et ~u_2~ sous forme de fractions irréductibles.
   b. Démontrer que :

      $$u_{n+1}-1=\dfrac{3(u_n-1)}{u_n+1}$$

      En déduire que ~u_n>1~ pour tout entier naturel ~n~. Pourquoi la suite est-elle bien définie ?
2. Une formule pour ~u_n~.
   a. Les points fixes sont les solutions de l'équation $\dfrac{4x-2}{x+1}=x$. Montrer que ce sont ~1~ et ~2~.
   b. Pour tout entier naturel ~n~, on pose $v_n=\dfrac{u_n-2}{u_n-1}$. Démontrer que la suite ~(v_n)~ est géométrique de raison $\dfrac{2}{3}$, puis exprimer ~v_n~ en fonction de ~n~.
   c. Démontrer que $u_n=\dfrac{2-v_n}{1-v_n}$. De quel nombre ~u_n~ se rapproche-t-il quand ~n~ devient grand ?
3. Un seul point fixe. Soit ~(w_n)~ la suite définie par ~w_0=1~ et, pour tout entier naturel ~n~ :

   $$w_{n+1}=\dfrac{w_n}{1+w_n}$$

   a. Montrer que ~0~ est le seul point fixe et que ~w_n>0~ pour tout entier naturel ~n~.
   b. La méthode précédente demandait deux points fixes. On étudie ici la suite de terme général $\dfrac{1}{w_n}$. Démontrer qu'elle est arithmétique et en déduire ~w_n~ en fonction de ~n~.
