Dans chaque question, tout l'art est de bien choisir les tiroirs : il doit y en avoir moins que d'objets.

1. **Le principe.** Supposons que chaque tiroir contienne au plus ~1~ objet. Alors les ~n~ tiroirs contiennent en tout au plus ~n~ objets. Or on en a rangé plus de ~n~ : c'est contradictoire. **Donc au moins un tiroir contient au moins ~2~ objets.**

   **Les poignées de main.** On note ~p~ le nombre de personnes, avec $p\geqslant2$. Chacune a serré la main de ~0~ à ~p-1~ autres personnes : cela fait ~p~ valeurs possibles, autant que de personnes. Mais les valeurs ~0~ et ~p-1~ ne peuvent pas apparaître ensemble : une personne qui a serré la main de toutes les autres a serré la main de celle qui n'en aurait serré aucune, ce qui est contradictoire.

   Les objets sont les ~p~ personnes, les tiroirs sont les nombres de mains serrées, et il y a au plus ~p-1~ tiroirs utiles. **Donc deux personnes au moins ont serré le même nombre de mains.**

2.
   a. On divise un entier par ~2~ tant qu'il est pair. Il diminue à chaque fois, donc on finit par obtenir un nombre impair ~m~ : l'entier s'écrit $2^a\times m$. Pour un entier entre ~1~ et ~100~, ~m~ est l'un des ~50~ nombres impairs de ~1~ à ~99~.

      Les objets sont les ~51~ nombres choisis, les tiroirs sont les ~50~ valeurs de ~m~. Deux nombres au moins ont donc la même valeur de ~m~. On les écrit $2^a\times m$ et $2^c\times m$, avec ~a<c~, car ils sont différents. Alors :

      $$2^c\times m=2^{c-a}\times\left(2^a\times m\right)$$

      Le nombre $2^{c-a}$ est un entier. **Le plus petit des deux nombres divise donc l'autre.**
   b. **Non.** Choisissons les ~50~ entiers de ~51~ à ~100~. Un multiple de l'un d'eux, autre que lui-même, vaut au moins son double, donc au moins ~102~ : il n'est pas dans la liste. Aucun de ces nombres n'en divise un autre.

3. Les objets sont les groupes non vides, c'est-à-dire les parties non vides de l'ensemble des ~10~ nombres : il y en a $2^{10}-1=1\,023$.

   Les tiroirs sont les sommes possibles. Une somme est au moins ~1~, et au plus la somme des ~10~ plus grands entiers :

   $$91+92+\ldots+100=10\times\dfrac{91+100}{2}=955$$

   Il y a au plus ~955~ sommes pour $1\,023$ groupes. D'après le principe des tiroirs, deux groupes différents ~A~ et ~B~ ont la même somme.

   On retire de ~A~ et de ~B~ leurs éléments communs. On retire la même quantité aux deux sommes : elles restent égales. Les deux groupes obtenus n'ont plus d'élément commun. Si l'un était vide, sa somme serait nulle, donc l'autre aussi aurait une somme nulle, et serait vide. On aurait alors ~A=B~, ce qui est faux.

   **On a donc trouvé deux groupes non vides, sans élément commun, de même somme.** Le principe dit que ces groupes existent, mais pas comment les trouver.
