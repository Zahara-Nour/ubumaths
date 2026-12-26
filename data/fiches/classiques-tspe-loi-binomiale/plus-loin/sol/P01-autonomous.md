On trouve d'abord la limite pour ~0~ succès, grâce au logarithme. Ensuite, un quotient simple permet de passer de ~k~ à ~k+1~ succès.

1. **Cas ~k=0~.** N'avoir aucun succès, c'est avoir ~n~ échecs, donc $P(X_n=0)=\left(1-\dfrac{\lambda}{n}\right)^n$.

   On pose $h=-\dfrac{\lambda}{n}$. Comme $n>\lambda>0$, on a ~-1<h<0~, donc ~1+h>0~ et $h\neq0$. De plus, $n=-\dfrac{\lambda}{h}$. Donc :

   $$\begin{align*} \ln\left(P(X_n=0)\right) &= n\ln(1+h) \\ &= -\lambda\times\dfrac{\ln(1+h)}{h} \end{align*}$$

   Or $\ln(1)=0$, donc :

   $$\dfrac{\ln(1+h)}{h}=\dfrac{\ln(1+h)-\ln(1)}{h}$$

   C'est le taux de variation de $\ln$ entre ~1~ et ~1+h~. La fonction $\ln$ est dérivable en ~1~, de nombre dérivé $\dfrac{1}{1}=1$, donc ce taux tend vers ~1~ quand ~h~ tend vers ~0~.

   Quand ~n~ tend vers $+\infty$, ~h~ tend vers ~0~. Par composition, $\ln\left(P(X_n=0)\right)$ tend vers $-\lambda$. La fonction exponentielle est continue en $-\lambda$, donc **$P(X_n=0)$ tend vers $e^{-\lambda}$**.

   **De ~k~ à ~k+1~ succès.** Soit ~k~ un entier naturel fixé, ~n>k~ et $n>\lambda$. On note $q=1-\dfrac{\lambda}{n}$, qui n'est pas nul. Alors :

   $$\begin{align*} P(X_n=k+1) &= \binom{n}{k+1}\left(\dfrac{\lambda}{n}\right)^{k+1}q^{n-k-1} \\ P(X_n=k) &= \binom{n}{k}\left(\dfrac{\lambda}{n}\right)^{k}q^{n-k} \end{align*}$$

   On compare les coefficients. Comme $(k+1)!=(k+1)\times k!$ et $(n-k)!=(n-k)\times(n-k-1)!$ :

   $$\begin{align*} \binom{n}{k+1} &= \dfrac{n!}{(k+1)!(n-k-1)!} \\ &= \dfrac{n-k}{k+1}\times\dfrac{n!}{k!(n-k)!} \\ &= \dfrac{n-k}{k+1}\times\binom{n}{k} \end{align*}$$

   Le quotient des coefficients est donc $\dfrac{n-k}{k+1}$. Comme $q=\dfrac{n-\lambda}{n}$, le quotient des puissances est :

   $$\dfrac{\lambda}{n}\times\dfrac{n}{n-\lambda}=\dfrac{\lambda}{n-\lambda}$$

   On multiplie, puis on échange les dénominateurs :

   $$\dfrac{P(X_n=k+1)}{P(X_n=k)}=\dfrac{\lambda}{k+1}\times\dfrac{n-k}{n-\lambda}$$

   En divisant par ~n~ le numérateur et le dénominateur de la dernière fraction, on obtient :

   $$\dfrac{n-k}{n-\lambda}=\dfrac{1-\dfrac{k}{n}}{1-\dfrac{\lambda}{n}}$$

   Comme ~k~ et $\lambda$ sont fixés, $\dfrac{k}{n}$ et $\dfrac{\lambda}{n}$ tendent vers ~0~. Par quotient, cette fraction tend vers ~1~. Donc **$\dfrac{P(X_n=k+1)}{P(X_n=k)}$ tend vers $\dfrac{\lambda}{k+1}$**.

   **Récurrence.** Pour ~k=0~, la formule donne $e^{-\lambda}$, car $\lambda^0=1$ et $0!=1$ : elle est vraie. Supposons que $P(X_n=k)$ tend vers $e^{-\lambda}\times\dfrac{\lambda^k}{k!}$ pour un entier naturel ~k~. On écrit :

   $$P(X_n=k+1)=P(X_n=k)\times\dfrac{P(X_n=k+1)}{P(X_n=k)}$$

   Les deux facteurs ont une limite. Par produit, $P(X_n=k+1)$ tend vers :

   $$e^{-\lambda}\times\dfrac{\lambda^k}{k!}\times\dfrac{\lambda}{k+1}=e^{-\lambda}\times\dfrac{\lambda^{k+1}}{(k+1)!}$$

   C'est la formule au rang ~k+1~. **Elle est donc vraie pour tout entier naturel ~k~.**

