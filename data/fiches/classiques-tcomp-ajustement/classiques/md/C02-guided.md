En 1929, l'astronome Edwin Hubble publie la distance ~d~ et la vitesse ~v~ de ~24~ « nébuleuses », qui sont des galaxies. La distance est en mégaparsecs (Mpc) : ~1~ Mpc vaut $3.09\times10^{19}$ km, soit environ ~3.26~ millions d'années-lumière. La vitesse est en km/s : elle est positive si la galaxie s'éloigne de nous, négative si elle s'approche.

Voici ses mesures. La calculatrice donne les droites des moindres carrés et les coefficients de corrélation ~r~.

| $d$ | $v$ | $d$ | $v$ | $d$ | $v$ |
| --- | --- | --- | --- | --- | --- |
| $0.032$ | $170$ | $0.5$ | $270$ | $1.1$ | $450$ |
| $0.034$ | $290$ | $0.63$ | $200$ | $1.1$ | $500$ |
| $0.214$ | $-130$ | $0.8$ | $300$ | $1.4$ | $500$ |
| $0.263$ | $-70$ | $0.9$ | $-30$ | $1.7$ | $960$ |
| $0.275$ | $-185$ | $0.9$ | $650$ | $2$ | $500$ |
| $0.275$ | $-220$ | $0.9$ | $150$ | $2$ | $850$ |
| $0.45$ | $200$ | $0.9$ | $500$ | $2$ | $800$ |
| $0.5$ | $290$ | $1$ | $920$ | $2$ | $1\,090$ |

```nuage
titre: Les 24 galaxies de Hubble
nom x: d (Mpc)
nom y: v (km/s)
x: 0.032 ; 0.034 ; 0.214 ; 0.263 ; 0.275 ; 0.275 ; 0.45 ; 0.5 ; 0.5 ; 0.63 ; 0.8 ; 0.9 ; 0.9 ; 0.9 ; 0.9 ; 1 ; 1.1 ; 1.1 ; 1.4 ; 1.7 ; 2 ; 2 ; 2 ; 2
y: 170 ; 290 ; -130 ; -70 ; -185 ; -220 ; 200 ; 290 ; 270 ; 200 ; 300 ; -30 ; 650 ; 150 ; 500 ; 920 ; 450 ; 500 ; 500 ; 960 ; 500 ; 850 ; 800 ; 1090
description: 24 points dispersés.
```

1. Lire les données.
   a. Décrire le nuage. Combien de galaxies s'approchent de nous ? Sont-elles proches ou lointaines ?
   b. Calculer les coordonnées du point moyen (~d~ au millième, ~v~ à l'unité).
2. La droite des moindres carrés.
   a. À la calculatrice, déterminer l'équation de la droite des moindres carrés de ~v~ en ~d~ (coefficients au dixième), puis ~r~ au millième.
   b. Estimer la vitesse d'une galaxie située à ~1.5~ Mpc. Est-ce une interpolation ou une extrapolation ?
   c. Quelle vitesse cette droite donne-t-elle pour ~d=0~ ? Pourquoi est-ce gênant ?
3. Une droite qui passe par l'origine. On cherche le nombre ~H~ tel que la droite $v=Hd$ passe au plus près des points. On note $(d_1\,;v_1)$, …, $(d_{24}\,;v_{24})$ les points et on pose :

   $$S(H)=(v_1-Hd_1)^2+\ldots+(v_{24}-Hd_{24})^2$$

   Un tableur donne $d_1^2+\ldots+d_{24}^2\approx29.518$, puis $d_1\times v_1+\ldots+d_{24}\times v_{24}\approx12\,513.7$, et $v_1^2+\ldots+v_{24}^2=6\,511\,425$.
   a. Développer les carrés, puis montrer que :

      $$S(H)\approx29.518H^2-25\,027.4H+6\,511\,425$$

   b. Pour quelle valeur de ~H~, arrondie à l'unité, $S(H)$ est-elle minimale ?
4. L'âge de l'Univers. On suppose que chaque galaxie s'éloigne de nous depuis le début de l'Univers, à vitesse constante, selon la loi $v=Hd$.
   a. Montrer que la durée $\dfrac{d}{v}$ de ce voyage est la même pour toutes les galaxies.
   b. Une année compte environ $3.16\times10^7$ secondes. Montrer que cette durée est d'environ $\dfrac{9.78\times10^{11}}{H}$ années.
   c. Hubble tient compte aussi du mouvement du Soleil et retient environ ~H=500~. Calculer la durée pour ~H=424~, puis pour ~H=500~. La Terre a ~4.5~ milliards d'années : que remarque-t-on ?
5. D'où vient l'erreur ? On multiplie toutes les distances par un même nombre ~k>0~, sans changer les vitesses. On admet que ~r~ ne change pas : le nuage est seulement étiré dans le sens horizontal.
   a. Le ~H~ de la question 3) b) est le quotient de deux des sommes données. Que devient chacune de ces sommes ? Que devient ~H~ ?
   b. Aujourd'hui, on mesure ~H~ proche de ~70~. Par combien, environ, faut-il multiplier les distances de Hubble pour passer de ~500~ à ~70~ ? Le coefficient ~r~ pouvait-il révéler cette erreur ?
   c. Calculer la durée de la question 4) b) avec ~H=70~. La comparer avec l'âge retenu aujourd'hui, ~13.8~ milliards d'années. Quelle hypothèse invite à rester prudent ?
