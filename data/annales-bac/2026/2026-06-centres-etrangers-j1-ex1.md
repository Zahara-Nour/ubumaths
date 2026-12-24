La fédération internationale d'escrime établit des normes de fabrication sur les lames des armes des tireurs afin de garantir au maximum leur sécurité.

Pour tester la conformité de l'acier employé, la lame est pliée puis redressée toutes les secondes jusqu'à la rupture. La lame est conforme si la rupture intervient après plus de cinq heures de test.

Un équipementier d'escrime se fournit auprès de trois fabricants de lames. Son stock est composé de $60\,\%$ de lames du fournisseur $A$, de $12\,\%$ de lames du fournisseur $B$, le reste venant du fournisseur $C$.

Une étude qualité a montré que :

- $90\,\%$ des lames du fournisseur $A$ étaient conformes ;
- $95\,\%$ des lames du fournisseur $B$ étaient conformes ;
- $85\,\%$ des lames du fournisseur $C$ étaient conformes.

**Partie A**

Un contrôle est déclenché sur une des lames vendues par l'équipementier.

On considère les évènements suivants :

- $A$ : « La lame testée provient du fournisseur $A$ » ;
- $B$ : « La lame testée provient du fournisseur $B$ » ;
- $C$ : « La lame testée provient du fournisseur $C$ » ;
- $T$ : « La lame testée est conforme ».

On note $\overline{T}$ l'évènement contraire de $T$.

1. Recopier et compléter l'arbre de probabilité ci-dessous représentant la situation.

   ```probtree
   A:...
     T:...
     \overline{T}:...
   B:...
     T:...
     \overline{T}:...
   C:...
     T:...
     \overline{T}:...
   ```
2. Déterminer $P\left(A\,\cap\,\overline{T}\right)$ et interpréter ce résultat dans le contexte de l'exercice.
3. Démontrer que la probabilité que la lame testée soit conforme est de $0{,}892$.
4. Sachant que la lame testée n'est pas conforme, déterminer la probabilité qu'elle provienne du fournisseur $B$. *On donnera la valeur arrondie au millième.*

**Partie B**

D'après la **partie A**, la probabilité qu'une lame de l'équipementier ne soit pas conforme est égale à $0{,}108$.

Lors d'une compétition d'escrime, l'équipementier apporte un échantillon de $75$ lames provenant de son stock. On considère qu'il les a choisies au hasard et de manière indépendante. De plus son stock de lames est suffisamment grand pour que ce choix puisse être assimilé à un tirage avec remise.

On désigne par $X$ la variable aléatoire égale au nombre de lames non conformes dans cet échantillon.

1. On admet que la variable aléatoire $X$ suit une loi binomiale. Préciser ses paramètres.
2. Calculer la probabilité que $6$ lames exactement soient non conformes dans cet échantillon. *On arrondira le résultat au millième.*
3. L'équipementier affirme que la probabilité qu'il y ait strictement plus de $8$ lames non conformes dans cet échantillon est inférieure à $50\,\%$. A-t-il raison ?

**Partie C**

Soit $n$ un entier strictement positif désignant le nombre de compétitions durant lesquelles l'équipementier est présent.

Il apporte à chaque fois un échantillon de $75$ lames. Les variables aléatoires $X_1,\ldots,X_n$, que l'on considère indépendantes, donnent pour chaque échantillon le nombre de lames non conformes.

On pose $M_n=\dfrac{X_1+X_2+\cdots+X_n}{n}$.

1. Déterminer l'espérance $E(M_n)$ et la variance $V(M_n)$ de la variable aléatoire $M_n.$
2. Justifier l'inégalité suivante, pour tout entier naturel $n$ non nul :

   $$P\left(\left|M_n-8{,}1\right|\geqslant2\right)\leqslant\dfrac{1{,}8063}{n}.$$
3. Déterminer une valeur de l'entier $n$ à partir de laquelle $P\left(\left|M_n-8{,}1\right|<2\right)\geqslant0{,}95$.

   Interpréter ce résultat dans le contexte de l'exercice.
