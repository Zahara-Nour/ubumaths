« Il ne faut pas mettre tous ses œufs dans le même panier. » Que change-t-on vraiment quand on partage ses œufs entre plusieurs paniers, ou son argent entre plusieurs placements ?

1. Les œufs. On répartit ~12~ œufs dans ~k~ paniers, avec autant d'œufs dans chaque panier. Chaque panier tombe avec la probabilité ~0.1~, indépendamment des autres. Quand un panier tombe, tous ses œufs cassent. On note $C_k$ le nombre d'œufs cassés.
   a. Un seul panier : donner la loi de $C_1$, puis calculer son espérance, sa variance et son écart type.
   b. On numérote les ~k~ paniers. On note $T_i$ la variable aléatoire qui vaut ~1~ si le panier numéro ~i~ tombe, et ~0~ sinon. Exprimer $C_k$ à l'aide des $T_i$. En déduire que $E(C_k)=1.2$ et que $V(C_k)=\dfrac{12.96}{k}$.
   c. Calculer l'écart type de $C_2$, puis celui de $C_{12}$. Commenter.
2. Tout perdre, ou perdre un peu. On compare ~1~, ~2~ et ~12~ paniers.
   a. Calculer, dans chaque cas, la probabilité de casser tous les œufs.
   b. Calculer, dans chaque cas, la probabilité de casser au moins un œuf. Que gagne-t-on, et que perd-on, à partager ses œufs ?
3. L'argent. Voici un modèle très simplifié, qui n'est pas un conseil. Quand on y met $1\,000$ € pendant un an, un placement fait gagner ~150~ € avec la probabilité $\dfrac{1}{2}$, et fait perdre ~50~ € sinon. On note ~X~ le gain en euros, négatif en cas de perte.
   a. Calculer $E(X)$, $V(X)$ et l'écart type de ~X~.
   b. On partage les $1\,000$ € à parts égales entre ~n~ placements indépendants, de même loi. Le gain total est $G_n=\dfrac{X_1+X_2+\ldots+X_n}{n}$, où $X_1$, $X_2$, …, $X_n$ sont indépendantes et ont la même loi que ~X~. Calculer l'espérance, la variance et l'écart type de $G_n$.
4. Perdre de l'argent. On note ~S~ le nombre de placements gagnants parmi les ~n~.
   a. Montrer que $G_n=\dfrac{200S}{n}-50$. En déduire que l'on perd de l'argent exactement quand $S<\dfrac{n}{4}$.
   b. Calculer la probabilité de perdre de l'argent pour ~n=1~, ~n=2~, ~n=4~, puis, à la calculatrice, pour ~n=20~.
   c. À l'aide de l'inégalité de Bienaymé-Tchebychev, montrer que $P(G_n\leqslant 0)\leqslant\dfrac{4}{n}$. À partir de combien de placements est-on sûr, avec cette inégalité, que $P(G_n\leqslant 0)\leqslant 0.05$ ?
5. Deux placements inégaux. Deux autres placements indépendants ont des gains ~Y~ et ~Z~, exprimés en pourcentage de la somme placée. Ils ont la même espérance ; l'écart type de ~Y~ est ~3~ et celui de ~Z~ est ~4~. On met une part ~t~ de son argent dans le premier et le reste, ~1-t~, dans le second ($0\leqslant t\leqslant 1$). On note ~v(t)~ la variance du gain $tY+(1-t)Z$.
   a. Montrer que $v(t)=25t^2-32t+16$.
   b. Déterminer la part ~t~ qui rend cette variance minimale. Que vaut alors l'écart type du gain ? Commenter.
6. Une hypothèse essentielle. Tous les paniers sont dans la même charrette, et c'est elle qui verse ; ou bien une crise touche tous les placements de la même façon. On prend, dans la question 3), $X_1=X_2=\ldots=X_n$. Que vaut alors $V(G_n)$ ? Conclure.
