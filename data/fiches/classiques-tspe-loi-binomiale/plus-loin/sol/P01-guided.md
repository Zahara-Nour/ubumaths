Quand le nombre d'essais grandit et que le succès devient rare dans la même proportion, les probabilités binomiales se stabilisent. On trouve d'abord la limite pour ~0~ succès, puis on passe de ~k~ à ~k+1~ succès.

1.
   a. L'épreuve a deux issues, le succès, de probabilité $\dfrac{2}{n}$, et l'échec. On la répète ~n~ fois, de façon identique et indépendante, et $X_n$ compte les succès. Donc **$X_n$ suit la loi $\mathcal{B}\left(n\,;\dfrac{2}{n}\right)$**.

   b. La calculatrice donne ces valeurs de $P(X_n=k)$ :

      | $k$ | $n=10$ | $n=100$ | $n=1000$ |
      | --- | --- | --- | --- |
      | $0$ | $0.1074$ | $0.1326$ | $0.1351$ |
      | $1$ | $0.2684$ | $0.2707$ | $0.2707$ |
      | $2$ | $0.3020$ | $0.2734$ | $0.2709$ |
      | $3$ | $0.2013$ | $0.1823$ | $0.1806$ |
      | $4$ | $0.0881$ | $0.0902$ | $0.0902$ |

   c. Les deux dernières colonnes sont presque les mêmes, alors que ~n~ a été multiplié par ~10~. **Chaque probabilité semble se rapprocher d'une limite.**

2.
   a. On a $\lambda>0$ et $n>\lambda$. En divisant par ~n~, qui est positif, on obtient $0<\dfrac{\lambda}{n}<1$ : c'est bien une probabilité. N'avoir aucun succès, c'est avoir ~n~ échecs, donc :

      $$P(X_n=0)=\left(1-\dfrac{\lambda}{n}\right)^n$$

   b. Comme $\ln(1)=0$ :

      $$\dfrac{\ln(1+h)}{h}=\dfrac{\ln(1+h)-\ln(1)}{h}$$

      C'est le taux de variation de $\ln$ entre ~1~ et ~1+h~. La fonction $\ln$ est dérivable en ~1~, donc ce taux tend vers son nombre dérivé en ~1~, qui est $\dfrac{1}{1}=1$. **La limite est ~1~.**

   c. D'après la question 2) a), le nombre $h=-\dfrac{\lambda}{n}$ vérifie ~-1<h<0~. Donc ~1+h>0~ et $h\neq0$. De plus, $n=-\dfrac{\lambda}{h}$. Avec $\ln(a^n)=n\ln(a)$ :

      $$\begin{align*} \ln\left(P(X_n=0)\right) &= n\ln(1+h) \\ &= -\dfrac{\lambda}{h}\times\ln(1+h) \\ &= -\lambda\times\dfrac{\ln(1+h)}{h} \end{align*}$$

   d. Quand ~n~ tend vers $+\infty$, $h=-\dfrac{\lambda}{n}$ tend vers ~0~, car $\lambda$ est fixé. D'après la question 2) b) et par composition, $\dfrac{\ln(1+h)}{h}$ tend vers ~1~. Donc $\ln\left(P(X_n=0)\right)$ tend vers $-\lambda$.

      Or $P(X_n=0)$ est l'exponentielle de son logarithme, et la fonction exponentielle est continue en $-\lambda$. Donc :

      $$\lim\limits_{n \to +\infty} P(X_n=0)=e^{-\lambda}$$

3.
   a. On note $q=1-\dfrac{\lambda}{n}$ la probabilité de l'échec. Alors :

      $$\begin{align*} P(X_n=k+1) &= \binom{n}{k+1}\left(\dfrac{\lambda}{n}\right)^{k+1}q^{n-k-1} \\ P(X_n=k) &= \binom{n}{k}\left(\dfrac{\lambda}{n}\right)^{k}q^{n-k} \end{align*}$$

      Le second nombre n'est pas nul, car $\dfrac{\lambda}{n}\neq0$ et $q\neq0$. On compare d'abord les coefficients. Comme $(k+1)!=(k+1)\times k!$ et $(n-k)!=(n-k)\times(n-k-1)!$ :

      $$\begin{align*} \binom{n}{k+1} &= \dfrac{n!}{(k+1)!(n-k-1)!} \\ &= \dfrac{n-k}{k+1}\times\dfrac{n!}{k!(n-k)!} \\ &= \dfrac{n-k}{k+1}\times\binom{n}{k} \end{align*}$$

      Le quotient des coefficients est donc $\dfrac{n-k}{k+1}$. Dans le quotient des puissances, il reste un facteur $\dfrac{\lambda}{n}$ au numérateur et un facteur ~q~ au dénominateur. Comme $q=\dfrac{n-\lambda}{n}$, il vaut :

      $$\dfrac{\lambda}{n}\times\dfrac{n}{n-\lambda}=\dfrac{\lambda}{n-\lambda}$$

      En multipliant ces deux résultats, on obtient **la formule demandée**.

   b. On divise le numérateur et le dénominateur par ~n~ :

      $$\dfrac{n-k}{n-\lambda}=\dfrac{1-\dfrac{k}{n}}{1-\dfrac{\lambda}{n}}$$

      Les nombres ~k~ et $\lambda$ sont fixés, donc $\dfrac{k}{n}$ et $\dfrac{\lambda}{n}$ tendent vers ~0~. Par quotient, **cette fraction tend vers ~1~**. Or le quotient de la question 3) a) s'écrit aussi :

      $$\dfrac{\lambda}{k+1}\times\dfrac{n-k}{n-\lambda}$$

      Le premier facteur ne dépend pas de ~n~. Donc **ce quotient tend vers $\dfrac{\lambda}{k+1}$**.

   c. *Initialisation.* Pour ~k=0~, on a $\lambda^0=1$ et $0!=1$ : la formule donne $e^{-\lambda}$. C'est la limite trouvée à la question 2) d).

      *Hérédité.* Soit ~k~ un entier naturel pour lequel $P(X_n=k)$ tend vers $e^{-\lambda}\times\dfrac{\lambda^k}{k!}$. Pour ~n>k~ et $n>\lambda$ :

      $$P(X_n=k+1)=P(X_n=k)\times\dfrac{P(X_n=k+1)}{P(X_n=k)}$$

      Le premier facteur a une limite par hypothèse de récurrence, le second d'après la question 3) b). Par produit, $P(X_n=k+1)$ tend vers :

      $$e^{-\lambda}\times\dfrac{\lambda^k}{k!}\times\dfrac{\lambda}{k+1}=e^{-\lambda}\times\dfrac{\lambda^{k+1}}{(k+1)!}$$

      C'est la formule au rang ~k+1~.

      *Conclusion.* **La formule est vraie pour tout entier naturel ~k~.**

