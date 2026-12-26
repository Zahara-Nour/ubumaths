La courbe donnée est celle de ~N~ (le nombre total). Le nombre de nouveaux malades par jour est l'étage du dessous : il est donné par les **valeurs** de $N'$ ; son **évolution** (il augmente ou il diminue) est donnée par les **variations** de $N'$, c'est-à-dire par la **convexité** de ~N~.

1. La courbe de ~N~ monte sur tout $[0\,;20]$ : ~N~ est **croissante**. C'est toujours le cas pour un nombre total : chaque jour, il s'ajoute des malades (ou aucun), mais on n'en retire jamais. Autrement dit, $N'(t)\geqslant0$.

2. Sur la courbe : ~N~ est **convexe sur $[0\,;10]$** (la courbe monte de plus en plus vite) et **concave sur $[10\,;20]$** (elle monte de moins en moins vite). Le **point d'inflexion** a pour coordonnées $(10\,;500)$ : la courbe y traverse sa tangente.

3.
   a. ~N~ convexe sur $[0\,;10]$ : $N'$ est croissante, le nombre de nouveaux malades par jour **augmente**. ~N~ concave sur $[10\,;20]$ : $N'$ est décroissante, ce nombre **diminue**. Au point d'inflexion, $N'$ est **maximale** : ~t=10~ est le **jour du pic** des nouveaux cas.
   b. $N'(10)$ est le coefficient directeur de la tangente en $(10\,;500)$, qui passe par $(6\,;0)$ :

      $$N'(10)=\frac{500-0}{10-6}=125$$

      Au jour du pic, il y a environ **125 nouveaux malades par jour**.

4. Le titre est faux : au jour ~14~, ~N~ est encore croissante (le nombre total de malades augmente toujours, environ ~880~ malades). Ce qui diminue, c'est $N'$, le nombre de **nouveaux** cas par jour, parce que ~N~ est **concave** sur $[10\,;20]$. Piège : confondre « ~N~ diminue » (signe de $N'$) et « $N'$ diminue » (convexité de ~N~). Un titre exact : « **Le nombre de nouveaux cas par jour diminue.** »

5. $N'$ est positive, croissante sur $[0\,;10]$, maximale en ~t=10~ (valeur ~125~), puis décroissante sur $[10\,;20]$ : la courbe est **en cloche**, presque nulle au début et à la fin.

   ```courbe
   x: 0 ; 20
   y: 0 ; 140
   grille: 2 ; 20
   g(x) = 500*exp(-0.5*(x-10))/(1+exp(-0.5*(x-10)))^2   rouge
   points: P(10 ; 125)
   axes: x = t (jours) ; y = N'(t)
   taille: grande
   description: Courbe en cloche de N', presque nulle en t = 0 et t = 20, maximale au point P(10 ; 125).
   ```

Pour information :

$$N(t)=\frac{1000}{1+e^{-0.5(t-10)}}$$

et

$$N'(t)=\frac{500\,e^{-0.5(t-10)}}{\left(1+e^{-0.5(t-10)}\right)^2}$$

d'où $N'(10)=\frac{500}{4}=125$ et $N(14)\approx881$.
