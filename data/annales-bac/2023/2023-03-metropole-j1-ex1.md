*Cet exercice est un questionnaire à choix multiple. Pour chaque question, une seule des quatre réponses proposées est exacte. Le candidat indiquera sur sa copie le numéro de la question et la réponse choisie. Aucune justification n'est demandée. Aucun point n'est enlevé en l'absence de réponse ou en cas de réponse inexacte. Les questions sont indépendantes.*

Un technicien contrôle les machines équipant une grande entreprise. Toutes ces machines sont identiques.

On sait que :

- $20\,\%$ des machines sont sous garantie ;
- $0{,}2\,\%$ des machines sont à la fois défectueuses et sous garantie ;
- $8{,}2\,\%$ des machines sont défectueuses.

Le technicien teste une machine au hasard.

On considère les évènements suivants :

- $G$ : « la machine est sous garantie » ;
- $D$ : « la machine est défectueuse » ;
- $\overline{G}$ et $\overline{D}$ désignent respectivement les évènements contraires de $G$ et $D$.

Pour répondre aux questions **1** à **3**, on pourra s'aider de l'arbre proposé ci-dessous.

```figure
fenetre: -0.3 ; 4.6 ; -0.3 ; 4.3
taille: petite
description: Arbre à compléter. De la racine partent deux branches ; seule l'extrémité de la première porte un nom, G. De chacune de ces deux extrémités partent deux branches, sans nom ni probabilité.
---
R = point(0, 2, etiquette="aucune")
G = point(2, 3.2, etiquette="haut")
N = point(2, 0.8, etiquette="aucune")
s1 = segment(R, G)
s2 = segment(R, N)
s3 = segment(G, point(4, 3.8, etiquette="aucune"))
s4 = segment(G, point(4, 2.6, etiquette="aucune"))
s5 = segment(N, point(4, 1.4, etiquette="aucune"))
s6 = segment(N, point(4, 0.2, etiquette="aucune"))
```

1. La probabilité $p_G(D)$ de l'évènement $D$ sachant que $G$ est réalisé est égale à :
   1. $0{,}002$
   2. $0{,}01$
   3. $0{,}024$
   4. $0{,}2$
2. La probabilité $p\left(\overline{G}\,\cap\,D\right)$ est égale à :
   1. $0{,}01$
   2. $0{,}08$
   3. $0{,}1$
   4. $0{,}21$
3. La machine est défectueuse. La probabilité qu'elle soit sous garantie est environ égale, à $10^{-3}$ près, à :
   1. $0{,}01$
   2. $0{,}024$
   3. $0{,}082$
   4. $0{,}1$

Pour les questions **4** et **5**, on choisit au hasard et de façon indépendante $n$ machines de l'entreprise, où $n$ désigne un entier naturel non nul. On assimile ce choix à un tirage avec remise, et on désigne par $X$ la variable aléatoire qui associe à chaque lot de $n$ machines le nombre de machines défectueuses dans ce lot.

On admet que $X$ suit la loi binomiale de paramètres $n$ et $p=0{,}082$.

4. Dans cette question, on prend $n=50$.

   La valeur de la probabilité $p(X>2)$, arrondie au millième, est de :
   1. $0{,}136$
   2. $0{,}789$
   3. $0{,}864$
   4. $0{,}924$
5. On considère un entier $n$ pour lequel la probabilité que toutes les machines d'un lot de taille $n$ fonctionnent correctement est supérieure à $0{,}4$.

   La plus grande valeur possible pour $n$ est égale à :
   1. $5$
   2. $6$
   3. $10$
   4. $11$