2. **Le paramètre.** On divise le nombre total de morts par le nombre de relevés :

   $$\begin{align*} \lambda &= \dfrac{0\times109+1\times65+2\times22+3\times3+4\times1}{200} \\ &= \dfrac{122}{200}=0.61 \end{align*}$$

   **La comparaison.** On calcule $200\times e^{-0.61}\times\dfrac{0.61^k}{k!}$ :

   | Nombre de morts | $0$ | $1$ | $2$ | $3$ | $4$ |
   | --- | --- | --- | --- | --- | --- |
   | Relevés observés | $109$ | $65$ | $22$ | $3$ | $1$ |
   | Effectifs théoriques | $108.7$ | $66.3$ | $20.2$ | $4.1$ | $0.6$ |

   Le diagramme compare le relevé et la théorie, dont les effectifs sont arrondis à l'unité.

   ```barres
   titre: Morts par relevé : relevé et théorie
   axes: nombre de morts ; nombre de relevés
   données Relevé: 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0
   données Relevé: 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0
   données Relevé: 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0
   données Relevé: 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0
   données Relevé: 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0
   données Relevé: 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1
   données Relevé: 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1
   données Relevé: 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1
   données Relevé: 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2
   données Relevé: 3 ; 3 ; 3
   données Relevé: 4
   données Théorie: 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0
   données Théorie: 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0
   données Théorie: 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0
   données Théorie: 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0
   données Théorie: 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0
   données Théorie: 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1
   données Théorie: 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1
   données Théorie: 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1
   données Théorie: 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2
   données Théorie: 3 ; 3 ; 3 ; 3
   données Théorie: 4
   valeurs: oui
   ```

   **L'accord est remarquable** : l'écart ne dépasse jamais ~2~ relevés sur ~200~.

   **L'explication.** Un corps d'armée compte beaucoup de soldats, et chacun a une probabilité très faible d'être tué ainsi dans l'année. Si on suppose que ces accidents sont indépendants, le nombre de morts suit une loi binomiale avec beaucoup d'essais et un succès très rare. **D'après la question 1), une loi de Poisson peut la remplacer.** Le nombre moyen de morts suffit : on n'a besoin ni du nombre de soldats, ni du risque de chacun.

3. **La loi de ~T~.** Pour chaque coquille, l'épreuve a deux issues : elle est sur la page (succès), avec la probabilité $\dfrac{1}{300}$, ou elle n'y est pas. Les ~300~ coquilles sont placées de façon identique et indépendante, et ~T~ compte les succès. Donc **~T~ suit la loi $\mathcal{B}\left(300\,;\dfrac{1}{300}\right)$**. Comme $\dfrac{1}{300}$ est égal à $\dfrac{\lambda}{300}$ avec $\lambda=1$, on la remplace par la loi de Poisson de paramètre ~1~, que suit une variable aléatoire ~Y~.

   **Aucune coquille.**

   $$\begin{align*} P(T=0) &= \left(\dfrac{299}{300}\right)^{300}\approx0.3673 \\ P(Y=0) &= e^{-1}\approx0.3679 \end{align*}$$

   **Au moins ~3~ coquilles.** On passe par l'évènement contraire. Avec la loi exacte, la calculatrice donne :

   $$P(T\geqslant3)=1-P(T\leqslant2)\approx0.0800$$

   Avec la loi de Poisson :

   $$\begin{align*} P(Y\geqslant3) &= 1-e^{-1}\left(1+1+\dfrac{1}{2}\right) \\ &= 1-\dfrac{5}{2e}\approx0.0803 \end{align*}$$

   Les deux lois donnent presque les mêmes résultats.

   **Les pages sans coquille.** Chaque page a environ ~37~ % de chances de n'avoir aucune coquille, et $300\times0.367\approx110$. **On peut s'attendre à environ ~110~ pages sans coquille**, plus d'un tiers du livre, même s'il y a une coquille par page en moyenne.
