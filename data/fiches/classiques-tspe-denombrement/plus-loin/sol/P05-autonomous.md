On part d'une seule personne et on regarde tous les traits qui en partent. Comme il n'y a que deux couleurs, l'une d'elles revient souvent, et cela suffit pour conclure.

1. On choisit une personne A. ~5~ traits partent de A, rangés dans ~2~ couleurs : d'après le principe des tiroirs, au moins ~3~ sont de la même couleur. On suppose qu'ils sont bleus et qu'ils relient A à X, Y et Z.
   - Si l'un des traits entre X, Y et Z est bleu, par exemple celui qui relie X et Y, alors A, X et Y forment un groupe uni : ces trois personnes sont amies deux à deux.
   - Si aucun de ces traits n'est bleu, ils sont tous orange : X, Y et Z forment un groupe uni de trois personnes inconnues deux à deux.
   - Si les trois traits qui partent de A sont orange, le raisonnement est le même en échangeant les deux couleurs. **Parmi six personnes, il y a donc toujours un groupe uni de trois personnes.**

2. On place les points aux sommets d'un pentagone régulier. On colorie les ~5~ côtés en bleu et les ~5~ diagonales en orange.

   ```figure
   fenetre: -2.4 ; 2.4 ; -2.1 ; 2.4
   description: Un pentagone régulier. Les 5 côtés sont bleus, en trait plein ; les 5 diagonales sont orange, en pointillés.
   ---
   A = point(0, 2, etiquette="aucune", couleur="noir")
   B = point(1.902, 0.618, etiquette="aucune", couleur="noir")
   C = point(1.176, -1.618, etiquette="aucune", couleur="noir")
   D = point(-1.176, -1.618, etiquette="aucune", couleur="noir")
   E = point(-1.902, 0.618, etiquette="aucune", couleur="noir")
   segment(A, B, couleur="bleu", epaisseur=2)
   segment(B, C, couleur="bleu", epaisseur=2)
   segment(C, D, couleur="bleu", epaisseur=2)
   segment(D, E, couleur="bleu", epaisseur=2)
   segment(E, A, couleur="bleu", epaisseur=2)
   segment(A, C, couleur="orange", trait="pointilles", epaisseur=2)
   segment(C, E, couleur="orange", trait="pointilles", epaisseur=2)
   segment(E, B, couleur="orange", trait="pointilles", epaisseur=2)
   segment(B, D, couleur="orange", trait="pointilles", epaisseur=2)
   segment(D, A, couleur="orange", trait="pointilles", epaisseur=2)
   ```

   Les deux points reliés en bleu à un même point sont ses deux voisins sur le pentagone. Ils ne sont pas voisins l'un de l'autre, donc ils sont reliés en orange : il n'y a pas de triangle bleu.

   Les deux points reliés en orange à un même point sont les extrémités du côté opposé. Ils sont voisins, donc ils sont reliés en bleu : il n'y a pas de triangle orange.

   **Aucun groupe de trois personnes n'est uni : cinq personnes ne suffisent pas.**

3. On choisit une personne A, reliée aux ~9~ autres. Si A avait au plus ~3~ amis et au plus ~5~ inconnus, il n'y aurait que ~8~ autres personnes au plus : c'est impossible. Donc A a au moins ~4~ amis ou au moins ~6~ inconnus.

   **A a au moins ~4~ amis.** On prend quatre d'entre eux. Si deux de ces personnes sont amies, elles forment avec A trois personnes amies deux à deux. Sinon, ce sont quatre personnes inconnues deux à deux.

   **A a au moins ~6~ inconnus.** On prend six d'entre eux. D'après la question 1), il y a parmi eux trois personnes amies deux à deux, et c'est terminé, ou trois personnes inconnues deux à deux. Dans ce dernier cas, on ajoute A, qui est inconnue de ces trois personnes : on obtient quatre personnes inconnues deux à deux.

   **Le résultat est démontré dans tous les cas.**

4. **Un groupe donné.** Les traits qui relient ~10~ personnes correspondent aux paires de personnes : il y en a $\dbinom{10}{2}=45$. Les lancers sont indépendants, donc ces ~45~ traits sont tous bleus avec la probabilité $\dfrac{1}{2^{45}}$, et tous orange avec la même probabilité. Ces deux évènements sont incompatibles. La probabilité que le groupe soit uni est donc :

   $$\dfrac{1}{2^{45}}+\dfrac{1}{2^{45}}=\dfrac{2}{2^{45}}=\dfrac{1}{2^{44}}$$

   **Tous les groupes.** Il y a $\dbinom{100}{10}$ groupes de ~10~ personnes. La probabilité que l'un au moins soit uni est inférieure ou égale à la somme de leurs probabilités :

   $$\dfrac{17\,310\,309\,456\,440}{2^{44}}\approx0.984$$

   **Conclusion.** Cette probabilité est strictement inférieure à ~1~. L'évènement contraire, « aucun groupe de ~10~ personnes n'est uni », a donc une probabilité non nulle : au moins un tirage le réalise. **L'assemblée cherchée existe.**

   **On n'a pourtant trouvé aucun exemple** : la preuve garantit qu'il en existe un, sans le montrer.
