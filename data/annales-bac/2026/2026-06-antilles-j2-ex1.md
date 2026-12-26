*Les trois parties de cet exercice peuvent être traitées indépendamment.*

On s'intéresse à un réseau de communication constitué d'une chaine de relais (satellites, antennes, opérateurs…) pour transmettre des messages.

À chaque transmission entre deux relais successifs, des erreurs peuvent apparaitre dans le message. Une étude statistique a permis d'établir que pour chaque relai :

- si le message reçu est sans erreur, il a $94\,\%$ de chances d'être transmis sans erreur au relai suivant ;
- si le message reçu comporte des erreurs, il y a $35\,\%$ de chances que les erreurs soient corrigées et donc que le message soit transmis sans erreur au relai suivant.

On choisit au hasard un message envoyé au cours d'une journée.

Pour un évènement $E$ quelconque, on désigne par $\overline{E}$ son évènement contraire et par $P(E)$ sa probabilité.

**Partie A**

On considère les évènements suivants :

- $A_1$ : « le message reçu par le premier relai est sans erreur » ;
- $A_2$ : « le message reçu par le deuxième relai est sans erreur ».

On admet que $P(A_1)=0{,}96$.

1. Recopier et compléter l'arbre pondéré ci-dessous.

   ```probtree
   A_1:...
     A_2:...
     \overline{A_2}:...
   \overline{A_1}:...
     A_2:...
     \overline{A_2}:...
   ```
2. Montrer que $P(A_2)=0{,}9164$.
3. Calculer $P_{A_2}\left(\overline{A_1}\right)$. On arrondira le résultat à $10^{-4}$.

   Interpréter le résultat dans le contexte de l'exercice.

**Partie B**

Pour vérifier le bon fonctionnement d'un relai, des tests indépendants les uns des autres sont effectués. Un test est positif si la présence d'au moins une erreur est détectée.

On admet que la probabilité qu'un test soit positif est égale à $0{,}04$.

On choisit au hasard un échantillon de $50$ tests réalisés sur le relai. Le nombre de tests réalisés est suffisamment grand pour assimiler ce choix à un tirage avec remise.

1. On note $X$ la variable aléatoire qui à chaque échantillon de $50$ tests associe le nombre de tests positifs.

   Ainsi la variable aléatoire $X$ suit la loi binomiale de paramètres $n=50$ et $p=0{,}04$.

   1. Déterminer la probabilité que $4$ tests soient positifs dans cet échantillon. On arrondira le résultat à $10^{-2}$.
   2. Donner la probabilité qu'au moins un test soit positif dans cet échantillon. On arrondira le résultat à $10^{-2}$.
   3. Calculer l'espérance et la variance de la variable aléatoire $X$.
2. On étudie une chaine de transmission de l'information composée de $25$ relais.

   On considère la variable aléatoire $X_1$ qui à chaque échantillon de $50$ tests pratiqués sur le relai $1$ associe le nombre de tests positifs.

   On définit de la même manière les variables aléatoires $X_2$ pour le relai $2$, …, $X_{25}$ pour le relai $25$.

   On admet que ces $25$ variables aléatoires sont indépendantes entre elles et qu'elles admettent la même espérance égale à $2$ et la même variance égale à $1{,}92$.

   On note $M$ la variable aléatoire donnant la moyenne du nombre de tests positifs lors des contrôles effectués sur les $25$ relais.

   On a donc $M=\dfrac{X_1+X_2+\cdots+X_{25}}{25}$.

   1. Vérifier que $E(M)=2$ et montrer que $V(M)=0{,}0768$.
   2. À l'aide de l'inégalité de Bienaymé-Tchebychev, montrer que la probabilité que la moyenne des tests positifs soit strictement inférieure à $7$ est supérieure à $0{,}99$.

      *Indication : on pourra utiliser, sans justification, le fait que :*

      $$P(M<7)=P(-3<M<7).$$

**Partie C**

On désigne par $n$ un entier naturel non nul.

On s'intéresse à une chaine de transmission de l'information composée de $n$ relais.

On considère l'évènement $A_n$ : « le message reçu par le $n\text{-ième}$ relai est sans erreur ».

On note $p_n$ la probabilité que le message reçu au $n\text{-ième}$ relai soit sans erreur.

On a ainsi $p_n=P(A_n)$ et $p_1=0{,}96$.

On admet que pour tout entier naturel $n\geqslant1$,

$$p_{n+1}=0{,}59\,p_n+0{,}35.$$

1. Montrer par récurrence que pour tout entier naturel $n\geqslant1$, $p_{n+1}\leqslant p_n.$
2. Montrer que la suite $(p_n)$ est convergente.
3. Déterminer la valeur exacte de sa limite.
