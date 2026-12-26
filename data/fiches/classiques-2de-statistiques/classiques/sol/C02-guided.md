L'idée : quand on déplace un peu l'arrêt, on compte les maisons dont on s'éloigne et celles dont on se rapproche. L'équilibre se trouve à la médiane, et non à la moyenne.

1.
   a. La somme des abscisses est ~1+2+4+9+14=30~, et ~30/5=6~. La série est rangée et a ~5~ valeurs : la médiane est la troisième. **La moyenne est ~6~ et la médiane ~4~.**
   b. On calcule les cinq distances, puis leur somme :

      $$\begin{align*} f(6) &= 5+4+2+3+8 = 22 \\ f(4) &= 3+2+0+5+10 = 20 \end{align*}$$

      L'unité est ~100~ m. **La somme est $2\,200$ m pour l'arrêt placé à la moyenne et $2\,000$ m pour l'arrêt placé à la médiane.**

   c. **Non** : l'arrêt placé à la médiane donne une somme plus petite.

2.
   a. De ~4~ à ~5~, l'arrêt s'éloigne de ~1~ des maisons A, B et C. Il se rapproche de ~1~ des maisons D et E. La somme change de ~3-2=1~ : **~f(5)=20+1=21~**.

      De ~4~ à ~3~, l'arrêt s'éloigne de ~1~ des maisons C, D et E. Il se rapproche de ~1~ des maisons A et B. La somme augmente encore de ~1~ : **~f(3)=20+1=21~**.

   b. Si ~x~ est dans $[2\,;4]$, les maisons A et B sont avant l'arrêt, ou au même endroit. Les maisons C, D et E sont après l'arrêt, ou au même endroit. La somme des distances à A et à B est ~(x-1)+(x-2)=2x-3~. La somme des distances à C, D et E est ~(4-x)+(9-x)+(14-x)=27-3x~.

      $$f(x)=2x-3+27-3x=24-x$$

      Si ~x~ est dans $[4\,;9]$, les maisons A, B et C sont avant l'arrêt. La somme de leurs distances est ~(x-1)+(x-2)+(x-4)=3x-7~. Celle des distances à D et à E est ~(9-x)+(14-x)=23-2x~.

      $$f(x)=3x-7+23-2x=16+x$$

      **On retrouve les deux expressions demandées.**

   c. Les coefficients directeurs sont ~-3~ sur $[1\,;2]$, puis ~-1~ sur $[2\,;4]$ : ~f~ est décroissante. Ils sont ensuite ~1~ sur $[4\,;9]$, puis ~3~ sur $[9\,;14]$ : ~f~ est croissante. De plus, ~f(1)=28-3=25~ et ~f(14)=3*14-2=40~.

      ```variation
      variable: x
      domain: 1, 4, 14

      variation: f(x)
        1: 25, top
        4: 20, bottom
        14: 40, top
      ```

      Voici la courbe de ~f~. Elle est faite de quatre segments. Son point le plus bas est $M(4\,;20)$.

      ```courbe
      x: 0 ; 15
      y: 0 ; 42
      grille: 1 ; 5
      axes: x = x ; y = f(x)
      f(x) = 28-3*x sur [1 ; 2]   bleu
      g(x) = 24-x sur [2 ; 4]   bleu
      h(x) = 16+x sur [4 ; 9]   bleu
      k(x) = 3*x-2 sur [9 ; 14]   bleu
      points: M(4 ; 20)
      taille: moyenne
      description: Ligne brisée de quatre segments. Elle descend du point (1 ; 25) au point (2 ; 22), puis au point M(4 ; 20), le plus bas. Elle monte ensuite jusqu'au point (9 ; 25), puis jusqu'au point (14 ; 40).
      ```

   d. **Le minimum de ~f~ est ~20~. Il est atteint pour ~x=4~, et seulement là**, c'est-à-dire à la médiane.

3.
   a. Quand l'arrêt est entre A et E, la somme des deux distances est la distance entre A et E, c'est-à-dire ~14-1=13~. **Elle vaut ~13~ et ne dépend pas de la place de l'arrêt.**
   b. **Si l'arrêt est entre B et D, la somme est ~9-2=7~. Sinon, elle est strictement plus grande que ~7~**, car l'arrêt est alors à l'extérieur : l'une des deux distances est déjà plus grande que la distance entre B et D.
   c. L'arrêt est toujours entre A et E, et la distance à C est positive ou nulle.

      $$f(x)\geqslant13+7+0=20$$

      Pour avoir l'égalité, il faut que la distance à C soit nulle, donc ~x=4~. L'arrêt est alors bien entre B et D. **On a $f(x)\geqslant20$, avec égalité seulement pour ~x=4~.**

   d. On regroupe les maisons par paires, de l'extérieur vers l'intérieur. Il reste une maison, celle du milieu. Un arrêt placé devant elle est entre les deux maisons de chaque paire, et à une distance nulle de la maison du milieu. **Il faut construire l'arrêt devant la maison du milieu, à la médiane des abscisses.** On n'a utilisé que l'ordre des maisons.