4.
   a. Pour $\lambda=2$, on calcule $e^{-2}\times\dfrac{2^k}{k!}$ :

      | $k$ | $P(Y=k)$ |
      | --- | --- |
      | $0$ | $0.1353$ |
      | $1$ | $0.2707$ |
      | $2$ | $0.2707$ |
      | $3$ | $0.1804$ |
      | $4$ | $0.0902$ |

      Ces valeurs sont très proches de la colonne ~n=1000~ du tableau : l'écart ne dépasse pas ~0.0003~. **Les colonnes se stabilisent bien vers la loi de Poisson.**

   b. Quand ~n~ est grand, $P(X_n=k)$ est proche de sa limite, qui est $P(Y=k)$. **On peut remplacer la loi $\mathcal{B}\left(n\,;\dfrac{\lambda}{n}\right)$ par la loi de Poisson de paramètre $\lambda$** : c'est le nombre d'essais multiplié par la probabilité du succès.

5.
   a. On compte les morts, puis on divise par le nombre de relevés :

      $$\begin{align*} \lambda &= \dfrac{0\times109+1\times65+2\times22+3\times3+4\times1}{200} \\ &= \dfrac{122}{200}=0.61 \end{align*}$$

      **Il y a en moyenne ~0.61~ mort par relevé.**

   b. On calcule $200\times e^{-0.61}\times\dfrac{0.61^k}{k!}$ :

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

      **L'accord est remarquable** : l'écart ne dépasse jamais ~2~ relevés sur ~200~, alors que l'on n'a choisi qu'un seul nombre, $\lambda=0.61$.

   c. Un corps d'armée compte beaucoup de soldats, et chacun a une probabilité très faible d'être tué ainsi dans l'année. Si on suppose que ces accidents sont indépendants, le nombre de morts suit une loi binomiale avec beaucoup d'essais et un succès très rare. **D'après la question 4) b), une loi de Poisson peut la remplacer.** On n'a **pas eu besoin du nombre de soldats**, ni du risque de chacun : le nombre moyen de morts suffit.

6.
   a. Pour chaque coquille, l'épreuve a deux issues : elle est sur la page (succès), avec la probabilité $\dfrac{1}{300}$, ou elle n'y est pas. Il y a ~300~ coquilles, placées de façon identique et indépendante, et ~T~ compte les succès. Donc **~T~ suit la loi $\mathcal{B}\left(300\,;\dfrac{1}{300}\right)$**. Comme $\dfrac{1}{300}$ est égal à $\dfrac{\lambda}{300}$ avec $\lambda=1$, **le paramètre est $\lambda=1$**.

   b. Avec la loi exacte, puis avec la loi de Poisson :

      $$\begin{align*} P(T=0) &= \left(\dfrac{299}{300}\right)^{300}\approx0.3673 \\ P(Y=0) &= e^{-1}\approx0.3679 \end{align*}$$

   c. L'évènement contraire de « au moins ~3~ coquilles » est « ~0~, ~1~ ou ~2~ coquilles ». Avec la loi exacte, la calculatrice donne :

      $$P(T\geqslant3)=1-P(T\leqslant2)\approx0.0800$$

      Avec la loi de Poisson de paramètre ~1~, on a $P(Y=0)=e^{-1}$, $P(Y=1)=e^{-1}$ et $P(Y=2)=\dfrac{e^{-1}}{2}$. Donc :

      $$\begin{align*} P(Y\geqslant3) &= 1-e^{-1}\left(1+1+\dfrac{1}{2}\right) \\ &= 1-\dfrac{5}{2e}\approx0.0803 \end{align*}$$

      **Les deux lois donnent presque le même résultat** : l'écart est inférieur à ~0.001~ dans les deux cas.

   d. Chaque page a environ ~37~ % de chances de n'avoir aucune coquille, et $300\times0.367\approx110$. **On peut s'attendre à environ ~110~ pages sans coquille**, plus d'un tiers du livre, même s'il y a une coquille par page en moyenne : le hasard ne répartit pas les coquilles régulièrement.
