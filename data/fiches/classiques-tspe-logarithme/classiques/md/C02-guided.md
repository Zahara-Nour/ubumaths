Le son d'une corde a une **fréquence**, en hertz (Hz) : plus elle est grande, plus la note est aiguë. Monter d'une **octave**, c'est doubler la fréquence. Dans la **gamme tempérée**, celle du piano, l'octave est partagée en ~12~ **demi-tons** : monter d'un demi-ton multiplie toujours la fréquence par le même nombre ~q>0~. Pour ~a>0~ et ~b~ réel, on pose $a^b=\mathrm{e}^{b\ln(a)}$ ; si ~b~ est entier, c'est la puissance habituelle.

1. Le demi-ton.
   a. Justifier que $q^{12}=2$. En déduire que $q=\mathrm{e}^{\frac{\ln(2)}{12}}=2^{\frac{1}{12}}$, puis donner une valeur approchée de ~q~ à $10^{-4}$ près.
   b. La note « la » de référence a pour fréquence ~440~ Hz. On note $f_n$ la fréquence de la note située ~n~ demi-tons au-dessus (~n~ entier ; en dessous si ~n<0~). Exprimer $f_n$ en fonction de ~n~.
   c. Calculer les fréquences du do (~n=3~), du mi (~n=7~) et du la grave (~n=-12~), au centième près.
2. Compter les demi-tons. Pour ~n~ réel, on dit que ~n~ demi-tons séparent deux notes quand le rapport de leurs fréquences est $q^n$.
   a. Soit ~r>0~. Montrer que $q^n=r$ si et seulement si $n=\dfrac{12\ln(r)}{\ln(2)}$.
   b. À l'oreille, deux notes s'accordent très bien quand le rapport de leurs fréquences est $\dfrac{3}{2}$ (la **quinte juste**) ou $\dfrac{5}{4}$ (la **tierce majeure**). Combien de demi-tons font ces deux intervalles, à ~0.001~ près ?
   c. Au piano, on les remplace par ~7~ et ~4~ demi-tons. Comparer ~q^7~ à $\dfrac{3}{2}$ et ~q^4~ à $\dfrac{5}{4}$.
3. Le cycle des quintes. En montant de quinte juste en quinte juste, retombe-t-on un jour sur la note de départ, à des octaves près ?
   a. Calculer le quotient $\dfrac{(3/2)^{12}}{2^7}$ sous forme de fraction, puis l'écart en demi-tons entre douze quintes justes et sept octaves.
   b. On suppose qu'il existe des entiers naturels ~a~ et ~b~, avec $a\geqslant1$, tels que $\left(\dfrac{3}{2}\right)^a=2^b$. Montrer que $3^a=2^{a+b}$, puis trouver une contradiction. Conclure.
   c. On partage l'octave en ~N~ degrés égaux, où ~N~ est un entier, $N\geqslant1$. Montrer qu'aucun nombre entier ~k~ de degrés ne donne une quinte exacte.
4. Pourquoi ~12~ ? L'octave est toujours partagée en ~N~ degrés égaux.
   a. Montrer que la quinte juste vaut $N\times\dfrac{\ln(3/2)}{\ln(2)}$ degrés.
   b. Soit ~k~ l'entier le plus proche de ce nombre. Montrer que l'écart, en demi-tons, entre ~k~ degrés et la quinte juste est $\delta_N=12\left|\dfrac{k}{N}-\dfrac{\ln(3/2)}{\ln(2)}\right|$. Le calculer, à ~0.001~ près, pour ~N=5~, ~N=7~, ~N=12~ et ~N=19~.
   c. Le programme suivant doit afficher les valeurs de ~N~, de ~1~ à ~60~, qui font mieux que toutes les précédentes. Le compléter, l'exécuter, puis commenter.

      ```python
      from math import log

      quinte = log(3 / 2) / log(2)
      record = 12
      for N in range(1, 61):
          k = round(N * quinte)
          ecart = .........
          if .........:
              record = ecart
              print(N, k, round(ecart, 4))
      ```

5. Les frettes de la guitare. La fréquence du son d'une corde est inversement proportionnelle à la longueur qui vibre. La corde mesure ~65~ cm. Quand on appuie sur la frette numéro ~n~, à la distance $d_n$ du bout du manche (le sillet), seul le reste de la corde vibre, et la note monte de ~n~ demi-tons.
   a. Montrer que $d_n=65\left(1-2^{-\frac{n}{12}}\right)$, en centimètres.
   b. Calculer $d_1$, $d_5$, $d_7$ et $d_{12}$, au centième près. Où est la douzième frette ?
   c. Montrer que les écarts $d_{n+1}-d_n$ entre deux frettes voisines forment une suite géométrique. Que peut-on en dire ?
