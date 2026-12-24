**Partie A**

1. On répète trois fois, de façon indépendante, la même épreuve de Bernoulli : lancer la pièce, le succès étant d'obtenir « Face ». La pièce est équilibrée, donc la probabilité d'un succès est $\dfrac{1}{2}$.

   La variable aléatoire $X$ compte les succès : elle suit la loi binomiale de paramètres $n=3$ et $p=\dfrac{1}{2}$.
2. Pour tout entier $k$ compris entre $0$ et $3$ :

   $$P(X=k)=\dbinom{3}{k}\left(\dfrac{1}{2}\right)^k\left(\dfrac{1}{2}\right)^{3-k}$$

   Le produit des deux puissances vaut $\left(\dfrac{1}{2}\right)^3=\dfrac{1}{8}$, donc $P(X=k)=\dbinom{3}{k}\times\dfrac{1}{8}$. Les coefficients binomiaux sont $1$, $3$, $3$ et $1$.

   | $k$ | $0$ | $1$ | $2$ | $3$ |
   | :---: | :---: | :---: | :---: | :---: |
   | $P(X=k)$ | $\dfrac{1}{8}$ | $\dfrac{3}{8}$ | $\dfrac{3}{8}$ | $\dfrac{1}{8}$ |

**Partie B**

1. Si $A_1$ est réalisé, une pièce est tombée du côté « Face » : on la conserve et on relance les deux autres. La partie est gagnée lorsque ces deux pièces tombent du côté « Face ». Les lancers sont indépendants, donc :

   $$P_{A_1}(G)=\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{1}{4}.$$
2. On raisonne de la même façon pour les autres évènements.

   Si $A_0$ est réalisé, on relance les trois pièces : $P_{A_0}(G)=\left(\dfrac{1}{2}\right)^3=\dfrac{1}{8}$.

   Si $A_2$ est réalisé, on relance une seule pièce : $P_{A_2}(G)=\dfrac{1}{2}$.

   Si $A_3$ est réalisé, la partie est déjà gagnée : $P_{A_3}(G)=1$.

   ```probtree
   A_0:1/8
     G:1/8
     \overline{G}:7/8
   A_1:3/8
     G:1/4
     \overline{G}:3/4
   A_2:3/8
     G:1/2
     \overline{G}:1/2
   A_3:1/8
     G:1
   ```
3. Les évènements $A_0$, $A_1$, $A_2$ et $A_3$ forment une partition de l'univers. On calcule la probabilité de chaque chemin qui mène à $G$ :

   - $P(A_0\cap G)=\dfrac{1}{8}\times\dfrac{1}{8}=\dfrac{1}{64}$ ;
   - $P(A_1\cap G)=\dfrac{3}{8}\times\dfrac{1}{4}=\dfrac{3}{32}$ ;
   - $P(A_2\cap G)=\dfrac{3}{8}\times\dfrac{1}{2}=\dfrac{3}{16}$ ;
   - $P(A_3\cap G)=\dfrac{1}{8}\times1=\dfrac{1}{8}$.

   D'après la formule des probabilités totales, $p$ est la somme de ces quatre probabilités. On réduit au même dénominateur $64$ :

   $$p=\dfrac{1+6+12+8}{64}=\dfrac{27}{64}.$$
4. On cherche la probabilité de $A_1$ sachant $G$ :

   $$P_G(A_1)=\dfrac{P(A_1\cap G)}{P(G)}=\dfrac{3}{32}\times\dfrac{64}{27}$$

   En simplifiant, on obtient $P_G(A_1)=\dfrac{6}{27}=\dfrac{2}{9}$.
5. On joue $n$ parties, avec $n\geqslant1$. Ces parties sont indépendantes et chacune est perdue avec la probabilité $1-\dfrac{27}{64}=\dfrac{37}{64}$.

   L'évènement contraire de « gagner au moins une partie » est « perdre les $n$ parties », de probabilité $\left(\dfrac{37}{64}\right)^n$. On cherche donc les entiers $n$ tels que :

   $$1-\left(\dfrac{37}{64}\right)^n>0{,}95$$

   Cette inéquation équivaut à $\left(\dfrac{37}{64}\right)^n<0{,}05$. La fonction $\ln$ est strictement croissante, donc elle équivaut aussi à :

   $$n\ln\left(\dfrac{37}{64}\right)<\ln(0{,}05)$$

   On divise par $\ln\left(\dfrac{37}{64}\right)$, qui est négatif car $\dfrac{37}{64}<1$. Le sens change :

   $$n>\dfrac{\ln(0{,}05)}{\ln\left(\frac{37}{64}\right)}$$

   À la calculatrice, ce quotient vaut environ $5{,}47$. Il faut donc jouer **au moins 6 fois**.
