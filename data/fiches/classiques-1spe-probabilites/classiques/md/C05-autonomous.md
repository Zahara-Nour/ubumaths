Une roulette a ~37~ cases équiprobables : ~18~ rouges, ~18~ noires et une verte. Quand on mise sur le rouge et que le rouge sort, on récupère sa mise et on reçoit autant ; sinon, on perd sa mise.

Un joueur pense avoir trouvé une méthode infaillible. Il mise ~10~ euros sur le rouge. Tant qu'il perd, il double sa mise et recommence. Dès que le rouge sort, il s'arrête. Les tours sont indépendants.

1. Montrer que, si le rouge finit par sortir, le joueur gagne toujours ~10~ euros en tout, quel que soit le nombre de tours joués.
2. Le joueur arrive avec ~1270~ euros. Combien de tours de suite peut-il perdre, au maximum ? Déterminer la loi de son gain net ~G~, en euros, puis calculer $E(G)$ à ~0.01~ près.
3. Le joueur peut maintenant perdre au plus ~n~ tours. Montrer que $E(G)=10\left(1-\left(\dfrac{38}{37}\right)^n\right)$. A-t-il intérêt à venir avec plus d'argent ? Que se passerait-il avec une pièce équilibrée à la place de la roulette ?
4. Écrire une fonction Python qui simule une soirée avec ~1270~ euros et renvoie le gain net. Le joueur passe ~100~ soirées de ce type, indépendantes. Calculer la probabilité qu'il ne perde jamais tout son argent, puis conclure sur sa méthode.
