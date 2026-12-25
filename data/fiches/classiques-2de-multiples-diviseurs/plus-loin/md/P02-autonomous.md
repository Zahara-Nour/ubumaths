On peut trouver de tête le jour de la semaine d'une date, sans calendrier. L'idée : les jours de la semaine reviennent tous les ~7~ jours, donc seuls comptent les restes dans la division par ~7~.

**Un outil nouveau : la congruence.** Deux entiers ~a~ et ~b~ sont **congrus modulo ~7~** quand ~a-b~ est un multiple de ~7~. On écrit $a\equiv b\ [7]$. *Exemples.* $33\equiv5\ [7]$, car $33-5=28=4\times7$. De même $6\equiv-1\ [7]$, car ~6-(-1)=7~. Tout entier naturel est congru à son reste dans la division euclidienne par ~7~ : si ~a=7q+r~, alors ~a-r=7q~. Enfin, si $a\equiv b\ [7]$ et $b\equiv c\ [7]$, alors $a\equiv c\ [7]$, car ~a-c=(a-b)+(b-c)~ est la somme de deux multiples de ~7~.

**Le calendrier.** Une année est **bissextile** (elle a un 29 février) si elle est multiple de ~4~, sauf les multiples de ~100~ qui ne sont pas multiples de ~400~ : 2000 est bissextile, 2100 ne l'est pas. Le 1er janvier 2000 était un samedi. On donne un code à chaque jour :

| Code | $0$ | $1$ | $2$ | $3$ |
| --- | --- | --- | --- | --- |
| Jour | samedi | dimanche | lundi | mardi |

| Code | $4$ | $5$ | $6$ |
| --- | --- | --- | --- |
| Jour | mercredi | jeudi | vendredi |

Le **décalage** ~m~ d'un mois est le reste, dans la division par ~7~, du nombre de jours entre le 1er janvier et le 1er de ce mois, dans une année non bissextile. *Exemple.* Janvier a ~31~ jours et $31\equiv3\ [7]$, donc le décalage de février est ~3~.

1. On suppose que $a\equiv b\ [7]$ et $c\equiv d\ [7]$. Démontrer que $a+c\equiv b+d\ [7]$. Calculer ensuite les décalages des douze mois. On rappelle qu'avril, juin, septembre et novembre ont ~30~ jours.
2. **La méthode, de 2000 à 2099.** On cherche le jour numéro ~j~ d'un mois de décalage ~m~, dans l'année ~2000+n~. Soit ~q~ le quotient de la division euclidienne de ~n~ par ~4~. On calcule ~C=j+m+n+q~, et on retire ~1~ si l'année est bissextile et le mois janvier ou février. Le code du jour est le reste de ~C~ dans la division par ~7~. *Exemple.* Pour le 1er janvier 2000 : ~C=1+0+0+0-1=0~, c'est un samedi.

   Justifier cette méthode. On pourra d'abord compter les 29 février entre le 1er janvier 2000 et le 1er janvier de l'année ~2000+n~.
3. Quel jour de la semaine est le 25 décembre 2026 ? Trouver aussi le jour de la semaine de sa propre date de naissance (ou d'une autre date depuis 2000).
4. Démontrer que chaque année, de 2000 à 2099, a au moins un vendredi 13. Combien peut-elle en avoir au maximum ?
