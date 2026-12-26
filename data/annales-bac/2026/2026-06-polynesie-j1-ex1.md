Une école de surf travaille avec des planches en mousse pour les cours débutants, et d'autres en résine pour les cours de perfectionnement. Les planches en mousse représentent $80\,\%$ du stock de l'école.

La gérante observe qu'après chaque saison,

- $75\,\%$ des planches en mousse sont en bon état et réutilisables la saison suivante. Les autres sont recyclées (et donc non réutilisables) ;
- $60\,\%$ des planches en résine sont en bon état, les autres sont soit consolidées, soit recyclées.

Après une saison, on choisit une planche au hasard et on s'intéresse aux évènements suivants :

- $M$ : « La planche est en mousse » ;
- $B$ : « La planche est en bon état » ;
- $R$ : « La planche sera recyclée » ;
- $C$ : « La planche sera consolidée ».

**Partie A**

1. Recopier et compléter sur la copie l'arbre pondéré ci-dessous avec les données de l'énoncé.

   Il sera complété au fur et à mesure de l'exercice.

   ```probtree
   M:...
     B:...
     R:...
   \overline{M}:...
     B:...
     R:...
     C:...
   ```
2. On sait que $P\left(\overline{M}\,\cap\,R\right)=0{,}05$.
   1. Interpréter cette égalité dans le contexte de l'exercice.
   2. On a choisi une planche en résine. Démontrer que la probabilité que cette planche soit consolidée pour la saison suivante est $0{,}15$.
3. La gérante affirme qu'après une saison, au moins $\dfrac{3}{4}$ des planches sont en bon état. A-t-elle raison ?

**Partie B**

La gérante du club de surf envisage de proposer à certains clients une remise pour la saison suivante.

Pour cela, elle imagine le jeu suivant qui sera proposé à chaque client :

- Une urne contient 5 boules noires et un nombre $n$ de boules rouges.
- Les boules sont indiscernables au toucher.
- Le client tire simultanément deux boules dans l'urne.
- Si les deux boules sont de même couleur, le client gagne une remise, sinon, il perd le jeu et n'obtient pas de remise.

1. Justifier que la probabilité $p$ de gagner une remise est :

   $$\dfrac{\dbinom{5}{2}+\dbinom{n}{2}}{\dbinom{n+5}{2}}.$$
2. En déduire que la probabilité $p$ peut s'écrire :

   $$\dfrac{20+n(n-1)}{(n+5)(n+4)}.$$
3. La gérante souhaite s'assurer que la probabilité de gagner est inférieure à $\dfrac{1}{2}$.

   Déterminer pour cela l'ensemble des valeurs possibles du nombre $n$ de boules rouges qu'elle peut mettre dans l'urne.
