Dans chaque question, tout l'art est de bien choisir les tiroirs : il doit y en avoir moins que d'objets.

1.
   a. Supposons que chaque tiroir contienne au plus ~1~ objet. Alors les ~n~ tiroirs contiennent en tout au plus ~n~ objets. Or on a rangé plus de ~n~ objets : c'est contradictoire. **Donc au moins un tiroir contient au moins ~2~ objets.**
   b. Supposons que chaque tiroir contienne au plus ~k~ objets. Alors les ~n~ tiroirs contiennent en tout au plus ~kn~ objets. Or on en a rangé plus de ~kn~ : c'est contradictoire. **Donc au moins un tiroir contient au moins ~k+1~ objets.**
   c. Les objets sont les habitants. Les tiroirs sont les nombres de cheveux possibles, de ~0~ à $200\,000$ : il y en a $200\,001$. On calcule $9\times200\,001=1\,800\,009$. Paris a plus de deux millions d'habitants, donc plus de $1\,800\,009$. D'après la forme générale avec ~k=9~, un tiroir contient au moins ~10~ habitants. **Au moins ~10~ habitants ont exactement le même nombre de cheveux.**

2.
   a. Une personne peut serrer la main de ~0~ à ~n-1~ autres personnes : **les valeurs possibles sont les ~n~ entiers de ~0~ à ~n-1~**.
   b. **Non.** Celle qui a serré la main de toutes les autres a serré, en particulier, la main de celle qui n'en a serré aucune : c'est contradictoire. Les valeurs ~0~ et ~n-1~ ne peuvent donc pas apparaître ensemble.
   c. Les objets sont les ~n~ personnes, les tiroirs sont les nombres de mains serrées. D'après la question 2) b), une au moins des valeurs ~0~ et ~n-1~ n'apparaît pas : il reste au plus ~n-1~ tiroirs. Il y a plus de personnes que de tiroirs. **Donc deux personnes au moins ont serré le même nombre de mains.**

3.
   a. On partage le carré en ~4~ carrés de côté $\dfrac{1}{2}$, bords compris. Chaque point est dans au moins un de ces petits carrés ; s'il est sur un bord commun, on choisit l'un d'eux. Les objets sont les ~5~ points, les tiroirs sont les ~4~ petits carrés : deux points au moins sont dans le même petit carré.

      ```figure
      fenetre: -0.4 ; 4.4 ; -0.4 ; 4.4
      taille: petite
      description: Un carré partagé en 4 carrés égaux par des tirets, avec 5 points. Deux des points, reliés par un segment orange, sont dans le même petit carré, en bas à droite.
      ---
      segment(point(0, 0, visible=faux), point(4, 0, visible=faux), couleur="noir", epaisseur=2)
      segment(point(4, 0, visible=faux), point(4, 4, visible=faux), couleur="noir", epaisseur=2)
      segment(point(4, 4, visible=faux), point(0, 4, visible=faux), couleur="noir", epaisseur=2)
      segment(point(0, 4, visible=faux), point(0, 0, visible=faux), couleur="noir", epaisseur=2)
      segment(point(2, 0, visible=faux), point(2, 4, visible=faux), couleur="noir", trait="tirets")
      segment(point(0, 2, visible=faux), point(4, 2, visible=faux), couleur="noir", trait="tirets")
      segment(point(2.5, 1.4, visible=faux), point(3.4, 0.6, visible=faux), couleur="orange", epaisseur=2)
      P1 = point(0.7, 3.3, etiquette="aucune", couleur="bleu")
      P2 = point(3.1, 3.4, etiquette="aucune", couleur="bleu")
      P3 = point(0.9, 0.9, etiquette="aucune", couleur="bleu")
      P4 = point(2.5, 1.4, etiquette="aucune", couleur="bleu")
      P5 = point(3.4, 0.6, etiquette="aucune", couleur="bleu")
      ```

      Dans un petit carré, les abscisses de deux points diffèrent d'au plus $\dfrac{1}{2}$, et leurs ordonnées aussi. D'après le théorème de Pythagore, leur distance ~d~ vérifie :

      $$d^2\leqslant\left(\dfrac{1}{2}\right)^2+\left(\dfrac{1}{2}\right)^2=\dfrac{1}{2}$$

      Donc $d\leqslant\sqrt{\dfrac{1}{2}}=\dfrac{\sqrt{2}}{2}$. **Deux points sont bien à une distance inférieure ou égale à $\dfrac{\sqrt{2}}{2}$.**
   b. On place les ~4~ points aux sommets du carré. Leurs distances deux à deux sont ~1~ (les côtés) et $\sqrt{2}$ (les diagonales). Elles sont toutes supérieures à $\dfrac{\sqrt{2}}{2}\approx0.707$. **Quatre points ne suffisent pas.**

