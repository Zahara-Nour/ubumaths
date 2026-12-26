L'idée : pour rendre petite la somme des distances, seul l'ordre des maisons compte, et la médiane l'emporte. Avec d'autres critères, le meilleur endroit change.

1. La somme des abscisses est ~1+2+4+9+14=30~, donc la moyenne est ~30/5=6~. La médiane est la troisième valeur, ~4~.

   $$\begin{align*} f(6) &= 5+4+2+3+8 = 22 \\ f(4) &= 3+2+0+5+10 = 20 \end{align*}$$

   **La médiane donne la plus petite somme** : $2\,000$ m, au lieu de $2\,200$ m pour la moyenne.

2. Voici deux méthodes. Une seule suffit.

   **Avec des paires.** L'arrêt est toujours entre les maisons A et E. La somme de ses distances à A et à E est donc la distance entre A et E, ~14-1=13~. La somme de ses distances à B et à D est ~9-2=7~ si l'arrêt est entre B et D, et elle est plus grande sinon. La distance à C est positive ou nulle.

   $$f(x)\geqslant13+7+0=20$$

   Pour avoir l'égalité, il faut que la distance à C soit nulle, donc ~x=4~. L'arrêt est alors bien entre B et D, et ~f(4)=20~. **La somme ~f(x)~ est minimale pour ~x=4~, et seulement pour cette valeur.**

   **Avec une fonction.** Sur chaque intervalle entre deux maisons voisines, on additionne les cinq distances. Par exemple, sur $[2\,;4]$, la somme des distances à A et à B est ~(x-1)+(x-2)=2x-3~. Celle des distances à C, D et E est ~(4-x)+(9-x)+(14-x)=27-3x~.

   $$f(x)=2x-3+27-3x=24-x$$

   De la même façon, ~f(x)=28-3x~ sur $[1\,;2]$, ~f(x)=16+x~ sur $[4\,;9]$ et ~f(x)=3x-2~ sur $[9\,;14]$. La fonction ~f~ est décroissante sur $[1\,;4]$, puis croissante sur $[4\,;14]$. Son minimum est donc ~f(4)=20~.

   Le point le plus bas de la courbe est $M(4\,;20)$.

   ```courbe
   x: 0 ; 15
   y: 0 ; 42
   grille: 1 ; 5
   axes: x = x ; y = f(x)
   f(x) = 28-3*x sur [1 ; 2]   bleu
   g(x) = 24-x sur [2 ; 4]   bleu
   h(x) = 16+x sur [4 ; 9]   bleu
   k(x) = 3*x-2 sur [9 ; 14]   bleu
   points: M(4 ; 20)
   taille: moyenne
   description: Ligne brisée de quatre segments. Elle descend du point (1 ; 25) au point (2 ; 22), puis au point M(4 ; 20), le plus bas. Elle monte ensuite jusqu'au point (9 ; 25), puis jusqu'au point (14 ; 40).
   ```

3.
   a. On regroupe toujours les maisons par paires : A et la nouvelle maison, puis B et D. La maison C reste au milieu. La somme des distances vaut au moins ~139+7+0=146~, avec égalité seulement pour ~x=4~. **Le meilleur arrêt est toujours à l'abscisse ~4~.**

      La médiane des abscisses est toujours ~4~. La moyenne passe de ~6~ à ~156/5=31.2~. **Une seule maison très lointaine change beaucoup la moyenne, mais pas la médiane.**

   b. On associe une personne de l'immeuble à chacune des personnes des maisons A, B, C et D. Il reste une personne dans l'immeuble. Les sommes des distances de chaque paire valent au moins :

      $$13+12+10+5=40$$

      Pour ~x=14~, la somme est égale à ~40~. Pour ~x<14~, la distance de la dernière personne n'est pas nulle : la somme est plus grande. **Il faut construire l'arrêt devant l'immeuble, à l'abscisse ~14~.** C'est la médiane des neuf abscisses ~1~ ; ~2~ ; ~4~ ; ~9~ ; ~14~ ; ~14~ ; ~14~ ; ~14~ ; ~14~.

4.
   a. On développe les cinq carrés :

      $$\begin{align*} (x-1)^2 &= x^2-2x+1 \\ (x-2)^2 &= x^2-4x+4 \\ (x-4)^2 &= x^2-8x+16 \\ (x-9)^2 &= x^2-18x+81 \\ (x-14)^2 &= x^2-28x+196 \end{align*}$$

      En additionnant, on obtient ~S(x)=5x^2-60x+298~. On développe maintenant l'expression donnée :

      $$\begin{align*} 5(x-6)^2+118 &= 5(x^2-12x+36)+118 \\ &= 5x^2-60x+180+118 \\ &= 5x^2-60x+298 \end{align*}$$

      **On a donc bien ~S(x)=5(x-6)^2+118~.** Un carré est positif ou nul, donc $S(x)\geqslant118$, avec égalité si ~x-6=0~. **La somme des carrés est minimale pour ~x=6~ : c'est la moyenne des abscisses.**

   b. L'arrêt est entre A et E, qui sont les deux maisons les plus éloignées. La plus grande distance est donc celle de A ou celle de E. La somme de ces deux distances est ~13~ : l'une des deux vaut au moins ~13/2=6.5~. Elles sont toutes les deux égales à ~6.5~ au milieu, à l'abscisse ~(1+14)/2=7.5~. **Il faut construire l'arrêt à l'abscisse ~7.5~.** Personne n'habite alors à plus de ~650~ m.

      Le meilleur endroit dépend donc du critère : la médiane ~4~, la moyenne ~6~ ou le milieu ~7.5~.
