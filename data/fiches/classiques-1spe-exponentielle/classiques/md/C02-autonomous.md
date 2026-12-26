On cherche une fonction ~f~, dérivable sur $\mathbb{R}$, telle que ~f(0)=1~ et, pour tout réel ~x~, ~f'(x)=f(x)~. On admet qu'elle existe : c'est la fonction exponentielle. La **méthode d'Euler** en construit des valeurs approchées sans aucune formule : on part du point de coordonnées $(0\,;1)$, on avance par petits pas ~h~ et, à chaque pas, on remplace la courbe par sa tangente.

1. On note ~y_k~ la valeur approchée de ~f(kh)~ obtenue après ~k~ pas. À l'aide de l'approximation linéaire, exprimer ~y_{k+1}~ en fonction de ~y_k~, puis ~y_k~ en fonction de ~k~ et de ~h~.
2. Avec ~h=0.5~, tracer la ligne brisée obtenue entre ~0~ et ~2~. Comment est-elle placée par rapport à la courbe de l'exponentielle ? Pourquoi ?
3. Écrire une fonction Python `euler(h, n)` qui renvoie la liste des abscisses et la liste des ordonnées des points obtenus après ~n~ pas ~h~. Quelle valeur approchée de ~e~ obtient-on avec ~h=1/n~ ? Étudier l'écart à ~e~ pour ~n=10~, ~n=100~ et ~n=1000~.
4. Adapter la méthode pour approcher ~f(-1)~. Que vaut le produit des valeurs approchées de ~f(1)~ et de ~f(-1)~ ? De quelle propriété de l'exponentielle se rapproche-t-on quand ~n~ est grand ?
