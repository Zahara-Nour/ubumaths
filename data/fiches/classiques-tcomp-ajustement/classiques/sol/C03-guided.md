Si le nombre d'apparitions est inversement proportionnel au rang, les logarithmes doivent donner une droite de pente ~-1~. Il suffit alors de regarder si les points sont alignés.

1.
   a. On obtient :

      | $x$ | $y$ | $x\times y$ |
      | --- | --- | --- |
      | $10$ | $1\,822$ | $18\,220$ |
      | $20$ | $1\,104$ | $22\,080$ |
      | $50$ | $445$ | $22\,250$ |
      | $100$ | $178$ | $17\,800$ |
      | $200$ | $78$ | $15\,600$ |
      | $500$ | $29$ | $14\,500$ |
      | $1\,000$ | $14$ | $14\,000$ |
      | $2\,000$ | $7$ | $14\,000$ |

      Le rang est multiplié par ~200~ entre la première et la dernière ligne. Pourtant, les produits restent du même ordre, entre $14\,000$ et $22\,250$. **Le résultat va dans le sens de Zipf, mais seulement « à peu près » :** les produits ne sont pas égaux.
   b. Les points sont serrés contre l'axe vertical, puis contre l'axe horizontal. **Les valeurs ont des tailles trop différentes** pour que l'on reconnaisse la forme de la courbe.

2.
   a. Le logarithme d'un quotient est une différence :

      $$\ln(y)=\ln(C)-\ln(x)$$

      **Les points $(\ln(x)\,;\ln(y))$ sont sur une droite de pente ~-1~** et d'ordonnée à l'origine $\ln(C)$.
   b. On a $\ln(x^s)=\ln\left(e^{s\ln(x)}\right)=s\ln(x)$, donc :

      $$\ln(y)=\ln(C)-s\ln(x)$$

      **Les points sont sur une droite de pente ~-s~.** L'idée de Zipf correspond à ~s=1~.

3.
   a. On obtient :

      | $x$ | $y$ | $t=\ln(x)$ | $z=\ln(y)$ |
      | --- | --- | --- | --- |
      | $10$ | $1\,822$ | $2.30$ | $7.51$ |
      | $20$ | $1\,104$ | $3.00$ | $7.01$ |
      | $50$ | $445$ | $3.91$ | $6.10$ |
      | $100$ | $178$ | $4.61$ | $5.18$ |
      | $200$ | $78$ | $5.30$ | $4.36$ |
      | $500$ | $29$ | $6.21$ | $3.37$ |
      | $1\,000$ | $14$ | $6.91$ | $2.64$ |
      | $2\,000$ | $7$ | $7.60$ | $1.95$ |

   b. La calculatrice donne **$z=-1.086t+10.17$** et **$r\approx-0.999$**. Sur la figure, l'équation affichée est celle de cette droite, avec ~x~ et ~y~ à la place de ~t~ et ~z~.

      ```nuage
      titre: Nuage (t ; z) et sa droite
      nom x: t = ln(x)
      nom y: z = ln(y)
      x: 2.30 ; 3.00 ; 3.91 ; 4.61 ; 5.30 ; 6.21 ; 6.91 ; 7.60
      y: 7.51 ; 7.01 ; 6.10 ; 5.18 ; 4.36 ; 3.37 ; 2.64 ; 1.95
      ajustement: affine
      description: Les huit points sont presque alignés le long de la droite décroissante.
      ```

   c. Les points $(t\,;z)$ sont presque alignés, et la pente est proche de ~-1~. **Les données sont compatibles avec l'idée de Zipf, pour ces huit rangs.** Ce n'est pas une preuve : huit points bien alignés ne disent rien des autres rangs.

4.
   a. On a $\ln(y)=-1.086\ln(x)+10.17$, donc :

      $$\begin{align*} y &= e^{10.17}\times e^{-1.086\ln(x)} \\ &= \dfrac{e^{10.17}}{x^{1.086}} \end{align*}$$

      Or $e^{10.17}\approx26\,100$, donc **$y\approx\dfrac{26\,100}{x^{1.086}}$**.
   b. Remplacer ~x~ par ~2x~ multiplie $x^{1.086}$ par $2^{1.086}$. Le nombre ~y~ est donc multiplié par :

      $$\dfrac{1}{2^{1.086}}\approx0.47$$

      **Quand le rang est deux fois plus grand, le nombre d'apparitions est multiplié par ~0.47~ environ**, un peu moins que la moitié.

5.
   a. On calcule :

      $$\dfrac{26\,100}{300^{1.086}}\approx53$$

      $$\dfrac{26\,100}{5\,000^{1.086}}\approx2.5$$

      **Les prévisions sont bonnes :** ~53~ pour ~49~ apparitions réelles, et ~2.5~ pour ~3~. Le rang ~300~ est une interpolation. Le rang $5\,000$ est une extrapolation, car le tableau s'arrête au rang $2\,000$.
   b. On calcule :

      $$\dfrac{26\,100}{1^{1.086}}=26\,100$$

      $$\dfrac{26\,100}{5^{1.086}}\approx4\,550$$

      Au rang ~1~, le modèle prévoit environ quatre fois trop d'apparitions ($26\,100$ au lieu de $6\,316$). Au rang ~5~, il en prévoit encore beaucoup trop ($4\,550$ au lieu de $2\,940$). **La loi décrit mal les tout premiers rangs.** Là aussi, on extrapole : le tableau commence au rang ~10~.
   c. Une seule apparition signifie ~y=1~, donc ~z=0~. On résout $-1.086t+10.17=0$ :

      $$t=\dfrac{10.17}{1.086}$$

      $$x=e^t\approx11\,700$$

      **Le modèle prévoit une seule apparition vers le rang $11\,700$.** C'est le bon ordre de grandeur : le roman compte $14\,639$ mots différents. Les $7\,212$ mots qui n'apparaissent qu'une fois occupent les rangs $7\,428$ à $14\,639$, et $11\,700$ est parmi eux.

6. **Il est utile de commencer par les mots les plus fréquents :** cent mots suffisent pour couvrir plus de la moitié du texte. **Mais les mots rares portent le sens :** connaitre « de », « à » et « un » ne permet pas de comprendre une phrase. Pour l'autre roman, la pente ~-1.10~ est proche de ~-1.086~. **La régularité n'est donc pas propre à un seul livre.** Deux romans du même auteur ne suffisent pourtant pas pour parler de tous les textes.