4.
   a. La somme des abscisses est ~1+2+4+9+140=156~, et ~156/5=31.2~. **La moyenne passe de ~6~ à ~31.2~, mais la médiane est toujours ~4~.** D'après la question 3) d), **le meilleur arrêt est toujours à l'abscisse ~4~**.
   b. Il reste les maisons A, B, C et D, aux abscisses ~1~, ~2~, ~4~ et ~9~. On regroupe A et D, puis B et C. Si ~x~ est dans $[2\,;4]$, l'arrêt est entre les deux maisons de chaque paire :

      $$(9-1)+(4-2)=8+2=10$$

      Si ~x~ n'est pas dans $[2\,;4]$, la somme des distances à B et à C est strictement plus grande que ~2~, et celle des distances à A et à D vaut au moins ~8~. **Tous les points de $[2\,;4]$ donnent la somme ~10~, qui est la plus petite.** La médiane est ~(2+4)/2=3~ : **elle est au milieu de cet intervalle**.

   c. La série des neuf abscisses est ~1~ ; ~2~ ; ~4~ ; ~9~ ; ~14~ ; ~14~ ; ~14~ ; ~14~ ; ~14~. **La médiane est la cinquième valeur, ~14~.**

      On associe une personne de l'immeuble à chacune des personnes des maisons A, B, C et D. Il reste une personne dans l'immeuble. Les sommes des distances de chaque paire valent au moins :

      $$13+12+10+5=40$$

      Pour ~x=14~, la somme est égale à ~40~. Pour ~x<14~, la distance de la dernière personne n'est pas nulle : la somme est plus grande. **Il faut construire l'arrêt devant l'immeuble. La somme est alors ~40~, soit $4\,000$ m.**

5.
   a. On reprend les distances de la question 1) b) :

      $$\begin{align*} S(6) &= 25+16+4+9+64 = 118 \\ S(4) &= 9+4+0+25+100 = 138 \end{align*}$$

      **On obtient ~S(6)=118~ et ~S(4)=138~.** Cette fois, la moyenne fait mieux que la médiane.

   b. On développe les cinq carrés :

      $$\begin{align*} (x-1)^2 &= x^2-2x+1 \\ (x-2)^2 &= x^2-4x+4 \\ (x-4)^2 &= x^2-8x+16 \\ (x-9)^2 &= x^2-18x+81 \\ (x-14)^2 &= x^2-28x+196 \end{align*}$$

      On additionne. Le coefficient de ~x~ est ~-(2+4+8+18+28)=-60~, et ~1+4+16+81+196=298~. **On obtient ~S(x)=5x^2-60x+298~.**

   c. On développe l'expression donnée :

      $$\begin{align*} 5(x-6)^2+118 &= 5(x^2-12x+36)+118 \\ &= 5x^2-60x+180+118 \\ &= 5x^2-60x+298 \end{align*}$$

      **C'est bien ~S(x)~.**

   d. Un carré est positif ou nul, donc $S(x)\geqslant118$. L'égalité a lieu si ~x-6=0~. **Le minimum de ~S~ est ~118~. Il est atteint pour ~x=6~ : c'est la moyenne des abscisses.** Avec les carrés, une grande distance pèse très lourd. Les maisons D et E, plus lointaines, tirent l'arrêt vers elles.
   e. Pour ~x=6~, les cinq distances sont les écarts à la moyenne. La moyenne de leurs carrés est ~118/5=23.6~.

      $$\sqrt{23.6}\approx4.86$$

      **L'écart type des abscisses est environ ~4.86~.**

6.
   a. Les distances sont ~5~, ~4~, ~2~, ~3~ et ~8~. **La plus grande est ~8~**, celle de la maison E.
   b. L'arrêt est entre A et E, qui sont les deux maisons les plus éloignées. **La plus grande distance est toujours celle de A ou celle de E.** La somme de ces deux distances est ~13~ : l'une des deux vaut donc au moins ~13/2=6.5~. Elles sont toutes les deux égales à ~6.5~ au milieu, à l'abscisse ~(1+14)/2=7.5~. **Le meilleur arrêt est à l'abscisse ~7.5~, et la plus grande distance y est ~6.5~, soit ~650~ m.** Ailleurs, l'une des deux distances dépasse ~6.5~.
   c. **La somme des distances est minimale à la médiane, ~4~. La somme des carrés des distances est minimale à la moyenne, ~6~. La plus grande distance est minimale au milieu de A et E, ~7.5~.** Le meilleur endroit dépend de ce qu'on décide de rendre petit.
