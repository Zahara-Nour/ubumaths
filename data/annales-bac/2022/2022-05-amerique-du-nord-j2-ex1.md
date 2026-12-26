Dans une région touristique, une société propose un service de location de vélos pour la journée.

La société dispose de deux points de location distincts, le point A et le point B. Les vélos peuvent être empruntés et restitués indifféremment dans l'un ou l'autre des deux points de location.

On admettra que le nombre total de vélos est constant et que tous les matins, à l'ouverture du service, chaque vélo se trouve au point A ou au point B.

D'après une étude statistique :

- si un vélo se trouve au point A un matin, la probabilité qu'il se trouve au point A le matin suivant est égale à $0{,}84$ ;
- si un vélo se trouve au point B un matin, la probabilité qu'il se trouve au point B le matin suivant est égale à $0{,}76$.

À l'ouverture du service le premier matin, la société a disposé la moitié de ses vélos au point A, l'autre moitié au point B.

On considère un vélo de la société pris au hasard.

Pour tout entier naturel non nul $n$, on définit les évènements suivants :

- $A_n$ : « le vélo se trouve au point A le $n\text{-ième}$ matin » ;
- $B_n$ : « le vélo se trouve au point B le $n\text{-ième}$ matin ».

Pour tout entier naturel non nul $n$, on note $a_n$ la probabilité de l'évènement $A_n$ et $b_n$ la probabilité de l'évènement $B_n$. Ainsi $a_1=0{,}5$ et $b_1=0{,}5$.

1. Recopier et compléter l'arbre pondéré ci-dessous qui modélise la situation pour les deux premiers matins.

   ```probtree
   A_1:...
     A_2:...
     B_2:...
   B_1:...
     A_2:...
     B_2:...
   ```
2.
   1. Calculer $a_2$.
   2. Le vélo se trouve au point A le deuxième matin. Calculer la probabilité qu'il se soit trouvé au point B le premier matin. La probabilité sera arrondie au millième.
3. Soit $n$ un entier naturel non nul.

   ```probtree
   A_n:a_n
     A_{n+1}:...
     B_{n+1}:...
   B_n:...
     A_{n+1}:...
     B_{n+1}:...
   ```

   1. Recopier et compléter l'arbre pondéré ci-dessus qui modélise la situation pour les $n\text{-ième}$ et $(n+1)\text{-ième}$ matins.
   2. Justifier que pour tout entier naturel non nul $n$, $a_{n+1}=0{,}6\,a_n+0{,}24$.
4. Montrer par récurrence que, pour tout entier naturel non nul $n$, $a_n=0{,}6-0{,}1\times0{,}6^{n-1}$.
5. Déterminer la limite de la suite $(a_n)$ et interpréter cette limite dans le contexte de l'exercice.
6. Déterminer le plus petit entier naturel $n$ tel que $a_n\geqslant0{,}599$ et interpréter le résultat obtenu dans le contexte de l'exercice.
