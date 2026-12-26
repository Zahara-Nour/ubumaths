L'idée : avec des intérêts composés, on multiplie chaque année par le même nombre. Sur quatre siècles, l'effet est gigantesque.

1.
   a. On remplace ~x~ par ~1~, puis par ~10~ :

      $$\begin{align*} f(1) &= 24\times1.06=25.44 \\ f(10) &= 24\times1.06^{10}\approx42.98 \end{align*}$$

      **Le capital est de ~25.44~ dollars au bout d'un an, et d'environ ~42.98~ dollars au bout de dix ans.** Rien de spectaculaire pour l'instant.

   b. $f(100)=24\times1.06^{100}\approx8\,143$. **Au bout d'un siècle, le capital est d'environ $8\,143$ dollars.**
   c. Chaque année, on ajoute $0.06\times24=1.44$ dollar. En ~400~ ans :

      $$24+400\times1.44=600$$

      **Avec des intérêts simples, le capital serait de ~600~ dollars seulement en 2026.**

2.
   a. On utilise la propriété $a^{x+y}=a^x\times a^y$ :

      $$\begin{align*} f(x+100) &= 24\times1.06^{x+100} \\ &= 24\times1.06^x\times1.06^{100} \\ &= 1.06^{100}\times f(x) \end{align*}$$

      Or $1.06^{100}\approx339.3$. **Chaque siècle, le capital est multiplié par ~339~ environ.** C'est vrai pour n'importe quel siècle : le coefficient multiplicateur est le même sur des durées égales, car l'évolution est exponentielle.

   b. La calculatrice donne :

      $$f(400)=24\times1.06^{400}\approx3.18\times10^{11}$$

      Un milliard est $10^9$. **En 2026, le capital serait d'environ ~318~ milliards de dollars.**

   c. Comme ~1.06>1~, la fonction ~f~ est croissante. On cherche deux entiers qui se suivent et qui encadrent le passage :

      $$\begin{align*} f(182) &\approx 968\,007 \\ f(183) &\approx 1\,026\,088 \end{align*}$$

      **Le capital dépasse un million de dollars au bout de ~183~ ans.** Or $1626+183=1809$. **C'est en 1809.**

3.
   a. $1.06^{12}\approx2.01$. **Tous les ~12~ ans, le capital double à peu près.** On le voit sur la courbe : à chaque pas de ~12~ ans, la hauteur est à peu près deux fois plus grande.

      ```courbe
      x: 0 ; 65
      y: 0 ; 850
      grille: 12 ; 100
      axes: x = durée (années) ; y = capital (dollars)
      f(x) = 24*1.06^x sur [0 ; 60]   bleu
      points: A(12 ; f(12)), B(24 ; f(24)), C(36 ; f(36)), D(48 ; f(48))
      taille: moyenne
      description: La courbe de f sur 60 ans, qui monte de plus en plus vite. Les points A, B, C et D, d'abscisses 12, 24, 36 et 48, ont pour hauteurs environ 48, 97, 196 et 393. Chaque hauteur est à peu près le double de la précédente.
      ```

   b. On divise : $400\div12\approx33.3$. **Le capital double environ ~33~ fois en ~400~ ans.**
   c. On décompose $2^{33}$ :

      $$\begin{align*} 2^{33} &= 2^{30}\times2^3 \\ &= \left(2^{10}\right)^3\times8 \end{align*}$$

      Or $2^{10}\approx1\,000$ et $1\,000^3=10^9$. **Donc $2^{33}$ vaut environ $8\times10^9$, soit ~8~ milliards.**

      On part de ~24~ dollars, et ~24*8=192~. **Le capital en 2026 est d'environ ~200~ milliards de dollars.** La valeur calculée était ~318~ milliards. Les deux nombres se comptent en centaines de milliards : **l'ordre de grandeur est le bon**. L'estimation est trop basse, car on a arrondi vers le bas plusieurs fois.

4.
   a. On change seulement le coefficient multiplicateur :

      $$\begin{align*} 24\times1.05^{400} &\approx 7.18\times10^9 \\ 24\times1.07^{400} &\approx 1.36\times10^{13} \end{align*}$$

      **À ~5~ %, le capital est d'environ ~7~ milliards de dollars. À ~7~ %, il est d'environ $13\,600$ milliards.**

   b. Les ~24~ dollars de départ sont les mêmes. On divise donc les coefficients multiplicateurs :

      $$\dfrac{1.07^{400}}{1.05^{400}}\approx1\,896$$

      **Le capital est multiplié par $1\,900$ environ.** Une petite différence de taux devient énorme sur une très longue durée.

5.
   a. On note ~a~ le coefficient multiplicateur annuel cherché, avec ~a>0~. On sait que $1\,700$ milliards est $1.7\times10^{12}$ :

      $$\begin{align*} 24\times a^{400} &= 1.7\times10^{12} \\ a^{400} &= \dfrac{1.7\times10^{12}}{24} \\ a &= \left(\dfrac{1.7\times10^{12}}{24}\right)^{1/400} \end{align*}$$

      La calculatrice donne $a\approx1.06445$. **Il faudrait un taux d'environ ~6.4~ % par an.**

   b. À ~6~ %, le placement donne ~318~ milliards de dollars, moins que $1\,700$ milliards. **C'est le terrain qui vaut le plus.** À ~7~ %, le placement donne $13\,600$ milliards. **C'est alors le placement qui vaut le plus.** Le résultat change autour de ~6.4~ %.
   c. Voici des raisons possibles (deux suffisent) :

      - aucun placement n'a rapporté un taux fixe pendant ~400~ ans : il y a eu des guerres, des faillites et des crises ;
      - les prix ont beaucoup augmenté, et il aurait fallu payer des impôts ;
      - le terrain a aussi rapporté des loyers, que le calcul oublie.

      **Le calcul montre surtout la puissance des intérêts composés. Il ne dit pas vraiment qui a fait la bonne affaire.**
