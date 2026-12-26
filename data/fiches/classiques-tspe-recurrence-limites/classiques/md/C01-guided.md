Pour tout entier ~n>=1~, on note $P(n)$ la propriété : « dans tout groupe de ~n~ crayons, tous les crayons sont de la même couleur ». Voici une « démonstration » par récurrence.

- **Initialisation.** Dans un groupe d'un seul crayon, tous les crayons sont de la même couleur : $P(1)$ est vraie.
- **Hérédité.** Soit ~n>=1~ un entier tel que $P(n)$ est vraie. On prend ~n+1~ crayons, numérotés $c_1$, $c_2$, …, $c_{n+1}$. Sans le dernier, il reste ~n~ crayons : d'après $P(n)$, ils sont tous de la même couleur. Sans le premier, il reste aussi ~n~ crayons : ils sont tous de la même couleur. Donc les ~n+1~ crayons sont tous de la même couleur, et $P(n+1)$ est vraie.
- **Conclusion.** Pour tout entier ~n>=1~, $P(n)$ est vraie : tous les crayons du monde sont de la même couleur.

Le résultat est évidemment faux. On cherche où se cache l'erreur.

1. Les premiers rangs.
   a. L'initialisation est-elle correcte ?
   b. Montrer par un exemple que $P(2)$ est fausse.
2. De ~3~ à ~4~ crayons. On suppose un instant que $P(3)$ est vraie, et on prend quatre crayons $c_1$, $c_2$, $c_3$, $c_4$.
   a. Écrire les deux groupes de trois crayons utilisés dans la « démonstration ». Quels crayons ont-ils en commun ?
   b. À quoi servent ces crayons communs ? L'implication « si $P(3)$ est vraie, alors $P(4)$ est vraie » est-elle bien démontrée ?
3. Le cas général. On reprend les ~n+1~ crayons de la « démonstration ».
   a. Combien de crayons les deux groupes ont-ils en commun ?
   b. Pour quelles valeurs de ~n~ l'argument est-il correct ?
4. À quel endroit précis la « démonstration » est-elle fausse ? Pourquoi cette seule erreur suffit-elle à tout faire tomber ?
5. Une autre propriété. Pour tout entier naturel ~n~, on note $Q(n)$ la propriété : « ~2^n>=n^2~ ».
   a. Les propriétés $Q(0)$, $Q(1)$, $Q(2)$, $Q(3)$ et $Q(4)$ sont-elles vraies ?
   b. Montrer que, pour tout entier naturel ~n~, ~2n^2-(n+1)^2=(n-1)^2-2~. En déduire que, si ~n>=3~, alors ~2n^2>=(n+1)^2~.
   c. Soit ~n>=3~ un entier tel que $Q(n)$ est vraie. Démontrer que $Q(n+1)$ est vraie.
   d. À quel rang peut-on initialiser la récurrence ? Conclure, puis donner tous les entiers naturels ~n~ tels que ~2^n>=n^2~.
