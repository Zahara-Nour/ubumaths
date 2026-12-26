Dans le magasin d'Hugo, les clients peuvent louer deux types de vélos : vélos de route ou bien vélos tout terrain. Chaque type de vélo peut être loué dans sa version électrique ou non.

On choisit un client du magasin au hasard, et on admet que :

- Si le client loue un vélo de route, la probabilité que ce soit un vélo électrique est de $0{,}4$ ;
- Si le client loue un vélo tout terrain, la probabilité que ce soit un vélo électrique est de $0{,}7$ ;
- La probabilité que le client loue un vélo électrique est de $0{,}58.$

On appelle $\alpha$ la probabilité que le client loue un vélo de route, avec $0\leqslant\alpha\leqslant1.$

On considère les évènements suivants :

- $R$ : « le client loue un vélo de route » ;
- $E$ : « le client loue un vélo électrique » ;
- $\overline{R}$ et $\overline{E},$ évènements contraires de $R$ et $E.$

On modélise cette situation aléatoire à l'aide de l'arbre reproduit ci-dessous :

```probtree
R:\alpha
  E:...
  \overline{E}:...
\overline{R}:1-\alpha
  E:...
  \overline{E}:...
```

Si $F$ désigne un évènement quelconque, on notera $p(F)$ la probabilité de $F.$

1. Recopier cet arbre sur la copie et le compléter.
2.
   1. Montrer que $p(E)=0{,}7-0{,}3\,\alpha.$
   2. En déduire que : $\alpha=0{,}4.$
3. On sait que le client a loué un vélo électrique. Déterminer la probabilité qu'il ait loué un vélo tout terrain. On donnera le résultat arrondi au centième.
4. Quelle est la probabilité que le client loue un vélo tout terrain électrique ?
5. Le prix de la location à la journée d'un vélo de route non électrique est de 25 euros, celui d'un vélo tout terrain non électrique de 35 euros. Pour chaque type de vélo, le choix de la version électrique augmente le prix de location à la journée de 15 euros.

   On appelle $X$ la variable aléatoire modélisant le prix de location d'un vélo à la journée.
   1. Donner la loi de probabilité de $X.$ On présentera les résultats sous forme d'un tableau.
   2. Calculer l'espérance mathématique de $X$ et interpréter ce résultat.
6. Lorsqu'on choisit 30 clients d'Hugo au hasard, on assimile ce choix à un tirage avec remise. On note $Y$ la variable aléatoire associant à un échantillon de 30 clients choisis au hasard le nombre de clients qui louent un vélo électrique.

   On rappelle que la probabilité de l'évènement $E$ est : $p(E)=0{,}58.$
   1. Justifier que $Y$ suit une loi binomiale dont on précisera les paramètres.
   2. Déterminer la probabilité qu'un échantillon contienne exactement 20 clients qui louent un vélo électrique. On donnera le résultat arrondi au millième.
   3. Déterminer la probabilité qu'un échantillon contienne au moins 15 clients qui louent un vélo électrique. On donnera le résultat arrondi au millième.
