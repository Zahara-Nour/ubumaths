Pierre Bouguer (1729), puis Johann Heinrich Lambert (1760), étudient comment la lumière s'affaiblit en traversant un milieu transparent. August Beer complète leur loi en 1852 : c'est la loi de Beer-Lambert. On l'applique ici à la lumière du jour qui descend dans l'eau, avec des nombres simplifiés.

La profondeur ~x~ est en mètres, avec ~x>=0~. La lumière qui reste à la profondeur ~x~ est en pourcentage de celle qui entre dans l'eau : elle vaut ~100~ à la surface.

**Principe.** Une couche d'eau très mince, d'épaisseur ~h~ mètres, absorbe environ la fraction ~k h~ de la lumière qu'elle reçoit. Le reste passe dans la couche suivante. Le nombre ~k>0~, en $\text{m}^{-1}$ (« par mètre »), dépend de l'eau.

1. Des couches à une équation. Dans un lac clair, ~k=0.1~. On note ~L(x)~ la lumière qui reste à la profondeur ~x~ dans ce lac. La fonction ~L~ est dérivable sur $[0\,;+\infty[$ et ~L(0)=100~.
   a. On découpe l'eau en couches de ~1~ m. Selon le principe, quel pourcentage de la lumière reçue chaque couche absorbe-t-elle ? Exprimer la lumière qui reste après ~n~ couches. Combien en reste-t-il à ~10~ m ?
   b. Dans une couche de ~1~ m, le bas reçoit moins de lumière que le haut : le calcul est plus précis avec des couches plus minces. Calculer la lumière qui reste à ~10~ m avec des couches de ~0.5~ m, puis avec des couches de ~0.1~ m.
   c. Une couche mince va de la profondeur ~x~ à la profondeur ~x+h~. Justifier que $L(x+h)-L(x)\approx-0.1\,h\,L(x)$. Diviser par ~h~, puis faire tendre ~h~ vers ~0~. Quelle équation différentielle la fonction ~L~ vérifie-t-elle ?
2. La loi dans le lac clair.
   a. Déterminer ~L(x)~ pour tout ~x>=0~.
   b. Calculer ~L(10)~ et comparer aux trois résultats de la question 1).
   c. Déterminer le sens de variation de ~L~ et sa limite en $+\infty$. Dans ce modèle, existe-t-il une profondeur où il n'y a plus du tout de lumière ?
   d. Calculer la profondeur ~a~ où il reste la moitié de la lumière. Montrer que $L(x+a)=\dfrac{L(x)}{2}$ pour tout ~x>=0~. Que reste-t-il à la profondeur ~2a~ ?
3. Jusqu'où poussent les algues ? On retient la règle suivante : pour vivre, il leur faut au moins ~1~ % de la lumière de la surface.
   a. Jusqu'à quelle profondeur les algues peuvent-elles vivre dans le lac clair ?
   b. Même question, en fonction de ~k~, dans une eau de coefficient ~k~.
   c. En 1865, Angelo Secchi mesure la clarté de l'eau avec un disque blanc, descendu au bout d'une corde. On note ~s~ la profondeur, en mètres, où le disque disparaît. Les biologistes utilisent la règle approchée $k=\dfrac{1.7}{s}$. Exprimer la profondeur limite des algues en fonction de ~s~. Montrer que la lumière qui reste à la profondeur ~s~ est la même dans toutes les eaux.
   d. Dans un étang, le disque disparaît à ~2~ m. Calculer ~k~ et la profondeur limite des algues.
4. Une couche trouble. Après un orage, les ~3~ premiers mètres du lac clair deviennent troubles : pour eux, ~k=0.5~. En dessous, l'eau reste claire : ~k=0.1~. On note ~T(x)~ la lumière qui reste alors à la profondeur ~x~, avec ~T(0)=100~.
   a. Déterminer ~T(x)~ pour ~x~ dans $[0\,;3]$, puis calculer ~T(3)~.
   b. Quelle équation différentielle ~T~ vérifie-t-elle sur $[3\,;+\infty[$ ? En utilisant la valeur de ~T(3)~, déterminer ~T(x)~ pour ~x>=3~.
   c. Jusqu'à quelle profondeur les algues peuvent-elles vivre après l'orage ? Combien de mètres ont-elles perdus ? Expliquer ce nombre : quelle épaisseur d'eau claire absorbe autant que les ~3~ m d'eau trouble ?
5. Pourquoi tout devient bleu. L'eau n'absorbe pas également toutes les couleurs. Dans une eau très pure, ~k=0.35~ pour le rouge et ~k=0.02~ pour le bleu. On note ~R(x)~ et ~B(x)~ le rouge et le bleu qui restent à la profondeur ~x~, chacun en pourcentage de la même couleur à la surface.
   a. Donner ~R(x)~ et ~B(x)~. Les calculer à ~5~ m, puis à ~20~ m.
   b. Simplifier $\dfrac{B(x)}{R(x)}$. À partir de quelle profondeur ce quotient est-il supérieur ou égal à ~100~ ?
   c. Un poisson rouge ne renvoie que la lumière rouge. Pourquoi paraît-il presque noir à ~20~ m de profondeur ?
   d. À cette profondeur, un plongeur éclaire le poisson avec une lampe blanche, dont la lumière contient du rouge. La lampe et les yeux du plongeur sont à ~1~ m du poisson. Quel pourcentage du rouge de la lampe reste-t-il après l'aller et le retour dans l'eau ? Que voit le plongeur ?
