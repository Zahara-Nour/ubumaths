Le comité de surveillance d'un centre hospitalier enquête sur les infections susceptibles d'être contractées par un patient au cours d'un séjour dans leur établissement. Le service dans lequel se trouve le patient a une influence sur le risque d'infection.

Il a obtenu les résultats suivants :

- $69\,\%$ des patients hospitalisés étaient dans le service de médecine et $6{,}8\,\%$ d'entre eux ont été atteints d'une infection.
- $26\,\%$ des patients hospitalisés étaient dans le service de chirurgie et $7{,}5\,\%$ d'entre eux ont été atteints d'une infection.
- Le reste des patients hospitalisés était dans le service de réanimation. Parmi eux, $24\,\%$ ont été atteints d'une infection.

**Partie A**

On choisit au hasard un patient de ce centre hospitalier.

On définit les évènements suivants :

- $M$ : « Le patient est hospitalisé dans le service de médecine » ;
- $C$ : « Le patient est hospitalisé dans le service de chirurgie » ;
- $R$ : « Le patient est hospitalisé dans le service de réanimation » ;
- $I$ : « Le patient est atteint par une infection ».

On note $\overline{S}$ l'évènement contraire de l'évènement $S$.

1. Recopier et compléter l'arbre pondéré ci-dessous modélisant la situation de l'énoncé.

   ```probtree
   M:...
     I:...
     \overline{I}:...
   C:...
     I:...
     \overline{I}:...
   R:...
     I:...
     \overline{I}:...
   ```
2. Montrer que la probabilité que le patient soit atteint d'une infection est égale à $0{,}078\,42$.
3. On interroge au hasard un patient de ce centre hospitalier parmi les personnes qui n'ont pas contracté une infection.

   Déterminer la probabilité qu'il soit hospitalisé dans le service de réanimation. En donner une valeur arrondie au millième.

**Partie B**

On suppose dans cette partie que la probabilité qu'un patient hospitalisé soit atteint par une infection est $p=0{,}078$.

Soit $n$ un entier naturel non nul. On appelle $X_n$ la variable aléatoire qui, à chaque échantillon de $n$ patients hospitalisés, donne le nombre d'entre eux atteints par une infection.

Le nombre de patients est suffisamment important pour assimiler le choix d'un échantillon de $n$ patients à un tirage avec remise.

1. Justifier que la variable aléatoire $X_n$ suit une loi binomiale dont on précisera les paramètres.
2. On note $p_n$ la probabilité que dans un échantillon de $n$ patients, il y ait au moins un patient atteint d'une infection.
   1. Donner l'expression en fonction de $n$ de la probabilité $p_n$.
   2. Déterminer, en justifiant, la plus petite valeur de l'entier naturel $n$ telle que la probabilité $p_n$ est supérieure ou égale à $0{,}99$.
3. On s'intéresse à la variable aléatoire $R_n$ égale à la proportion de patients atteints par une infection dans un échantillon de $n$ personnes, où $n$ désigne un entier naturel strictement positif.

   On a donc $R_n=\dfrac{X_n}{n}$.

   On note $E(R_n)$ l'espérance et $V(R_n)$ la variance de la variable aléatoire $R_n$.

   1. Justifier que $E(R_n)=0{,}078$.
   2. Énoncer l'inégalité de Bienaymé-Tchebychev.
   3. On admet que $V(R_n)=\dfrac{0{,}071\,916}{n}$.

      Montrer que : $P\left(\left|R_n-0{,}078\right|\geqslant0{,}1\right)\leqslant\dfrac{7{,}2}{n}.$
   4. Un laboratoire effectue des prélèvements sur un échantillon de $500$ patients hospitalisés dans ce centre. $20\,\%$ de ces prélèvements indiquent la présence d'une infection.

      En exploitant l'inégalité précédente, justifier que cette situation peut être considérée comme exceptionnelle.
