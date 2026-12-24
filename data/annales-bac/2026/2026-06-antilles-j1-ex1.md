**Partie A**

L'agence de sûreté nucléaire ASNR contrôle les installations des centrales nucléaires afin de garantir leur sécurité et leur conformité. La fréquence des contrôles dépend de l'état du réacteur.

On considère que dans le parc nucléaire français :

- 20 % des réacteurs sont en arrêt pour maintenance ;
- 5 % des réacteurs fonctionnent au ralenti ;
- le reste des réacteurs du parc nucléaire est en état de fonctionnement normal.

On considère également que parmi les réacteurs en arrêt, $85\,\%$ sont contrôlés et que parmi les réacteurs fonctionnant au ralenti, $60\,\%$ sont contrôlés.

On choisit au hasard un réacteur dans le parc nucléaire français, et on note :

- $A$ l'évènement « Le réacteur est en arrêt » ;
- $R$ l'évènement « Le réacteur fonctionne au ralenti » ;
- $N$ l'évènement « Le réacteur fonctionne normalement » ;
- $C$ l'évènement « Le réacteur subit un contrôle ».

Pour un évènement quelconque $E$, on désigne par $\overline{E}$ son évènement contraire et par $P(E)$ sa probabilité.

On note $x$ la probabilité que le réacteur subisse un contrôle sachant qu'il fonctionne normalement, c'est-à-dire $x=P_N(C)$.

1. Recopier l'arbre des probabilités ci-dessous en complétant les pointillés à l'aide des données de l'énoncé.

   ```probtree
   A:...
     C:...
     \overline{C}:...
   R:...
     C:...
     \overline{C}:...
   N:...
     C:x
     \overline{C}:...
   ```
2. Calculer la probabilité que le réacteur soit en arrêt et qu'il subisse un contrôle.

On sait de plus que la probabilité qu'un réacteur du parc nucléaire soit contrôlé est égale à $0{,}35$.

3. Montrer que la probabilité $x$ est égale à $0{,}2$.
4. Le réacteur choisi subit un contrôle. Déterminer la probabilité qu'il fonctionne normalement.

**Partie B**

Dans le Sud de la France, on compte $12$ réacteurs nucléaires qu'on numérote de $1$ à $12.$

On sait que lorsque le réacteur fonctionne normalement, sa production journalière est égale à $16~\text{GWh}$ (gigawattheure), lorsque le réacteur fonctionne au ralenti, sa production journalière est réduite à $10~\text{GWh}$ et enfin lorsque le réacteur est à l'arrêt, sa production journalière est nulle.

On rappelle que $P(N)=0{,}75$, $P(R)=0{,}05$ et $P(A)=0{,}20$.

1. On désigne par $X$ la variable aléatoire qui modélise la production journalière en GWh d'un réacteur.
   1. Recopier le tableau ci-dessous et compléter les pointillés donnant la loi de probabilité de la variable aléatoire $X$. On notera $k$ les valeurs prises par la variable aléatoire $X$ et $p_k$ les probabilités égales à $P(X=k)$.

      | $k$ | $0$ | … | … |
      | :---: | :---: | :---: | :---: |
      | $p_k$ | $0{,}20$ | … | … |

   2. Montrer que l'espérance $E(X)$ de la variable aléatoire $X$ est égale à $12{,}5$ et que sa variance $V(X)$ est égale à $40{,}75$.
2. Pour tout entier naturel $i$ compris entre $1$ et $12$, on note $X_i$ la variable aléatoire qui modélise la production journalière en GWh du $i\text{-ème}$ réacteur.

   Ainsi, par exemple, $X_2$ désigne la variable aléatoire qui modélise la production journalière en GWh du $2\text{-ième}$ réacteur.

   On suppose que les variables $X_1, X_2, \ldots, X_{12}$ suivent la même loi de probabilité que la variable aléatoire $X$, et qu'elles sont indépendantes.

   On considère la variable aléatoire $S$ qui donne la production totale journalière des $12$ réacteurs. On a ainsi $S=X_1+X_2+\cdots+X_{12}$.

   On note $E(S)$ l'espérance de la variable aléatoire $S$ et $V(S)$ sa variance.

   1. Montrer que $E(S)=150$ et $V(S)=489$.
   2. Afin d'éviter le risque de surcharge du réseau et de couvrir l'ensemble des besoins en électricité, la production totale journalière des $12$ réacteurs doit être comprise strictement entre $100~\text{GWh}$ et $200~\text{GWh}$.

      Peut-on affirmer que la probabilité d'éviter le risque de surcharge et de couvrir l'ensemble des besoins en électricité est supérieure à $0{,}80$ ? Justifier.
