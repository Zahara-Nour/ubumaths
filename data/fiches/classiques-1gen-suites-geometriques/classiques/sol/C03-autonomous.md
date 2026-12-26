L'idée : à chaque génération, le nombre d'ancêtres double. En remontant assez loin, on trouve plus d'ancêtres que d'habitants sur la Terre. C'est donc que la même personne est comptée plusieurs fois.

1. Chaque ancêtre a ~2~ parents : on passe d'un terme au suivant en multipliant toujours par ~2~. **La suite ~u~ est géométrique, de raison ~2~.** Son premier terme est ~u(1)=2~. Pour aller du rang ~1~ au rang ~n~, on multiplie ~n-1~ fois par ~2~ :

   $$\begin{align*} u(n) &= 2\times2^{n-1} \\ &= 2^n \end{align*}$$

   **Donc $u(n)=2^n$.**

2.
   a. $1\,000\div25=40$ : il y a ~40~ générations en $1\,000$ ans. À la calculatrice, $u(40)=2^{40}\approx1.1\times10^{12}$. **La formule donne plus de mille milliards d'ancêtres.** On compare avec ~300~ millions, c'est-à-dire $3\times10^8$ :

      $$\dfrac{1.1\times10^{12}}{3\times10^8}\approx3\,700$$

      **C'est plus de $3\,000$ fois la population de la Terre. C'est impossible !**

   b. La suite ~u~ est croissante, car ses termes sont strictement positifs et sa raison ~2~ est plus grande que ~1~. À la calculatrice, $u(28)=268\,435\,456$ et $u(29)=536\,870\,912$. Donc $u(28)<300\,000\,000$ et $u(29)>300\,000\,000$. **La première génération qui dépasse ~300~ millions est la génération ~29~.** Comme $29\times25=725$, **cela correspond à ~725~ ans avant nous**.

3.
   a. **On compte ~6~ arrière-grands-parents différents, au lieu de ~u(3)=8~.** L'arbre a bien ~8~ places. Mais les deux personnes en orange occupent chacune ~2~ places, une du côté de chaque parent.
   b. Chacune de ces ~6~ personnes a ~2~ parents, et $6\times2=12$. **À la génération ~4~, il y a ~12~ ancêtres différents, au lieu de ~u(4)=16~.**

4. **La formule compte les places dans l'arbre, et non les personnes.** Elle suppose que tous les ancêtres sont différents.

   Il y a mille ans, l'arbre a environ mille milliards de places, pour quelques centaines de millions d'habitants. Une même personne occupe donc un très grand nombre de places. Et si l'on prend deux personnes au hasard, elles ont des ancêtres communs : nous sommes tous un peu cousins.
