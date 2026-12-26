L'idée : la surface double chaque jour. Donc la veille, elle était deux fois plus petite. Pour répondre, on remonte le temps.

1. À la fin du 30e jour, le lac est couvert. La veille, la surface était deux fois plus petite. **Le nénuphar couvre la moitié du lac à la fin du 29e jour.** On répond souvent « le 15e jour », car on imagine que la surface augmente chaque jour de la même quantité. Ce n'est pas le cas ici : elle double.

2.
   a. Quand on recule d'un jour, la surface est divisée par ~2~ : on passe d'un terme au suivant en multipliant toujours par ~0.5~. **La suite ~v~ est géométrique, de raison ~0.5~.** Son premier terme est ~v(0)=1~. **Donc $v(k)=0.5^k$.**
   b. La suite ~v~ est décroissante, car ses termes sont strictement positifs et sa raison ~0.5~ est plus petite que ~1~. À la calculatrice, $v(6)\approx0.0156$ et $v(7)\approx0.0078$. Donc $v(6)>0.01$ et $v(7)<0.01$.

      Sept jours avant le 30e, c'est le 23e jour : le nénuphar couvre environ ~0.8~ % du lac. Le lendemain, il en couvre environ ~1.6~ %. **Il dépasse ~1~ % du lac pour la première fois à la fin du 24e jour.**

      Pendant ~23~ jours, le nénuphar passe presque inaperçu. Une semaine plus tard, il couvre tout le lac !

      ```courbe
      x: 21 ; 31
      y: 0 ; 110
      grille: 1 ; 10
      axes: x = jour ; y = part du lac (%)
      w(n) = 100*0.5^(30-n) pour n de 22 à 30   bleu
      taille: moyenne
      description: Neuf points non reliés, qui montent de plus en plus vite : (22 ; 0.39), (23 ; 0.78), (24 ; 1.56), (25 ; 3.13), (26 ; 6.25), (27 ; 12.5), (28 ; 25), (29 ; 50) et (30 ; 100).
      ```

3.
   a. Avec deux nénuphars au départ, la surface est chaque jour deux fois plus grande que dans la devinette. C'est comme si l'on avait un jour d'avance. **Le lac est couvert à la fin du 29e jour.**
   b. À la fin du 30e jour, le nénuphar couvre un millième du lac. Sa surface doit encore être multipliée par $1\,000$. On cherche donc une puissance de ~2~ :

      $$\begin{align*} 2^9 &= 512<1\,000 \\ 2^{10} &= 1\,024>1\,000 \end{align*}$$

      Neuf jours de plus ne suffisent pas, dix jours suffisent. **Le lac est couvert au cours du 40e jour.** Un lac $1\,000$ fois plus grand ne donne que ~10~ jours de plus.

4.
   a. Doubler, c'est multiplier par ~2~. Enlever ~40~ %, c'est garder ~60~ %, donc multiplier par ~0.6~. Or $2\times0.6=1.2$. **D'un soir à l'autre, la surface est multipliée par ~1.2~ : le nénuphar gagne encore ~20~ % par jour.** Il finira par couvrir le lac.
   b. Enlever ~60~ %, c'est multiplier par ~0.4~. Or $2\times0.4=0.8$. **D'un soir à l'autre, la surface est multipliée par ~0.8~ : le nénuphar perd ~20~ % par jour.** Cette fois, il recule.
   c. Il faut enlever chaque soir ce qui a poussé dans la journée, c'est-à-dire la moitié : $2\times0.5=1$. **Il faut arracher ~50~ % de la surface chaque soir.**
