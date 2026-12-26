Dire que le randonneur est au même endroit à la même heure, c'est dire que la différence des deux distances s'annule : on applique le théorème des valeurs intermédiaires à cette différence.

1.
   a. Samedi, il est en bas à 8 h et au refuge à 18 h : **~m(0)=0~ et ~m(10)=15~**. Dimanche, il est au refuge à 8 h, puis en bas à partir de 14 h : **~d(0)=15~ et ~d(10)=0~**.
   b. Entre deux instants très proches, le randonneur n'avance que de très peu : sa position ne fait pas de saut. **Il est donc raisonnable de supposer que ~m~ et ~d~ sont continues.**

2.
   a. L'égalité ~h(t)=0~ signifie ~m(t)=d(t)~ : **à l'instant ~t~, il est à la même distance du bas les deux jours**, donc au même endroit du sentier. On calcule ~h(0)=0-15=-15~ et ~h(10)=15-0=15~.
   b. La fonction ~h~ est continue sur $[0\,;10]$, comme différence de deux fonctions continues. De plus, ~h(0)=-15~ et ~h(10)=15~, donc ~0~ est compris entre ~h(0)~ et ~h(10)~. D'après le théorème des valeurs intermédiaires, il existe un réel $t_0$ de $[0\,;10]$ tel que $h(t_0)=0$, c'est-à-dire $m(t_0)=d(t_0)$.

      **À l'instant $t_0$, le randonneur est au même endroit du sentier les deux jours.**

   c. On imagine que le trajet du samedi et celui du dimanche sont faits le même jour par deux randonneurs. À 8 h, l'un part du bas et l'autre du refuge, sur le même sentier. Le premier va du bas au refuge, le second du refuge au bas : **ils se croisent forcément**. Le lieu où ils se croisent est le lieu cherché.
   d. **Plusieurs instants.** Samedi, il fait une pause de 11 h à 12 h au bord d'un lac. Dimanche, il fait une pause au même endroit de 11 h 30 à 12 h 30. Tous les instants entre 11 h 30 et 12 h conviennent. Le lieu, lui, est le même.

      **Plusieurs lieux.** Il suffit qu'il revienne sur ses pas. Samedi, il est à ~6~ km du bas à 11 h, il redescend chercher son chapeau à ~3~ km du bas, où il est à 12 h, puis il remonte jusqu'au refuge. Dimanche, il descend sans jamais s'arrêter ; il est à ~5.5~ km du bas à 11 h et à ~4~ km du bas à 12 h.

      | Heure | $8$ h | $11$ h | $12$ h | $18$ h |
      | --- | --- | --- | --- | --- |
      | Samedi (km) | $0$ | $6$ | $3$ | $15$ |
      | Dimanche (km) | $15$ | $5.5$ | $4$ | $0$ |
      | Signe de $h$ | $-$ | $+$ | $-$ | $+$ |

      La fonction ~h~ est continue et change de signe trois fois : elle s'annule au moins trois fois. Comme il descend sans s'arrêter dimanche, il est à trois endroits différents à ces trois instants : **au moins trois lieux conviennent**.

