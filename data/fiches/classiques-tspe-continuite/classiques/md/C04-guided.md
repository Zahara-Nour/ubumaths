Un polynôme du second degré n'a pas toujours de racine réelle. Qu'en est-il des polynômes de degré ~3~, ~5~, ~7~… ? Il n'existe pas de formule simple pour calculer leurs racines, mais on peut prouver qu'il y en a, puis les localiser. Tous les coefficients sont des nombres réels, et une racine est ici un réel ~x~ tel que ~P(x)=0~.

1. Le degré ~3~. Soit ~a~, ~b~, ~c~ trois réels et ~P~ le polynôme défini par ~P(x)=x^3+ax^2+bx+c~.
   a. Pour $x\neq0$, factoriser ~P(x)~ par ~x^3~. En déduire les limites de ~P~ en $+\infty$ et en $-\infty$.
   b. Dire que ~P(x)~ tend vers $+\infty$ quand ~x~ tend vers $+\infty$, c'est dire que ~P(x)~ dépasse n'importe quel réel donné dès que ~x~ est assez grand. Justifier qu'il existe deux réels ~u~ et ~v~ tels que ~u<v~ et $P(u)<0<P(v)$.
   c. Démontrer que ~P~ a au moins une racine.
2. Le cas général. Soit ~n~ un entier naturel impair et ~P~ un polynôme de degré ~n~.
   a. Expliquer pourquoi on peut supposer que le coefficient de ~x^n~ est ~1~. On écrit alors :

      $$P(x)=x^n+a_{n-1}x^{n-1}+\cdots+a_1x+a_0$$

   b. Démontrer que ~P~ a au moins une racine.
   c. À quel moment utilise-t-on que ~n~ est impair ?
3. Le degré pair.
   a. Donner un polynôme de degré ~2~ qui n'a pas de racine réelle.
   b. Soit ~n>=2~ un entier pair et ~P~ un polynôme de degré ~n~ dont le coefficient de ~x^n~ est ~1~. On suppose que ~P(0)<0~. Démontrer que ~P~ a au moins deux racines, une strictement négative et une strictement positive.
4. Un exemple. On considère le polynôme ~P~ défini par ~P(x)=x^5-3x^2+1~.
   a. Calculer ~P(-1)~, ~P(0)~, ~P(1)~ et ~P(2)~. En déduire que ~P~ a au moins trois racines.
   b. Montrer que, pour tout réel ~x~, $P'(x)=x(5x^3-6)$. Démontrer que l'équation $5x^3=6$ a une unique solution réelle, notée $\beta$, et que $1<\beta<2$.
   c. Dresser le tableau de variations de ~P~. Justifier que $P(\beta)<0$, puis démontrer que ~P~ a exactement trois racines.
5. Où chercher les racines ? On reprend ~P(x)=x^3+ax^2+bx+c~ et on pose ~M=1+|a|+|b|+|c|~. On rappelle que la valeur absolue d'une somme est inférieure ou égale à la somme des valeurs absolues.
   a. Soit ~x~ un réel tel que ~|x|=M~. En utilisant $M\geqslant1$, montrer que $|ax^2+bx+c|\leqslant(M-1)M^2$.
   b. En déduire que ~P(M)>0~ et que ~P(-M)<0~. Dans quel intervalle est-on sûr de trouver une racine ?
   c. On admet que cette méthode est valable pour tout degré impair : ~M~ est égal à ~1~ plus la somme des valeurs absolues des autres coefficients. Calculer ~M~ pour le polynôme de la question 4), puis ~P(-M)~ et ~P(M)~.
6. Un programme. Voici un programme Python, écrit pour le polynôme de la question 4).

   ```python
   def p(x):
       return x**5 - 3*x**2 + 1

   def dichotomie(u, v, e):
       while v - u > e:
           m = (u+v) / 2
           if p(u) * p(m) <= 0:
               v = m
           else:
               u = m
       return u, v
   ```
   a. Expliquer le test `p(u) * p(m) <= 0`. Que renvoie la fonction `dichotomie` quand ~P(u)~ et ~P(v)~ sont de signes contraires ?
   b. On exécute `dichotomie(-5, 5, 0.001)`. Combien de fois l'intervalle est-il coupé en deux ?
   c. Exécuter ce programme. Laquelle des trois racines obtient-on, et pourquoi ne voit-on pas les deux autres ?
   d. Quels appels de la fonction donnent les deux autres racines ? Donner une valeur approchée de chacune des trois racines à ~0.001~ près.
