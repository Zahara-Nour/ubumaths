L'idée : la surface double chaque jour. Donc la veille, elle était deux fois plus petite. Pour répondre, on remonte le temps.

1.
   a. À la fin du 30e jour, le lac est couvert. La veille, la surface était deux fois plus petite. **Le nénuphar couvre la moitié du lac à la fin du 29e jour.**
   b. Un jour plus tôt, c'est encore deux fois moins, et la moitié de la moitié est un quart. **Le nénuphar couvre le quart du lac à la fin du 28e jour.**
   c. L'autre nénuphar grandit chaque jour de la même surface. Au bout de la moitié du temps, il a fait la moitié du travail : **il couvre la moitié du lac le 15e jour**.

      **À la question a), on risque de répondre « le 15e jour ».** On imagine alors une croissance régulière, comme celle d'une suite arithmétique. Mais ici, la surface double chaque jour : la croissance est exponentielle.

2.
   a. Quand on recule d'un jour, la surface est divisée par ~2~ : on passe d'un terme au suivant en multipliant toujours par ~0.5~. **La suite ~v~ est géométrique, de raison ~0.5~.** Son premier terme est ~v(0)=1~. **Donc $v(k)=0.5^k$.**
   b. Le 25e jour est ~5~ jours avant le 30e :

      $$v(5)=0.5^5=\dfrac{1}{32}=0.03125$$

      **Le nénuphar couvre $\dfrac{1}{32}$ du lac, soit environ ~3.1~ %.**

   c. La suite ~v~ est décroissante, car ses termes sont strictement positifs et sa raison ~0.5~ est plus petite que ~1~. À la calculatrice, $v(6)\approx0.0156$ et $v(7)\approx0.0078$. Donc $v(6)>0.01$ et $v(7)<0.01$. **Le plus petit entier est ~k=7~.**

      Sept jours avant le 30e, c'est le 23e jour. **À la fin du 23e jour, le nénuphar couvre moins de ~1~ % du lac.** Personne ne s'inquiète, et pourtant il ne reste qu'une semaine !

      Voici la part du lac couverte à la fin de chaque jour, du 22e au 30e.

      ```courbe
      x: 21 ; 31
      y: 0 ; 110
      grille: 1 ; 10
      axes: x = jour ; y = part du lac (%)
      w(n) = 100*0.5^(30-n) pour n de 22 à 30   bleu
      taille: moyenne
      description: Neuf points non reliés, qui montent de plus en plus vite : (22 ; 0.39), (23 ; 0.78), (24 ; 1.56), (25 ; 3.13), (26 ; 6.25), (27 ; 12.5), (28 ; 25), (29 ; 50) et (30 ; 100).
      ```

      Presque tout se passe dans les derniers jours.

3.
   a. Avec deux nénuphars au départ, la surface est chaque jour deux fois plus grande que dans la devinette. C'est comme si l'on avait un jour d'avance. **Le lac est couvert à la fin du 29e jour.** On ne gagne qu'un seul jour !
   b. À la fin du 30e jour, le nénuphar couvre la moitié du grand lac. Il double encore une fois. **Le grand lac est couvert à la fin du 31e jour.**
   c. À la fin du 30e jour, le nénuphar couvre un millième du lac. Sa surface doit encore être multipliée par $1\,000$. On cherche donc une puissance de ~2~ :

      $$\begin{align*} 2^9 &= 512<1\,000 \\ 2^{10} &= 1\,024>1\,000 \end{align*}$$

      Neuf jours de plus ne suffisent pas, dix jours suffisent. **Le lac est couvert au cours du 40e jour.** Un lac $1\,000$ fois plus grand ne donne que ~10~ jours de plus.

4.
   a. À la fin du 28e jour, le nénuphar couvre le quart du lac. On en laisse le quart :

      $$\dfrac{1}{4}\times\dfrac{1}{4}=\dfrac{1}{16}$$

      Ensuite, la part couverte double chaque jour.

      | Jour | $28$ | $29$ | $30$ | $31$ | $32$ |
      | --- | --- | --- | --- | --- | --- |
      | Part du lac | $1/16$ | $1/8$ | $1/4$ | $1/2$ | $1$ |

      **Le lac est couvert à la fin du 32e jour. On n'a gagné que ~2~ jours.**

   b. Doubler, c'est multiplier par ~2~. Enlever ~40~ %, c'est garder ~60~ %, donc multiplier par ~0.6~. Or $2\times0.6=1.2$. **D'un soir à l'autre, la surface est multipliée par ~1.2~ : le nénuphar gagne encore ~20~ % par jour.** Il grandit moins vite, mais il finira par couvrir le lac.
   c. Enlever ~60~ %, c'est multiplier par ~0.4~. Or $2\times0.4=0.8$. **D'un soir à l'autre, la surface est multipliée par ~0.8~ : le nénuphar perd ~20~ % par jour.** Cette fois, il recule.

      Pour une surface stable, il faut enlever chaque soir ce qui a poussé dans la journée, c'est-à-dire la moitié : $2\times0.5=1$. **Il faut arracher ~50~ % de la surface chaque soir.**
