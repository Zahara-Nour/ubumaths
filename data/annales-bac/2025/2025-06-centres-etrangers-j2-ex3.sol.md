**Partie A**

1. Une séquence est un $4$-uplet d'éléments d'un ensemble à $64$ éléments. D'après le principe multiplicatif, il y a $64$ choix pour chacun des quatre caractères :

   $$64^4=16\,777\,216\text{ séquences.}$$
2. Les caractères sont maintenant tous différents. Il y a $64$ choix pour le premier, $63$ pour le deuxième, $62$ pour le troisième et $61$ pour le quatrième :

   $$64\times63\times62\times61=15\,249\,024\text{ séquences.}$$
3.
   1. Sans la lettre A, il reste $63$ choix pour chacun des quatre caractères :

      $$63^4=15\,752\,961\text{ séquences.}$$
   2. L'ensemble des séquences avec au moins une lettre A est le complémentaire de l'ensemble précédent :

      $$64^4-63^4=1\,024\,255\text{ séquences.}$$
   3. On choisit d'abord la place de la lettre A : il y a $4$ possibilités. On choisit ensuite les trois autres caractères, différents de A : il y a $63^3$ possibilités. Au total :

      $$4\times63^3=1\,000\,188\text{ séquences.}$$
   4. On choisit d'abord les deux places de la lettre A parmi les quatre : il y a $\dbinom{4}{2}=6$ possibilités. On choisit ensuite les deux autres caractères, différents de A : il y a $63^2$ possibilités. Au total :

      $$6\times63^2=23\,814\text{ séquences.}$$

**Partie B**

1. On répète $250$ transmissions indépendantes, et chaque caractère est mal transmis avec la probabilité $0{,}01$. $X$ suit donc la loi binomiale de paramètres $n=250$ et $p=0{,}01$.
2. « Tous les caractères sont bien transmis » se traduit par $X=0$. Chaque caractère est bien transmis avec la probabilité $1-0{,}01=0{,}99$, donc :

   $$P(X=0)=0{,}99^{250}\approx0{,}081.$$
3. « Plus de 16 caractères sont mal transmis » se traduit par $X>16$. On passe à l'évènement contraire :

   $$P(X>16)=1-P(X\leqslant16)$$

   À la calculatrice, $P(X>16)\approx10^{-9}$, soit environ une chance sur un milliard. **L'affirmation est exacte :** cette probabilité est négligeable.

**Partie C**

Chaque variable $X_i$ suit la loi binomiale de paramètres $n=250$ et $p=0{,}01$. Donc, pour $i$ allant de $1$ à $4$ :

$$E(X_i)=np=250\times0{,}01=2{,}5$$

$$V(X_i)=np(1-p)=2{,}5\times0{,}99=2{,}475$$

**Espérance de $S$.** Par linéarité de l'espérance, $E(S)$ est la somme des quatre espérances :

$$E(S)=4\times2{,}5=10.$$

**Variance de $S$.** Les variables $X_1$, $X_2$, $X_3$ et $X_4$ sont indépendantes, donc $V(S)$ est la somme des quatre variances :

$$V(S)=4\times2{,}475=9{,}9.$$
