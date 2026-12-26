Pour chaque affirmation, on se demande quel étage elle relie : le signe de ~f'~ donne les variations de ~f~ ; le signe de ~f''~ donne les variations de ~f'~, donc la convexité de ~f~.

1. **Faux.** Un extremum de ~f~ se lit sur un **changement de signe** de ~f'~, pas sur une simple annulation. Contre-exemple : ~f(x)=(x-2)^3~. On a ~f'(x)=3(x-2)^2~, donc ~f'(2)=0~ ; mais ~f'(x)>0~ pour ~x!=2~ : ~f'~ ne change pas de signe, ~f~ est croissante sur $\mathbb{R}$ et n'a pas d'extremum en ~2~ (la courbe a seulement une tangente horizontale en ~2~).

2. **Faux.** « ~f~ décroissante » se lit sur le **signe** de ~f'~ (~f'<=0~), pas sur ses variations. Contre-exemple : ~f(x)=e^(-x)~. On a ~f'(x)=-e^(-x)<0~, donc ~f~ est décroissante sur $\mathbb{R}$ ; mais ~f''(x)=e^(-x)>0~, donc ~f'~ est **croissante** sur $\mathbb{R}$. Piège : confondre les variations de ~f~ et celles de ~f'~.

3. **Faux.** Un point d'inflexion demande que ~f''~ s'annule **en changeant de signe**. Contre-exemple : ~f(x)=(x-1)^4~. On a ~f'(x)=4(x-1)^3~ et ~f''(x)=12(x-1)^2~, donc ~f''(1)=0~ ; mais ~f''(x)>=0~ sur $\mathbb{R}$ : ~f~ est convexe sur $\mathbb{R}$, sa courbe reste au-dessus de sa tangente en ~1~ et ne la traverse pas. Pas de point d'inflexion.

4. **Vrai.** C'est la propriété du cours (admise) : pour une fonction dérivable, ~f~ convexe sur $I$ équivaut à ~f'~ croissante sur $I$. Ici, on lit la convexité de ~f~ sur les variations de ~f'~.

5. **Faux.** Le signe de ~f'~ donne les **variations** de ~f~, pas sa convexité. Contre-exemple : ~f(x)=-e^(-x)~. On a ~f'(x)=e^(-x)>0~ : ~f~ est croissante ; mais ~f''(x)=-e^(-x)<0~ : ~f'~ est décroissante, donc ~f~ est **concave** sur $\mathbb{R}$. Piège : « positive » (signe de ~f'~) n'est pas « croissante » (variations de ~f'~).

6. **Vrai.** Au point d'inflexion d'abscisse ~a~, ~f''~ s'annule en changeant de signe. Donc ~f'~ change de sens de variation en ~a~ : ~f'~ admet un extremum local en ~a~.