4.
   a. On divise l'entier par ~2~ tant qu'il est pair. Il diminue à chaque fois, donc on s'arrête au bout de ~a~ divisions, sur un nombre impair ~m~ : l'entier est égal à $2^a\times m$. Par exemple, $88=2^3\times11$. Le nombre ~m~ est un entier impair entre ~1~ et ~99~ : **il y a ~50~ valeurs possibles**.
   b. Les objets sont les ~51~ nombres choisis, les tiroirs sont les ~50~ valeurs de ~m~. Deux nombres au moins ont donc la même valeur de ~m~. On les écrit $2^a\times m$ et $2^c\times m$, avec ~a<c~, car ils sont différents. Alors :

      $$2^c\times m=2^{c-a}\times\left(2^a\times m\right)$$

      Le nombre $2^{c-a}$ est un entier. **Le plus petit des deux nombres divise donc l'autre.**
   c. **Les entiers de ~51~ à ~100~ conviennent.** Il y en a ~50~. Un multiple de l'un d'eux, autre que lui-même, vaut au moins son double, donc au moins ~102~ : il n'est pas dans la liste.

5.
   a. Un ensemble à ~10~ éléments a $2^{10}=1\,024$ parties. On retire la partie vide : **il y a $1\,023$ parties non vides**. Une partie non vide contient au moins un entier supérieur ou égal à ~1~, donc sa somme est au moins ~1~. La plus grande somme possible est celle des ~10~ plus grands entiers :

      $$91+92+\ldots+100=10\times\dfrac{91+100}{2}=955$$

      **Les sommes sont donc comprises entre ~1~ et ~955~.**
   b. Les objets sont les $1\,023$ parties non vides, les tiroirs sont les ~955~ sommes possibles. Il y a plus d'objets que de tiroirs : **deux parties différentes ~A~ et ~B~ ont la même somme**.

      On retire de ~A~ et de ~B~ leurs éléments communs. On retire la même quantité aux deux sommes : elles restent égales. Les deux parties obtenues n'ont plus d'élément commun. Si l'une était vide, sa somme serait nulle, donc l'autre aussi aurait une somme nulle, et serait vide. On aurait alors ~A=B~, ce qui est faux. **On obtient donc deux parties non vides, sans élément commun, de même somme.**
   c. Le nombre `x` rejoint la partie quand le chiffre correspondant est ~1~. On calcule ensuite la somme, et on range la partie si cette somme est nouvelle :

      ```python
      def meme_somme(nombres):
          vus = [[]] * 956
          for code in range(1, 1024):
              partie = []
              reste = code
              for x in nombres:
                  if reste % 2 == 1:
                      partie.append(x)
                  reste = reste // 2
              s = sum(partie)
              if vus[s] != []:
                  return vus[s], partie
              vus[s] = partie

      liste = [19, 36, 49, 60, 74,
               86, 88, 89, 92, 93]
      print(meme_somme(liste))
      ```

      Le programme affiche `([86, 88], [36, 49, 89])`. **En effet, $86+88=174$ et $36+49+89=174$.** Ces deux parties n'ont pas d'élément commun.

6.
   a. **Les restes possibles sont les ~n~ entiers de ~0~ à ~n-1~.**
   b. On distingue deux cas.

      **Premier cas : l'une des sommes $S_j$ a pour reste ~0~.** Alors $u_1+u_2+\ldots+u_j$ est un multiple de ~n~ : les ~j~ premiers nombres conviennent.

      **Second cas : aucun reste n'est nul.** Les objets sont les ~n~ sommes $S_1$, …, $S_n$, les tiroirs sont les ~n-1~ restes possibles, de ~1~ à ~n-1~. Deux sommes $S_i$ et $S_j$, avec ~i<j~, ont donc le même reste. Leur différence est un multiple de ~n~ :

      $$S_j-S_i=u_{i+1}+u_{i+2}+\ldots+u_j$$

      C'est la somme de nombres consécutifs de la ligne. **Dans tous les cas, on a trouvé des nombres consécutifs dont la somme est un multiple de ~n~.**

      *Exemple.* Pour ~n=5~ et la ligne 3, 1, 4, 1, 7, les sommes sont 3, 4, 8, 9, 16. Les restes de $S_1=3$ et de $S_3=8$ sont égaux à ~3~, et $S_3-S_1=1+4=5$ est bien un multiple de ~5~.
