On sait calculer une vitesse moyenne. Mais quelle est la vitesse d'une bille à un instant précis, alors qu'elle accélère sans cesse ?

Au début du XVIIᵉ siècle, Galilée fait rouler des billes sur une planche inclinée : le mouvement est assez lent pour être mesuré. Pour comparer les durées, il pèse l'eau qui s'écoule d'un récipient.

Ici, la planche mesure ~2.5~ m. On lâche la bille en haut, sans la pousser. Au bout de ~t~ secondes, elle a parcouru ~d(t)=10t^2~ centimètres, avec ~t~ dans $[0\,;5]$.

**Un outil nouveau : la vitesse à un instant donné.** Une vitesse moyenne est une distance divisée par une durée. À un instant précis, la distance parcourue est nulle et la durée aussi : on ne peut pas diviser par zéro. L'idée est de calculer des vitesses moyennes sur des durées de plus en plus courtes.

*Exemple, avec un autre mouvement.* Au bout de ~t~ secondes, une voiture télécommandée a parcouru ~p(t)=3t^2~ mètres. On cherche sa vitesse à l'instant ~1~. On calcule d'abord sa vitesse moyenne entre les instants ~1~ et ~1.5~. Comme ~p(1)=3~ et ~p(1.5)=6.75~, on a :

$$\dfrac{6.75-3}{1.5-1}=\dfrac{3.75}{0.5}=7.5$$

La vitesse moyenne est ~7.5~ m/s. On recommence entre les instants ~1~ et ~1+h~, avec ~h~ de plus en plus proche de ~0~. Si ~h~ est négatif, l'instant ~1+h~ est avant l'instant ~1~, et le même quotient convient. Par exemple, pour ~h=-0.1~ :

$$\dfrac{p(0.9)-p(1)}{-0.1}=\dfrac{2.43-3}{-0.1}=5.7$$

| $h$ | $0.5$ | $0.1$ | $0.01$ | $-0.01$ | $-0.1$ |
| --- | --- | --- | --- | --- | --- |
| vitesse | $7.5$ | $6.3$ | $6.03$ | $5.97$ | $5.7$ |

Ces vitesses moyennes, en m/s, semblent s'approcher de ~6~. On le vérifie en gardant la lettre ~h~, qui désigne un nombre non nul :

$$\begin{align*} p(1+h)-p(1) &= 3(1+h)^2-3 \\ &= 3(1+2h+h^2)-3 \\ &= 6h+3h^2 \\ &= h(6+3h) \end{align*}$$

On divise par ~h~ : la vitesse moyenne est ~6+3h~. Quand ~h~ s'approche de ~0~, le nombre ~3h~ s'approche aussi de ~0~, et ~6+3h~ s'approche de ~6~. On dit que la vitesse à l'instant ~1~ est ~6~ m/s.

*Les mots.* Soit ~f~ une fonction, ~a~ un nombre et ~h~ un nombre non nul. Le **taux de variation** de ~f~ entre ~a~ et ~a+h~ est le quotient :

$$\dfrac{f(a+h)-f(a)}{h}$$

Si ce taux s'approche d'un nombre fixe quand ~h~ s'approche de ~0~, ce nombre s'appelle le **nombre dérivé** de ~f~ en ~a~. Quand ~f~ donne une distance en fonction du temps, le taux de variation est une vitesse moyenne, et le nombre dérivé est la **vitesse instantanée** à l'instant ~a~. Dans l'exemple, le nombre dérivé de ~p~ en ~1~ est ~6~.

1. La bille accélère.
   a. Calculer la distance parcourue pendant chacune des cinq secondes. Diviser ces distances par la première. Que remarque-t-on ?
   b. Démontrer que la fonction ~d~ est croissante sur $[0\,;5]$.
2. La vitesse à l'instant ~2~.
   a. Calculer le taux de variation de ~d~ entre ~2~ et ~2+h~ pour plusieurs nombres ~h~ proches de ~0~, positifs et négatifs. Quelle vitesse instantanée peut-on conjecturer ?
   b. Démontrer ce résultat en gardant la lettre ~h~.
3. La vitesse à un instant quelconque.
   a. Déterminer la vitesse instantanée $v(a)$ de la bille à un instant ~a~ de $[0\,;5]$. Est-elle proportionnelle à ~a~ ?
   b. Au bout de ~5~ s, la bille arrive en bas de la planche, puis roule sur un sol plat. On suppose qu'elle garde la vitesse qu'elle avait en bas. Quelle distance parcourt-elle sur le sol en ~5~ s ? Comparer à la longueur de la planche.
4. La bille lancée vers le haut. On lance maintenant la bille depuis le bas de la planche, vers le haut. Au bout de ~t~ secondes, sa distance au point de départ est ~e(t)=60t-10t^2~ centimètres, avec ~t~ dans $[0\,;6]$. Une vitesse négative signifie que cette distance diminue.
   a. Déterminer la vitesse instantanée à un instant ~a~. À quel instant la bille s'arrête-t-elle avant de redescendre ?
   b. Conjecturer la plus grande distance atteinte, puis démontrer que c'est bien le maximum de ~e~.
