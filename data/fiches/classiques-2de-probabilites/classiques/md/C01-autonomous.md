En 1754, dans l'article « Croix ou pile » de l'*Encyclopédie*, le mathématicien d'Alembert pose cette question : on lance une pièce équilibrée deux fois ; quelle est la probabilité d'obtenir au moins une fois pile ?

Il défend la réponse $\dfrac{2}{3}$. Voici son raisonnement. Si pile sort au premier lancer, la partie est finie. Il reste donc trois cas : P (pile tout de suite), FP (face, puis pile) et FF (deux fois face). Deux cas sur trois sont favorables.

1. Calculer la vraie probabilité de deux façons : en effectuant toujours les deux lancers, puis avec l'arbre pondéré de la partie qui s'arrête au premier pile. Chaque chemin de l'arbre est une issue : on additionne les probabilités des chemins favorables. Quelle est l'erreur de d'Alembert ?
2. Écrire en Python une fonction `frequence(n)` qui simule ~n~ parties de deux lancers et renvoie la fréquence des parties où pile sort au moins une fois. Peut-elle départager les deux réponses avec ~n=10~ ? Avec ~n=10000~ ? Est-ce une démonstration ?
3. Corriger ces deux raisonnements.
   a. « En deux lancers, le nombre de piles est ~0~, ~1~ ou ~2~. Chacune de ces valeurs a donc la probabilité $\dfrac{1}{3}$. »
   b. « On lance deux dés équilibrés. La somme va de ~2~ à ~12~ : il y a ~11~ valeurs. La probabilité d'obtenir ~7~ est donc $\dfrac{1}{11}$. »
4. On lance maintenant la pièce au plus trois fois, et on s'arrête dès que pile sort. Quelle probabilité d'obtenir pile le raisonnement de d'Alembert donnerait-il ? Quelle est la vraie probabilité ?
