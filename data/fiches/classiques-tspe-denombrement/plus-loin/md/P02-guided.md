Pour compter les éléments d'une réunion d'ensembles, on ajoute leurs nombres d'éléments. Mais un élément qui appartient à plusieurs ensembles est alors compté plusieurs fois. La **formule du crible** corrige ces répétitions.

**Notation.** Le nombre d'éléments d'un ensemble fini ~A~ se note $|A|$. Par exemple, si $A=\{1\,;2\,;3\,;4\}$ et $B=\{3\,;4\,;5\}$, alors $|A|=4$, $|B|=3$, $|A\cap B|=2$ et $|A\cup B|=5$.

```figure
fenetre: -3 ; 3 ; -2.9 ; 2.5
description: Trois disques A, B et C qui se coupent deux à deux et ont une partie commune au centre.
---
cercle(point(-1, 0.6, visible=faux), rayon=1.7, couleur="bleu", epaisseur=2)
cercle(point(1, 0.6, visible=faux), rayon=1.7, couleur="orange", epaisseur=2)
cercle(point(0, -1, visible=faux), rayon=1.7, couleur="noir", epaisseur=2)
texte(-1.8, 1, "A", couleur="bleu")
texte(1.8, 1, "B", couleur="orange")
texte(0, -2, "C", couleur="noir")
```

1. **Deux, puis trois ensembles.** Soit ~A~, ~B~ et ~C~ trois ensembles finis.
   a. Expliquer pourquoi $|A\cup B|=|A|+|B|-|A\cap B|$.
   b. On admet que $(A\cup B)\cap C$ est la réunion de $A\cap C$ et de $B\cap C$ (on peut le voir sur la figure). En appliquant deux fois la formule précédente, montrer que :

      $$\begin{align*} |A\cup B\cup C| &= |A|+|B|+|C| \\ &-|A\cap B|-|A\cap C|-|B\cap C| \\ &+|A\cap B\cap C| \end{align*}$$

   c. Parmi les entiers de ~1~ à $1\,000$, on note ~A~ l'ensemble des multiples de ~2~, ~B~ celui des multiples de ~3~ et ~C~ celui des multiples de ~5~. On admet que les entiers multiples à la fois de ~2~ et de ~3~ sont les multiples de ~6~, et de même avec ~10~, ~15~ et ~30~. Combien d'entiers de ~1~ à $1\,000$ sont multiples de ~2~, de ~3~ ou de ~5~ ? Combien ne sont multiples d'aucun de ces trois nombres ?
2. **Le cas général.** On considère maintenant ~n~ ensembles finis $A_1$, $A_2$, …, $A_n$. La **formule du crible** dit que l'on obtient le nombre d'éléments de leur réunion ainsi : on ajoute les nombres d'éléments des ensembles ; on retranche ceux de toutes les intersections de deux ensembles ; on ajoute ceux de toutes les intersections de trois ensembles ; et ainsi de suite, en alternant les signes, jusqu'à l'intersection des ~n~ ensembles.

   Pour la démontrer, on prend un élément ~x~ de la réunion et on cherche combien de fois il est compté. On note ~r~ le nombre d'ensembles qui contiennent ~x~, avec $r\geqslant1$.

   a. On suppose que ~r=3~. Combien de fois ~x~ est-il compté dans les ensembles seuls ? dans les intersections de deux ensembles ? de trois ensembles ? de quatre ensembles ou plus ? Quel est le bilan ?
   b. Dans le cas général, expliquer pourquoi le bilan est le nombre suivant, où le signe du dernier terme est $+$ si ~r~ est impair et $-$ si ~r~ est pair :

      $$\dbinom{r}{1}-\dbinom{r}{2}+\dbinom{r}{3}-\ldots\pm\dbinom{r}{r}$$

   c. Soit ~S~ un ensemble à ~r~ éléments. On fixe un élément ~s~ de ~S~. À chaque partie ~T~ de ~S~, on associe la partie obtenue en changeant la présence de ~s~ : on enlève ~s~ s'il est dans ~T~, on l'ajoute sinon. Par exemple, si $S=\{s\,;t\}$, la partie $\{t\}$ est associée à $\{s\,;t\}$, et l'ensemble vide à $\{s\}$. Montrer que ~S~ a autant de parties ayant un nombre pair d'éléments que de parties ayant un nombre impair d'éléments.
   d. En déduire que ~x~ est compté exactement une fois, puis conclure.
3. **Des cadeaux pour tous.** On distribue ~5~ cadeaux tous différents à ~3~ enfants, numérotés de ~1~ à ~3~. On veut compter les distributions où chaque enfant reçoit au moins un cadeau.
   a. Combien y a-t-il de distributions en tout, si un enfant peut ne rien recevoir ?
   b. On note $A_i$ l'ensemble des distributions où l'enfant numéro ~i~ ne reçoit rien. Calculer $|A_1|$, $|A_1\cap A_2|$ et $|A_1\cap A_2\cap A_3|$.
   c. À l'aide de la formule du crible, calculer le nombre de distributions où un enfant au moins ne reçoit rien. Conclure.
   d. Reprendre la question avec ~6~ cadeaux différents et ~4~ enfants.
4. **Voir les six faces.** On lance ~10~ fois un dé équilibré à six faces. On cherche la probabilité que chacune des six faces sorte au moins une fois.
   a. Décrire l'univers et donner le nombre d'issues.
   b. On choisit ~k~ faces, avec $1\leqslant k\leqslant6$. Combien d'issues ne contiennent aucune de ces ~k~ faces ?
   c. En déduire que le nombre d'issues où les six faces apparaissent est :

      $$\begin{align*} &6^{10}-6\times5^{10}+15\times4^{10} \\ &-20\times3^{10}+15\times2^{10}-6 \end{align*}$$

      Calculer la probabilité cherchée. On donnera une valeur approchée à ~0.001~ près.
5. **Combien de lancers ?** On lance maintenant le dé ~m~ fois. On cherche le plus petit entier ~m~ pour lequel on a plus d'une chance sur deux de voir les six faces.
   a. En Python, `comb(6, k)` renvoie $\dbinom{6}{k}$. Compléter le programme.

      ```python
      from math import comb

      def proba(m):
          total = 0
          for k in range(0, 7):
              signe = (-1) ** k
              nombre = ............
              total = total + signe * nombre
          return total / 6 ** m

      m = 6
      while proba(m) <= 0.5:
          m = ......
      print(m, proba(m))
      ```

   b. Exécuter le programme et conclure.
