Dans un souci de préservation de l'environnement, Monsieur Durand décide de se rendre chaque matin au travail en utilisant son vélo ou les transports en commun.

S'il choisit de prendre les transports en commun un matin, il reprend les transports en commun le lendemain avec une probabilité égale à $0{,}8$.

S'il utilise son vélo un matin, il reprend son vélo le lendemain avec une probabilité égale à $0{,}4$.

Pour tout entier naturel $n$ non nul, on note :

- $T_n$ l'évènement « Monsieur Durand utilise les transports en commun le $n\text{-ième}$ jour » ;
- $V_n$ l'évènement « Monsieur Durand utilise son vélo le $n\text{-ième}$ jour » ;
- $p_n$ la probabilité de l'évènement $T_n$.

Le premier matin, il décide d'utiliser les transports en commun. Ainsi, la probabilité de l'évènement $T_1$ est $p_1=1$.

1. Recopier et compléter l'arbre pondéré ci-dessous représentant la situation pour les 2e et 3e jours.

   ```probtree
   root: T_1

   T_2:...
     T_3:...
     V_3:...
   V_2:...
     T_3:...
     V_3:...
   ```
2. Calculer $p_3$.
3. Le 3e jour, M. Durand utilise son vélo.

   Calculer la probabilité qu'il ait pris les transports en commun la veille.
4. Recopier et compléter l'arbre pondéré ci-dessous représentant la situation pour les $n\text{-ième}$ et $(n+1)\text{-ième}$ jours.

   ```probtree
   T_n:p_n
     T_{n+1}:...
     V_{n+1}:...
   V_n:...
     T_{n+1}:...
     V_{n+1}:...
   ```
5. Montrer que, pour tout entier naturel $n$ non nul, $p_{n+1}=0{,}2p_n+0{,}6$.
6. Montrer par récurrence que, pour tout entier naturel $n$ non nul, on a

   $$p_n=0{,}75+0{,}25\times0{,}2^{n-1}.$$
7. Déterminer la limite de la suite $(p_n)$ et interpréter le résultat dans le contexte de l'exercice.
