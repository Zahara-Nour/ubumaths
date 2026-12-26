Les deux lignes ne disent pas la même chose : je lis le **signe** de ~f'~, j'obtiens les **variations** de ~f~ (et ses extremums) ; je lis le **signe** de ~f''~, j'obtiens la **convexité** de ~f~ (et ses points d'inflexion). Dans les deux cas, ce qui compte n'est pas qu'une ligne s'annule, mais qu'elle **change de signe**.

1.

   | | ~x=0~ | ~x=3~ | ~x=5~ |
   | --- | --- | --- | --- |
   | ~f'~ s'annule ? | oui | non | oui |
   | ~f'~ change de signe ? | oui | non | non |
   | extremum local de ~f~ ? | **oui** | **non** | **non** |
   | ~f''~ s'annule ? | oui | oui | oui |
   | ~f''~ change de signe ? | non | oui | oui |
   | point d'inflexion ? | **non** | **oui** | **oui** |

   Je lis la ligne de ~f'~ autour de chaque valeur, j'obtiens les extremums de ~f~ ; je lis la ligne de ~f''~, j'obtiens les points d'inflexion. En ~0~ : ~f'~ passe de $-$ à $+$, ~f''~ reste $+$. En ~3~ : ~f'~ reste $+$, ~f''~ passe de $+$ à $-$. En ~5~ : ~f'~ reste $+$, ~f''~ passe de $-$ à $+$.

2. Je lis le **signe** de ~f'~, j'obtiens les **variations** de ~f~ : ~f'(x)<0~ sur $]-1\,;0[$, donc ~f~ est décroissante sur $[-1\,;0]$ ; ~f'(x)>=0~ sur $[0\,;6]$ (elle ne s'annule qu'en ~0~ et en ~5~), donc ~f~ est croissante sur $[0\,;6]$. ~f'~ ne change de signe qu'en ~0~, de $-$ à $+$ : sur $]-1\,;6[$, ~f~ admet **un seul extremum local, un minimum en ~0~**.

   Je lis le **signe** de ~f''~, j'obtiens la **convexité** de ~f~ : ~f~ est convexe sur $[-1\,;3]$, concave sur $[3\,;5]$, convexe sur $[5\,;6]$. ~f''~ change de signe en ~3~ et en ~5~ : la courbe de ~f~ a **deux points d'inflexion, d'abscisses ~3~ et ~5~**.

   > [!attention] **Un zéro ne suffit pas : il faut un changement de signe.** Un extremum de ~f~, c'est un changement de signe de ~f'~ ; un point d'inflexion, c'est un changement de signe de ~f''~.

   En ~0~, on a à la fois ~f'(0)=0~ et ~f''(0)=0~, et pourtant c'est un **minimum** et **pas** un point d'inflexion : ~f'~ change de signe, ~f''~ non.

3.
   a. ~f'(5)=0~, mais ~f'~ est positive juste avant ~5~ et juste après : elle **ne change pas de signe**. ~f~ est croissante sur $[3\,;5]$ et sur $[5\,;6]$, donc croissante sur $[3\,;6]$ : **pas d'extremum en ~5~**. Piège : un zéro de ~f'~ ne suffit pas.
   b. ~f''(0)=0~, mais ~f''~ est positive juste avant ~0~ et juste après : elle **ne change pas de signe**. ~f~ est convexe sur $[-1\,;0]$ et sur $[0\,;3]$, donc convexe sur $[-1\,;3]$ : **pas de point d'inflexion en ~0~** (c'est même un minimum de ~f~). Piège : un zéro de ~f''~ ne suffit pas.

4. ~f'(5)=0~ : la tangente au point d'abscisse ~5~ est **horizontale**. Et ~f''~ change de signe en ~5~ : c'est un point d'inflexion, la courbe **traverse** sa tangente horizontale. C'est un **point d'inflexion à tangente horizontale** : la courbe monte, s'aplatit en ~5~, puis remonte, sans extremum.

Pour information, une fonction qui convient est ~f(x)=x^6/6-2x^5+(25x^4)/4~, avec ~f'(x)=x^3(x-5)^2~ et ~f''(x)=5x^2(x-3)(x-5)~.
