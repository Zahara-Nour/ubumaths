On peut trouver de tête le jour de la semaine d'une date, sans calendrier. L'idée : les jours de la semaine reviennent tous les ~7~ jours, donc seuls comptent les restes dans la division par ~7~.

**Un outil nouveau : la congruence.** Deux entiers ~a~ et ~b~ sont **congrus modulo ~7~** quand ~a-b~ est un multiple de ~7~. On écrit $a\equiv b\ [7]$. *Exemples.* $33\equiv5\ [7]$, car $33-5=28=4\times7$. De même $6\equiv-1\ [7]$, car ~6-(-1)=7~. Tout entier naturel est congru à son reste dans la division euclidienne par ~7~ : si ~a=7q+r~, alors ~a-r=7q~.

1. Calculer avec des congruences.
   a. Donner le reste de la division euclidienne par ~7~ de ~28~, ~30~, ~31~, ~365~ et ~366~. Écrire les congruences obtenues.
   b. On suppose que $a\equiv b\ [7]$ et $c\equiv d\ [7]$. Démontrer que $a+c\equiv b+d\ [7]$.
   c. On suppose que $a\equiv b\ [7]$ et $b\equiv c\ [7]$. Démontrer que $a\equiv c\ [7]$.
2. Les décalages des mois. Le **décalage** ~m~ d'un mois est le reste, dans la division par ~7~, du nombre de jours entre le 1er janvier et le 1er de ce mois. On se place dans une année non bissextile : février a ~28~ jours.
   a. Expliquer pourquoi le décalage de février et celui de mars sont égaux.
   b. Compléter les deux tableaux, en ajoutant à chaque fois la durée du mois précédent. On rappelle qu'avril, juin, septembre et novembre ont ~30~ jours.

      | Mois | janv. | fév. | mars | avril | mai | juin |
      | --- | --- | --- | --- | --- | --- | --- |
      | $m$ | $0$ | $\ldots$ | $\ldots$ | $\ldots$ | $\ldots$ | $\ldots$ |

      | Mois | juil. | août | sept. | oct. | nov. | déc. |
      | --- | --- | --- | --- | --- | --- | --- |
      | $m$ | $\ldots$ | $\ldots$ | $\ldots$ | $\ldots$ | $\ldots$ | $\ldots$ |

3. Une méthode pour les années 2000 à 2099. On donne un code à chaque jour :

   | Code | $0$ | $1$ | $2$ | $3$ |
   | --- | --- | --- | --- | --- |
   | Jour | samedi | dimanche | lundi | mardi |

   | Code | $4$ | $5$ | $6$ |
   | --- | --- | --- | --- |
   | Jour | mercredi | jeudi | vendredi |

   Le 1er janvier 2000 était un samedi. Une année est **bissextile** (elle a un 29 février) si elle est multiple de ~4~, sauf les multiples de ~100~ qui ne sont pas multiples de ~400~ : 2000 est bissextile, 2100 ne l'est pas.

   **La méthode.** On cherche le jour numéro ~j~ d'un mois de décalage ~m~, dans l'année ~2000+n~. Soit ~q~ le quotient de la division euclidienne de ~n~ par ~4~. On calcule ~C=j+m+n+q~, et on retire ~1~ si l'année est bissextile et le mois janvier ou février. Le code du jour est le reste de ~C~ dans la division par ~7~. *Exemple.* Pour le 1er janvier 2000 : ~C=1+0+0+0-1=0~, c'est un samedi.

   a. Combien de 29 février y a-t-il entre le 1er janvier 2000 et le 1er janvier 2011 ? Et jusqu'au 1er janvier 2012 ? Dans le cas général, montrer qu'entre le 1er janvier 2000 et le 1er janvier de l'année ~2000+n~, il y en a ~q~ si l'année ~2000+n~ est bissextile, et ~q+1~ sinon.
   b. En déduire que le code du 1er janvier de l'année ~2000+n~ est congru à ~n+q~ si l'année est bissextile, et à ~n+q+1~ sinon.
   c. Justifier la méthode. On distinguera trois cas : année non bissextile ; année bissextile, en janvier ou février ; année bissextile, à partir de mars.
4. Quelques dates.
   a. Quel jour de la semaine était le 14 juillet 2011 ? le 29 février 2012 ? le 25 décembre 2026 ?
   b. Trouver le jour de la semaine de sa propre date de naissance.
5. Les années 1901 à 1999.
   a. Expliquer pourquoi il s'écoule $36\,525$ jours entre une date de l'une de ces années et la même date cent ans plus tard.
   b. En déduire la règle : on applique la méthode avec les deux derniers chiffres de l'année, puis on ajoute ~1~.
   c. Quel jour de la semaine était le 12 juillet 1998 ?
6. Les vendredis 13. On choisit une année de 1901 à 2099.
   a. L'année n'est pas bissextile. Montrer que le code du 13 d'un mois est congru à ~K+m~, où ~K~ est le même nombre pour tous les mois. En déduire qu'il y a au moins un vendredi 13 dans l'année.
   b. L'année est bissextile. Montrer que la conclusion est la même.
   c. Combien peut-il y avoir de vendredis 13 au maximum dans une année ? Combien y en a-t-il en 2026, et quels mois ?
   d. Dans ~400~ années de suite, il y a exactement ~97~ années bissextiles. Montrer que le calendrier se répète tous les ~400~ ans.
