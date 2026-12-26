Pour tout entier ~n>=1~, on note $P(n)$ la propriété : « dans tout groupe de ~n~ crayons, tous les crayons sont de la même couleur ». Voici une « démonstration » par récurrence.

- **Initialisation.** Dans un groupe d'un seul crayon, tous les crayons sont de la même couleur : $P(1)$ est vraie.
- **Hérédité.** Soit ~n>=1~ un entier tel que $P(n)$ est vraie. On prend ~n+1~ crayons, numérotés $c_1$, $c_2$, …, $c_{n+1}$. Sans le dernier, il reste ~n~ crayons : d'après $P(n)$, ils sont tous de la même couleur. Sans le premier, il reste aussi ~n~ crayons : ils sont tous de la même couleur. Donc les ~n+1~ crayons sont tous de la même couleur, et $P(n+1)$ est vraie.
- **Conclusion.** Pour tout entier ~n>=1~, $P(n)$ est vraie : tous les crayons du monde sont de la même couleur.

1. Trouver l'erreur : dire quelle phrase est fausse, et pour quelles valeurs de ~n~ elle l'est.
2. L'argument donné pour l'hérédité permet-il de passer de ~3~ à ~4~ crayons ? Expliquer pourquoi la « démonstration » s'écroule quand même.
3. Déterminer tous les entiers naturels ~n~ tels que ~2^n>=n^2~. Justifier par une récurrence, en choisissant soigneusement le rang de l'initialisation.
