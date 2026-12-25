Chaque choix se code par un mot formé d'étoiles et de barres. Compter ces mots revient à choisir la place des étoiles.

1. **L'erreur.** Le calcul de l'élève donne $\dfrac{125}{6}\approx20.83$, qui n'est pas un entier : c'est impossible. Diviser par $3!=6$ serait juste si chaque coupe provenait de ~6~ triplets. C'est vrai pour trois parfums différents. Mais une coupe avec deux boules d'un parfum et une d'un autre provient de ~3~ triplets seulement (on choisit la place de la boule isolée), et une coupe d'un seul parfum provient d'un seul triplet.

   **Les ~35~ coupes.** Une coupe est connue dès que l'on connaît le nombre de boules de chaque parfum. Elle donne donc un mot et un seul, avec ~3~ lettres E et ~4~ lettres B, car il faut ~4~ barres pour séparer ~5~ parfums. Réciproquement, dans un tel mot, les barres délimitent ~5~ zones, et le nombre de E de chaque zone donne la coupe. Il y a donc autant de coupes que de mots.

   Un mot de ~7~ lettres est déterminé par les places de ses ~3~ lettres E, c'est-à-dire par une combinaison de ~3~ places parmi ~7~ :

   $$\dbinom{7}{3}=\dfrac{7\times6\times5}{6}=35$$

   **Il y a ~35~ coupes.** Contrôle : $\dbinom{5}{3}=10$ coupes à trois parfums, $5\times4=20$ à deux parfums et ~5~ à un seul parfum, soit bien ~35~ au total.

   **Le cas général.** Pour choisir ~k~ objets parmi ~n~ sortes, on écrit une étoile par objet, donc ~k~ lettres E, et une barre entre deux sortes voisines, donc ~n-1~ lettres B. Pour la même raison, les choix correspondent exactement aux mots de ~n+k-1~ lettres qui contiennent ~k~ lettres E. On choisit les ~k~ places des E parmi les ~n+k-1~ places. **Il y a $\dbinom{n+k-1}{k}$ choix.**

2. Les bonbons sont identiques : une distribution est connue dès que l'on sait combien chaque enfant en reçoit. Chaque bonbon « choisit » un enfant, avec répétition et sans ordre : ~n=4~ et ~k=10~.

   $$\dbinom{13}{10}=\dbinom{13}{3}=\dfrac{13\times12\times11}{6}=286$$

   **Il y a ~286~ distributions.**

   Si chaque enfant doit recevoir au moins un bonbon, on en donne d'abord un à chacun, ce qui se fait d'une seule façon. Il reste ~6~ bonbons à distribuer librement : ~n=4~ et ~k=6~.

   $$\dbinom{9}{6}=\dbinom{9}{3}=\dfrac{9\times8\times7}{6}=84$$

   **Il y en a alors ~84~.**

3. Un résultat est un choix de ~k=3~ nombres parmi ~n=6~, avec répétition et sans ordre. Il y en a :

   $$\dbinom{8}{3}=\dfrac{8\times7\times6}{6}=56$$

   **Il y a ~56~ résultats possibles, mais ils ne sont pas équiprobables** : l'élève n'a donc pas le droit de diviser ~1~ par ~56~.

   Pour retrouver l'équiprobabilité, on imagine que les dés sont de trois couleurs différentes. L'univers est l'ensemble des $6^3=216$ triplets de nombres de ~1~ à ~6~, équiprobables, car les dés sont équilibrés et indépendants. Obtenir un ~1~, un ~2~ et un ~3~ correspond aux $3!=6$ permutations de ces trois nombres :

   $$\dfrac{6}{216}=\dfrac{1}{36}$$

   **La probabilité est $\dfrac{1}{36}$.** Obtenir trois ~1~ ne correspond qu'à un seul triplet, donc à la probabilité $\dfrac{1}{216}$ : **c'est six fois moins probable**.
