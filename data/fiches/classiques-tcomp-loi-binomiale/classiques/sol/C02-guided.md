On fait comme si les personnes avaient été tirées au sort, et on regarde si la valeur observée fait partie des résultats habituels d'un tel tirage.

1.
   a. On répète ~870~ fois la même épreuve, « choisir une personne au hasard ». Elle a deux issues : la personne est d'origine mexicaine (succès, de probabilité ~0.791~) ou non. Les habitants sont si nombreux que retirer quelques personnes ne change presque pas les proportions. On fait donc comme si les tirages étaient identiques et indépendants (tirage avec remise). ~X~ compte les succès : **~X~ suit la loi $\mathcal{B}(870\,;0.791)$**.
   b. On calcule :

      $$E(X)=870\times0.791=688.17$$

      $$\sigma(X)=\sqrt{870\times0.791\times0.209}\approx11.99$$

      **Si l'on tirait au sort de nombreux groupes de ~870~ personnes, on y compterait en moyenne environ ~688~ personnes d'origine mexicaine.**
   c. La fréquence observée est $\dfrac{339}{870}\approx0.390$, soit environ ~39~ %, au lieu de ~79.1~ %. L'écart à l'espérance est ~688.17-339=349.17~, et :

      $$\dfrac{349.17}{\sigma(X)}\approx29.1$$

      **La valeur ~339~ est à environ ~29.1~ écarts types au-dessous de l'espérance.** C'est un écart énorme.

2.
   a. La calculatrice donne :

      | $k$ | $P(X\leqslant k)$ |
      | --- | --- |
      | $663$ | $0.0210$ |
      | $664$ | $0.0255$ |
      | $710$ | $0.9702$ |
      | $711$ | $0.9756$ |

      Donc ~a=664~ et ~b=711~ : un tirage au sort donne entre ~664~ et ~711~ personnes d'origine mexicaine avec une probabilité d'environ ~0.955~. Or ~339~ est hors de cet intervalle. **On rejette le modèle du tirage au sort.**
   b. Avec les nouvelles valeurs, on lit :

      | $k$ | $P(X\leqslant k)$ |
      | --- | --- |
      | $647$ | $0.00046$ |
      | $648$ | $0.00061$ |
      | $726$ | $0.99948$ |
      | $727$ | $0.99962$ |

      L'intervalle est $[648\,;727]$. Il est un peu plus large, mais ~339~ reste très loin. **La décision est la même**, avec un risque d'erreur bien plus petit.

3.
   a. **Non.** L'évènement $\{X=0\}$ est contenu dans $\{X\leqslant339\}$, et sa probabilité n'est pas nulle :

      $$P(X=0)=0.209^{870}>0$$

      Donc $P(X\leqslant339)>0$. La calculatrice affiche ~0~ parce que ce nombre est trop petit pour elle.
   b. On a $0.791=\dfrac{791}{1000}$ et $0.209=\dfrac{209}{1000}$. La formule de la loi binomiale donne, pour tout ~k~ de ~0~ à ~870~ :

      $$P(X=k)=\binom{870}{k}\dfrac{791^k\times209^{870-k}}{1000^{870}}$$

      En effet, les deux puissances de ~1000~ ont pour exposants ~k~ et ~870-k~, de somme ~870~. La boucle ajoute les numérateurs pour ~k~ allant de ~0~ à ~339~. **On obtient donc $P(X\leqslant339)=\dfrac{N}{1000^{870}}$.**
   c. La boucle `while` augmente ~m~ tant que $N\times10^{m+1}\leqslant1000^{870}$. **Le programme affiche donc le plus grand entier ~m~ tel que $N\times10^m\leqslant1000^{870}$.** On divise cette inégalité par $1000^{870}\times10^m$ :

      $$\dfrac{N}{1000^{870}}\leqslant\dfrac{1}{10^m}$$

      Pour ~m=144~, on obtient **$P(X\leqslant339)\leqslant10^{-144}$**. Or $10^{-144}<10^{-140}$ : **ce que la Cour a écrit est exact**. L'évènement n'est pas impossible, mais on ne s'attend pas à l'observer un jour.

