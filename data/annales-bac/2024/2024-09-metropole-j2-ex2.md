La **partie C** est indépendante des parties **A** et **B**.

Un robot est positionné sur un axe horizontal et se déplace plusieurs fois d'un mètre sur cet axe, aléatoirement vers la droite ou vers la gauche.

Lors du premier déplacement, la probabilité que le robot se déplace à droite est égale à $\dfrac{1}{3}$.

S'il se déplace à droite, la probabilité que le robot se déplace de nouveau à droite lors du déplacement suivant est égale à $\dfrac{3}{4}$.

S'il se déplace à gauche, la probabilité que le robot se déplace de nouveau à gauche lors du déplacement suivant est égale à $\dfrac{1}{2}$.

Pour tout entier naturel $n\geqslant1$, on note :

- $D_n$ l'évènement : « le robot se déplace à droite lors du $n$-ième déplacement » ;
- $\overline{D_n}$ l'évènement contraire de $D_n$ ;
- $p_n$ la probabilité de l'évènement $D_n$.

On a donc $p_1=\dfrac{1}{3}$.

**Partie A : étude du cas particulier où** $n=2$

Dans cette partie, le robot réalise deux déplacements successifs.

1. Reproduire et compléter l'arbre pondéré suivant :

   ```probtree
   D_1:...
     D_2:...
     \overline{D_2}:...
   \overline{D_1}:...
     D_2:...
     \overline{D_2}:...
   ```
2. Déterminer la probabilité que le robot se déplace deux fois à droite.
3. Montrer que $p_2=\dfrac{7}{12}$.
4. Le robot s'est déplacé à gauche lors du deuxième déplacement. Quelle est la probabilité qu'il se soit déplacé à droite lors du premier déplacement ?

**Partie B : étude de la suite** $(p_n)$

On souhaite estimer le déplacement du robot au bout d'un nombre important d'étapes.

1. Démontrer que pour tout entier naturel $n\geqslant1$, on a :

   $$p_{n+1}=\dfrac{1}{4}p_n+\dfrac{1}{2}.$$

   On pourra s'aider d'un arbre.
2.
   1. Montrer par récurrence que pour tout entier naturel $n\geqslant1$, on a : $p_n\leqslant p_{n+1}<\dfrac{2}{3}$.
   2. La suite $(p_n)$ est-elle convergente ? Justifier.
3. On considère la suite $(u_n)$ définie pour tout entier naturel $n\geqslant1$, par $u_n=p_n-\dfrac{2}{3}$.
   1. Montrer que la suite $(u_n)$ est géométrique et préciser son premier terme et sa raison.
   2. Déterminer la limite de la suite $(p_n)$ et interpréter le résultat dans le contexte de l'exercice.

**Partie C**

Dans cette partie, on considère un autre robot qui réalise dix déplacements d'un mètre indépendants les uns des autres, chaque déplacement vers la droite ayant une probabilité fixe égale à $\dfrac{3}{4}$.

Quelle est la probabilité qu'il revienne à son point de départ au bout des dix déplacements ? On arrondira le résultat à $10^{-3}$ près.
