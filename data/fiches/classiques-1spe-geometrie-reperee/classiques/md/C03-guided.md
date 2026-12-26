Un **triplet pythagoricien** est formé de trois entiers strictement positifs $(a\,;b\,;c)$ tels que ~a^2+b^2=c^2~. Par exemple, $(3\,;4\,;5)$ en est un. On cherche tous les autres à l'aide d'un cercle et de droites.

Dans un repère orthonormé d'origine ~O~, on note $\mathcal{C}$ le cercle de centre ~O~ et de rayon ~1~, et ~A~ le point $(-1\,;0)$. Pour tout nombre réel ~t~, on note ~d_t~ la droite passant par ~A~ et de pente ~t~.

```figure
fenetre: -1.7 ; 1.7 ; -1.3 ; 1.3
axes: oui
graduations: non
taille: moyenne
description: Le cercle de centre O et de rayon 1, le point A à gauche sur l'axe des abscisses, une droite passant par A qui recoupe le cercle.
---
O = point(0, 0, etiquette="bas-droite")
cercle(O, 1, couleur="bleu", epaisseur=2)
A = point(-1, 0, etiquette="haut-gauche")
S = point(0.7817, 0.6236, etiquette="aucune")
droite(A, S, couleur="orange", epaisseur=2)
texte(0.86, 0.82, "Mₜ")
texte(1.45, 0.7, "dₜ")
```

1. Des triplets aux points du cercle.
   a. Montrer que, si $(a\,;b\,;c)$ est un triplet pythagoricien, alors le point $\left(\dfrac{a}{c}\,;\dfrac{b}{c}\right)$ appartient à $\mathcal{C}$.
   b. Quel point obtient-on avec le triplet $(3\,;4\,;5)$ ? avec le triplet $(6\,;8\,;10)$ ?
2. Le second point d'intersection.
   a. Déterminer une équation de la droite ~d_t~.
   b. Soit ~M~ le point de ~d_t~ d'abscisse ~x~. Montrer que ~M~ appartient à $\mathcal{C}$ si et seulement si $(x+1)\left(x-1+t^2(x+1)\right)=0$. On pourra factoriser ~x^2-1~.
   c. En déduire que ~d_t~ coupe $\mathcal{C}$ en ~A~ et en un second point, noté ~M_t~, de coordonnées :

      $$\left(\dfrac{1-t^2}{1+t^2}\,;\dfrac{2t}{1+t^2}\right)$$

3. Fabriquer des triplets.
   a. Calculer les coordonnées de ~M_t~ pour $t=\dfrac{1}{2}$, $t=\dfrac{2}{3}$ et $t=\dfrac{1}{4}$. Quel triplet pythagoricien lit-on dans chaque cas ?
   b. Soit ~p~ et ~q~ deux entiers tels que ~0<p<q~. Montrer que ~(q^2-p^2)^2+(2pq)^2=(q^2+p^2)^2~. En déduire un triplet pythagoricien.
   c. Vérifier que, pour $t=\dfrac{p}{q}$, le point ~M_t~ est le point associé à ce triplet.
   d. Deux triplets proportionnels, comme $(3\,;4\,;5)$ et $(6\,;8\,;10)$, donnent le même point de $\mathcal{C}$. Montrer qu'il existe une infinité de triplets pythagoriciens dont aucun n'est proportionnel à un autre.
4. La fonction `triplets(n)` doit renvoyer la liste des triplets obtenus à la question 3) b) pour tous les entiers ~p~ et ~q~ tels que $1\leqslant p<q\leqslant n$.
   a. Compléter les pointillés.

      ```python
      def triplets(n):
          liste = []
          for q in range(2, n + 1):
              for p in range(1, .....):
                  a = .........
                  b = .........
                  c = q**2 + p**2
                  liste.append((a, b, c))
          return liste
      ```

   b. Quelle liste `triplets(4)` renvoie-t-elle ?
5. Les a-t-on tous ?
   a. Soit $M(x\,;y)$ un point de $\mathcal{C}$, autre que ~A~, dont les deux coordonnées sont des nombres rationnels. Pourquoi a-t-on $x\neq-1$ ? Montrer que ~M=M_t~, où $t=\dfrac{y}{x+1}$, et que ~t~ est un nombre rationnel.
   b. Soit $(a\,;b\,;c)$ un triplet pythagoricien. Montrer que le nombre ~t~ associé au point $\left(\dfrac{a}{c}\,;\dfrac{b}{c}\right)$ est $t=\dfrac{b}{a+c}$, et que ~0<t<1~.
   c. En déduire que tout triplet pythagoricien est proportionnel à un triplet de la question 3) b).
   d. Trouver ~p~ et ~q~ pour le triplet $(21\,;20\,;29)$, puis pour le triplet $(119\,;120\,;169)$. Ce dernier correspond à la première ligne de la tablette babylonienne Plimpton 322, gravée vers 1800 avant notre ère.

      Source : E. Robson, « Neither Sherlock Holmes nor Babylon: A Reassessment of Plimpton 322 », Historia Mathematica, 2001.