4.
   a. On a $E(Y)=12\times0.791=9.492$ : un jury tiré au sort compte en moyenne environ ~9.5~ personnes d'origine mexicaine. La calculatrice donne :

      | $k$ | $P(Y\leqslant k)$ |
      | --- | --- |
      | $6$ | $0.0239$ |
      | $7$ | $0.0851$ |
      | $11$ | $0.940$ |
      | $12$ | $1$ |

      **L'intervalle est $[7\,;12]$.**

      ```barres
      titre: Loi de Y pour un jury de 12 personnes
      axes: personnes d'origine mexicaine ; probabilité (en %)
      4 = 0.1 %
      5 = 0.4 %
      6 = 1.9 %
      7 = 6.1 %
      8 = 14.5 %
      9 = 24.3 %
      10 = 27.6 %
      11 = 19.0 %
      12 = 6.0 %
      valeurs: oui
      description: La plus haute barre est celle de 10, avec 27.6 %. Les barres baissent vite vers la gauche, et la somme des probabilités jusqu'à 6 est d'environ 2.4 %. Les valeurs de 0 à 3, de probabilité presque nulle, ne sont pas dessinées.
      ```

   b. Le nombre ~7~ est dans l'intervalle : **avec ~7~ personnes sur ~12~, on ne rejette pas le modèle**. Pourtant, ~7~ sur ~12~ ne fait qu'environ ~58~ %, loin de ~79.1~ %. Le nombre ~5~ est hors de l'intervalle : **avec ~5~ personnes sur ~12~, on rejette le modèle**. En effet, $P(Y\leqslant5)\approx0.0051$ : cela arrive environ une fois sur ~200~.
   c. Les personnes sont choisies au hasard, donc on utilise les lois $\mathcal{B}(5\,;0.791)$, $\mathcal{B}(10\,;0.791)$ et $\mathcal{B}(20\,;0.791)$. La calculatrice donne :

      | Au plus | Probabilité |
      | --- | --- |
      | $2$ sur $5$ | $0.065$ |
      | $4$ sur $10$ | $0.0080$ |
      | $8$ sur $20$ | $0.00016$ |

      **Un même pourcentage est de plus en plus surprenant quand le nombre de personnes augmente.** Avec ~870~ personnes, une proportion de ~39~ % ne peut plus s'expliquer par le hasard du tirage.

5.
   a. Pour ~p=0.65~ :

      $$E(X)=870\times0.65=565.5$$

      $$\sigma(X)=\sqrt{870\times0.65\times0.35}\approx14.07$$

      L'écart est ~565.5-339=226.5~, soit environ ~16.1~ écarts types : **la valeur ~339~ reste très loin de ce que donne le hasard**.

      Pour ~p=0.5~, on a $E(X)=435$ et $\sigma(X)\approx14.75$. Le logiciel donne :

      | $k$ | $P(X\leqslant k)$ |
      | --- | --- |
      | $405$ | $0.0227$ |
      | $406$ | $0.0266$ |
      | $463$ | $0.9734$ |
      | $464$ | $0.9773$ |

      L'intervalle est $[406\,;464]$, et ~339~ est dehors : **on rejette encore le modèle**.
   b. Le logiciel donne :

      | | $p=0.42$ | $p=0.43$ |
      | --- | --- | --- |
      | $a$ | $337$ | $346$ |
      | $b$ | $394$ | $403$ |
      | $P(X\leqslant a-1)$ | $0.0232$ | $0.0248$ |
      | $P(X\leqslant a)$ | $0.0273$ | $0.0291$ |
      | $P(X\leqslant b-1)$ | $0.9729$ | $0.9739$ |
      | $P(X\leqslant b)$ | $0.9769$ | $0.9777$ |

      Le nombre ~339~ est dans $[337\,;394]$, mais pas dans $[346\,;403]$. Quand ~p~ augmente encore, l'intervalle se déplace vers les grands nombres et s'éloigne de ~339~. **La plus grande valeur, au centième, est ~p=0.42~.** Pour que le hasard explique la valeur ~339~, il faudrait donc que les personnes d'origine mexicaine soient au plus ~42~ % environ des personnes éligibles, alors qu'elles sont ~79.1~ % des habitants.
   c. **Les calculs écartent un tirage au hasard dans la population**, et même un tirage parmi les personnes éligibles si leur proportion ~p~ dépasse ~0.42~ environ. **Ils ne disent ni pourquoi l'écart existe, ni qui en est responsable, ni avec quelle intention.** La Cour a jugé que c'était à l'État d'expliquer cet écart.
