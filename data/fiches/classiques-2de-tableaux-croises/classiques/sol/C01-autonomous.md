L'idée : une fréquence dépend de la population dans laquelle on la calcule. « Parmi les personnes de 1re classe » et « parmi les rescapés » donnent deux nombres différents.

1. On calcule ~62.5~ % de ~325~ : ~0.625*325=203.125~. Le nombre de rescapés de 1re classe est un entier. On vérifie les entiers voisins :

   $$\begin{align*} \dfrac{202}{325} &\approx 0.622 \\ \dfrac{203}{325} &\approx 0.625 \\ \dfrac{204}{325} &\approx 0.628 \end{align*}$$

   Seul ~203~ convient. Le reste s'obtient par des soustractions, par exemple ~325-203=122~ morts en 1re classe et ~706-528=178~ rescapés en 3e classe. Pour l'équipage :

   $$\begin{align*} 711-203-118-178 &= 212 \\ 2\,201-325-285-706 &= 885 \\ 885-212 &= 673 \end{align*}$$

   | | Rescapés | Morts | Total |
   | --- | --- | --- | --- |
   | 1re classe | $203$ | $122$ | $325$ |
   | 2e classe | $118$ | $167$ | $285$ |
   | 3e classe | $178$ | $528$ | $706$ |
   | Équipage | $212$ | $673$ | $885$ |
   | Total | $711$ | $1\,490$ | $2\,201$ |

2. On calcule les fréquences dans les deux sens : en divisant par le total de la catégorie, puis par le nombre de rescapés.

   | | Rescapés parmi la catégorie | Part parmi les rescapés |
   | --- | --- | --- |
   | 1re classe | ~62.5~ % | ~28.6~ % |
   | 2e classe | ~41.4~ % | ~16.6~ % |
   | 3e classe | ~25.2~ % | ~25.0~ % |
   | Équipage | ~24.0~ % | ~29.8~ % |

   a. $\dfrac{203}{711}\approx0.286$ : le nombre ~28.6~ % est calculé parmi les **rescapés**. Parmi les personnes de 1re classe, la fréquence des rescapés est $\dfrac{203}{325}\approx0.625$. **Phrase juste : « ~28.6~ % des rescapés étaient en 1re classe », ou « ~62.5~ % des personnes de 1re classe ont survécu ».**
   b. ~212~ est bien le plus grand effectif de rescapés. Mais $\dfrac{212}{885}\approx0.240$ : parmi les membres de l'équipage, la fréquence des rescapés est la **plus petite** des quatre. Elle est même inférieure à la fréquence marginale, $\dfrac{711}{2\,201}\approx0.323$. L'équipage est la catégorie la plus nombreuse : $\dfrac{885}{2\,201}\approx0.402$, soit environ ~40.2~ % des personnes à bord. **Phrase juste : « L'équipage compte le plus de rescapés, mais c'est la catégorie où la fréquence des rescapés est la plus petite. »**

3.
   a. On additionne : ~141+93+90+20=344~ femmes rescapées, sur ~145+106+196+23=470~. Il reste ~711-344=367~ hommes rescapés, sur $2\,201-470=1\,731$. Or $\dfrac{344}{470}\approx0.732$ et $\dfrac{367}{1\,731}\approx0.212$. **La fréquence des rescapés est environ ~73.2~ % parmi les femmes et ~21.2~ % parmi les hommes.**

      Pour chaque catégorie, on obtient les effectifs des hommes par soustraction. Par exemple, en 1re classe : ~203-141=62~ rescapés, sur ~325-145=180~.

      | Hommes | Rescapés | Total |
      | --- | --- | --- |
      | 1re classe | $62$ | $180$ |
      | 2e classe | $25$ | $179$ |
      | 3e classe | $88$ | $510$ |
      | Équipage | $192$ | $862$ |

      On en déduit les fréquences.

      | Fréquence des rescapés | parmi les femmes | parmi les hommes |
      | --- | --- | --- |
      | 1re classe | ~97.2~ % | ~34.4~ % |
      | 2e classe | ~87.7~ % | ~14.0~ % |
      | 3e classe | ~45.9~ % | ~17.3~ % |
      | Équipage | ~87.0~ % | ~22.3~ % |

      Parmi les femmes comme parmi les hommes, la 1re classe reste devant. **À sexe égal, il reste des différences entre les catégories : le sexe n'explique pas tout.** Le tableau, lui, ne dit pas pourquoi.

   b. Au total, la fréquence des rescapés est un peu plus grande en 3e classe (~25.2~ %) que dans l'équipage (~24.0~ %). Pourtant, l'équipage est devant parmi les femmes (~87.0~ % contre ~45.9~ %), et aussi parmi les hommes (~22.3~ % contre ~17.3~ %). **L'ordre s'inverse quand on sépare les femmes et les hommes.**

      On calcule la part des femmes dans chaque catégorie : $\dfrac{196}{706}\approx0.278$ en 3e classe et $\dfrac{23}{885}\approx0.026$ dans l'équipage. **Les femmes sont environ ~27.8~ % de la 3e classe, mais seulement ~2.6~ % de l'équipage.** Or elles ont bien plus souvent survécu que les hommes. Elles font donc monter la fréquence totale de la 3e classe, et presque pas celle de l'équipage.

4. Voici le programme complet.

   ```python
   classe = [1, 3, 3, 2, 1, 3,
             2, 3, 1, 2, 3, 3]
   survie = ["oui", "non", "non", "non",
             "oui", "oui", "oui", "non",
             "non", "non", "non", "oui"]

   def effectif(c, s):
       n = 0
       for i in range(12):
           if classe[i] == c and survie[i] == s:
               n = n + 1
       return n

   def frequence(c):
       oui = effectif(c, "oui")
       non = effectif(c, "non")
       return oui / (oui + non)
   ```

   a. La personne de rang `i` compte si sa classe est `c` **et** si sa survie est `s`. Pour la fréquence, la population est la classe `c` : elle compte `oui + non` personnes.
   b. On appelle `effectif` pour chaque classe, avec `"oui"` puis avec `"non"`.

      | | oui | non | Total |
      | --- | --- | --- | --- |
      | classe 1 | $2$ | $1$ | $3$ |
      | classe 2 | $1$ | $2$ | $3$ |
      | classe 3 | $2$ | $4$ | $6$ |
      | Total | $5$ | $7$ | $12$ |

      **La fréquence des rescapés est $\dfrac{2}{3}$ parmi les personnes de la classe 1, et $\dfrac{1}{3}$ parmi celles de la classe 2 comme parmi celles de la classe 3.**

      Il y a ~3~ personnes en classe 1 et ~5~ rescapés, mais ~2~ personnes sont dans les deux groupes. **Il y a donc ~3+5-2=6~ personnes en 1re classe ou rescapées.** C'est ce que compte `effectif(1, "oui")` si l'on remplace `and` par `or`.
