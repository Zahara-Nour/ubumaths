Ce jeu doit son nom à la ville où le mathématicien Daniel Bernoulli en publia l'étude. On lance une pièce équilibrée jusqu'au premier pile, mais ~n~ fois au plus. Les lancers sont indépendants. Si le premier pile sort au lancer ~k~, on reçoit ~2^k~ euros. Si aucun pile ne sort en ~n~ lancers, on ne reçoit rien. On note ~X~ la somme reçue, en euros. Le **prix équitable** du jeu est $E(X)$ : à ce prix, le gain net est nul en moyenne.

Source : D. Bernoulli, « Specimen theoriae novae de mensura sortis », Commentarii de l'Académie de Saint-Pétersbourg, 1738.

1. Pour ~n=3~, représenter le jeu par un arbre pondéré et calculer le prix équitable. Montrer ensuite que, pour tout entier ~n>=1~, le prix équitable est de ~n~ euros.
2. On joue avec ~n=20~, au prix équitable. Calculer la probabilité de recevoir plus que ce que l'on a payé. Pourquoi ce résultat est-il surprenant ?
3. Montrer que $V(X)=2^{n+1}-2-n^2$. Calculer l'écart type pour ~n=20~ et commenter.
4. Que devient le prix équitable quand ~n~ augmente ? Pour expliquer ce paradoxe, Gabriel Cramer propose de mesurer la satisfaction que donne une somme ~x~ par $\sqrt{x}$. Une somme sûre ~c~ donne donc la même satisfaction que le jeu si $\sqrt{c}=E(\sqrt{X})$. Écrire $E(\sqrt{X})$ comme une somme de termes d'une suite géométrique de raison $\dfrac{1}{\sqrt{2}}$, puis montrer que ~c~ ne dépasse jamais ~6~ euros, quel que soit ~n~.

   Source : lettre de Gabriel Cramer à Nicolas Bernoulli, 1728, citée par Daniel Bernoulli.
