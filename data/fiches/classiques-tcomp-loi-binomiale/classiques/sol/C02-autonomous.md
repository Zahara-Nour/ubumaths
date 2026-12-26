On fait comme si les personnes avaient été tirées au sort, et on regarde si la valeur observée fait partie des résultats habituels d'un tel tirage.

1. On répète ~870~ fois la même épreuve, « choisir une personne au hasard ». Elle a deux issues : la personne est d'origine mexicaine (succès, de probabilité ~0.791~) ou non. Les habitants sont si nombreux que retirer quelques personnes ne change presque pas les proportions. On fait donc comme si les tirages étaient identiques et indépendants. ~X~ compte les succès : **~X~ suit la loi $\mathcal{B}(870\,;0.791)$**.

   $$E(X)=870\times0.791=688.17$$

   $$\sigma(X)=\sqrt{870\times0.791\times0.209}\approx11.99$$

   On attend en moyenne environ ~688~ personnes d'origine mexicaine. L'écart est ~688.17-339=349.17~, et :

   $$\dfrac{349.17}{\sigma(X)}\approx29.1$$

   **La valeur ~339~ est à environ ~29.1~ écarts types au-dessous de l'espérance.** La calculatrice donne :

   | $k$ | $P(X\leqslant k)$ |
   | --- | --- |
   | $663$ | $0.0210$ |
   | $664$ | $0.0255$ |
   | $710$ | $0.9702$ |
   | $711$ | $0.9756$ |

   L'intervalle est $[664\,;711]$, et ~339~ est dehors. **On rejette le modèle du tirage au sort.**

2. Soit ~Y~ le nombre de personnes d'origine mexicaine dans un jury de ~12~ personnes choisies au hasard. Pour les mêmes raisons, ~Y~ suit la loi $\mathcal{B}(12\,;0.791)$. La calculatrice donne :

   | $k$ | $P(Y\leqslant k)$ |
   | --- | --- |
   | $6$ | $0.0239$ |
   | $7$ | $0.0851$ |
   | $11$ | $0.940$ |
   | $12$ | $1$ |

   L'intervalle est $[7\,;12]$. **On rejette le modèle si le jury compte au plus ~6~ personnes d'origine mexicaine.** On ne le rejette pas si elles sont ~7~ sur ~12~, même si ~58~ % semble loin de ~79.1~ %.

   Sur ~870~ personnes, une proportion de ~58~ % représente environ ~505~ personnes. Or ~505~ est hors de $[664\,;711]$ : **on rejetterait le modèle**. Un même pourcentage est donc beaucoup plus surprenant sur un grand nombre de personnes que sur un petit.

3. Le logiciel donne :

   | | $p=0.5$ | $p=0.43$ | $p=0.42$ |
   | --- | --- | --- | --- |
   | $a$ | $406$ | $346$ | $337$ |
   | $b$ | $464$ | $403$ | $394$ |
   | $P(X\leqslant a-1)$ | $0.0227$ | $0.0248$ | $0.0232$ |
   | $P(X\leqslant a)$ | $0.0266$ | $0.0291$ | $0.0273$ |
   | $P(X\leqslant b-1)$ | $0.9734$ | $0.9739$ | $0.9729$ |
   | $P(X\leqslant b)$ | $0.9773$ | $0.9777$ | $0.9769$ |

   Le nombre ~339~ est hors de $[406\,;464]$ et de $[346\,;403]$ : on rejette le modèle pour ~p=0.5~ et pour ~p=0.43~. Il est dans $[337\,;394]$ : on ne le rejette pas pour ~p=0.42~. Quand ~p~ augmente, l'intervalle se déplace vers les grands nombres et s'éloigne de ~339~.

   **La plus grande valeur, au centième, est ~p=0.42~.** Pour que le hasard explique la valeur ~339~, il faudrait donc que les personnes d'origine mexicaine soient au plus ~42~ % environ des personnes éligibles, alors qu'elles sont ~79.1~ % des habitants.

4. **Les calculs écartent un tirage au hasard dans la population**, et même un tirage parmi les personnes éligibles si leur proportion ~p~ dépasse ~0.42~ environ. **Ils ne disent ni pourquoi l'écart existe, ni qui en est responsable, ni avec quelle intention.** La Cour a jugé que c'était à l'État d'expliquer cet écart.