3.
   a. ~m(0)=0~ et ~m(10)=45-30=15~ : il part du bas à 8 h et arrive au refuge à 18 h. ~d(0)=15~ et ~d(6)=15-15=0~ : il part du refuge à 8 h et arrive en bas à 14 h. Les deux expressions de ~d~ donnent ~0~ pour ~t=6~, donc ~d~ est bien continue.

      La fonction ~m~ est un polynôme, donc elle est dérivable sur $[0\,;10]$, et :

      $$m'(t)=0.9t-0.09t^2=0.09t(10-t)$$

      Pour tout ~t~ de $]0\,;10[$, ~t>0~ et ~10-t>0~, donc $m'(t)>0$. **La fonction ~m~ est strictement croissante sur $[0\,;10]$.**

   b. **Sur $[0\,;6]$.** On a $h(t)=m(t)+2.5t-15$. Les fonctions ~m~ et $t\mapsto2.5t-15$ sont strictement croissantes, donc leur somme ~h~ est strictement croissante. Elle est aussi continue. De plus, ~h(0)=-15~ et :

      $$h(6)=16.2-6.48-0=9.72$$

      Comme ~0~ est compris entre ~-15~ et ~9.72~, le théorème des valeurs intermédiaires, dans le cas strictement monotone, donne une unique solution $\alpha$ dans $[0\,;6]$.

      **Sur $]6\,;10]$.** On a ~d(t)=0~, donc ~h(t)=m(t)~. Comme ~m~ est strictement croissante, ~m(t)>m(0)=0~ : l'équation n'a pas de solution dans cet intervalle.

      **L'équation ~h(t)=0~ a donc une unique solution $\alpha$ dans $[0\,;10]$.**

   c. La calculatrice donne $h(3.93)\approx-0.046$ et $h(3.94)\approx0.0007$. La fonction ~h~ est continue et change de signe entre ~3.93~ et ~3.94~, donc $3.93<\alpha<3.94$.

      **L'heure.** Comme $0.93\times60=55.8$ et $0.94\times60=56.4$, l'instant $\alpha$ est entre ~3~ h ~55.8~ min et ~3~ h ~56.4~ min après 8 h : **il est environ 11 h 56**.

      **Le lieu.** La fonction ~d~ est décroissante, donc $d(3.94)<d(\alpha)<d(3.93)$, c'est-à-dire $5.15<d(\alpha)<5.175$ : le lieu est **à environ ~5.2~ km du bas**.

      ```courbe
      x: 0 ; 10.5
      y: -1 ; 16
      grille: 1 ; 3
      m(x) = 0.45*x^2-0.03*x^3 sur [0 ; 10]   bleu   nom=m
      d(x) = 15-2.5*x sur [0 ; 6]   orange   nom=d
      k(x) = 0 sur [6 ; 10]   orange
      points: A(3.94 ; 5.15)
      axes: x = Temps t (h) ; y = Distance au bas (km)
      taille: moyenne
      description: La courbe de m (bleu) monte de 0 à 15 entre t = 0 et t = 10. La courbe de d (orange) descend de 15 à 0 entre t = 0 et t = 6, puis reste à 0. Elles se coupent en un seul point A, d'abscisse environ 3.94 et d'ordonnée environ 5.15.
      ```

      Le point commun ~A~ des deux courbes donne l'instant et le lieu.

4.
   a. **Non.** Samedi, le randonneur est sur le sentier entre 8 h et 18 h. Dimanche, il y est après 19 h. Les deux trajets n'ont aucune heure commune : on ne peut plus comparer les deux positions à la même heure sur le sentier, et le raisonnement ne s'applique plus. (À 18 h 30, par exemple, il est au refuge les deux jours, mais il ne marche pas.)
   b. **Oui.** On étudie ~h=m-d~ entre 10 h et 16 h, c'est-à-dire sur l'intervalle $[2\,;8]$, où elle est encore continue.

      À 10 h, dimanche, il est au refuge : ~d(2)=15~. Samedi, à 10 h, il n'a pas encore atteint le refuge : ~m(2)<15~. Donc ~h(2)<0~.

      À 16 h, dimanche, il est en bas : ~d(8)=0~. Samedi, à 16 h, il a quitté le bas et n'y est pas revenu : ~m(8)>0~. Donc ~h(8)>0~.

      Ainsi, ~0~ est compris entre ~h(2)~ et ~h(8)~. D'après le théorème des valeurs intermédiaires, ~h~ s'annule sur $[2\,;8]$ : **il existe encore un lieu où il passe à la même heure les deux jours**.

5.
   a. Le nombre ~k(t)~ est l'augmentation, en kilomètres, de la distance au bas entre les instants ~t~ et ~t+5~. Si ~t~ est dans $[0\,;5]$, alors ~t+5~ est dans $[5\,;10]$ : ~k(t)~ existe. La fonction $t\mapsto m(t+5)$ est continue, comme composée de fonctions continues, donc **~k~ est continue sur $[0\,;5]$**, comme différence de fonctions continues.
   b. On calcule :

      $$\begin{align*} k(0)+k(5) &= m(5)-m(0)+m(10)-m(5) \\ &= m(10)-m(0) \\ &= 15 \end{align*}$$

      Si ~k(0)~ et ~k(5)~ étaient tous les deux strictement inférieurs à ~7.5~, leur somme serait strictement inférieure à ~15~. S'ils étaient tous les deux strictement supérieurs à ~7.5~, elle serait strictement supérieure à ~15~. Les deux cas sont impossibles, donc **~7.5~ est compris entre ~k(0)~ et ~k(5)~**.

   c. La fonction ~k~ est continue sur $[0\,;5]$ et ~7.5~ est compris entre ~k(0)~ et ~k(5)~. D'après le théorème des valeurs intermédiaires, il existe un réel $t_1$ de $[0\,;5]$ tel que $k(t_1)=7.5$.

      **Entre les instants $t_1$ et $t_1+5$, la distance au bas augmente d'exactement ~7.5~ km.** Ce résultat est vrai pour toute marche continue, quels que soient le rythme et les pauses.
