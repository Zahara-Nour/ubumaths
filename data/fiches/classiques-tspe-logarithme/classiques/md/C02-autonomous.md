Monter d'une **octave**, c'est doubler la fréquence d'une note. Dans la **gamme tempérée**, celle du piano, l'octave est partagée en ~12~ **demi-tons** : monter d'un demi-ton multiplie toujours la fréquence par le même nombre ~q>0~. À l'oreille, deux notes s'accordent très bien quand le rapport de leurs fréquences est $\dfrac{3}{2}$ : c'est la **quinte juste**.

Pour ~a>0~ et ~b~ réel, on pose $a^b=\mathrm{e}^{b\ln(a)}$ ; si ~b~ est entier, c'est la puissance habituelle. Pour ~n~ réel, on dit que ~n~ demi-tons séparent deux notes quand le rapport de leurs fréquences est $q^n$.

1. Déterminer ~q~. Montrer que deux notes dont les fréquences sont dans le rapport ~r>0~ sont séparées par $\dfrac{12\ln(r)}{\ln(2)}$ demi-tons. Combien de demi-tons fait une quinte juste, à ~0.001~ près ?
2. Un accordeur monte de quinte juste en quinte juste. Quel est l'écart, en demi-tons, entre douze quintes justes et sept octaves ? Démontrer qu'aucun nombre de quintes justes (au moins une) ne donne un nombre entier d'octaves.
3. On partage maintenant l'octave en ~N~ degrés égaux, où ~N~ est un entier, $N\geqslant1$. On remplace la quinte juste par le nombre entier ~k~ de degrés qui en est le plus proche.
   a. Montrer que l'écart entre les deux, en demi-tons, est $12\left|\dfrac{k}{N}-\dfrac{\ln(3/2)}{\ln(2)}\right|$. Peut-il être nul ?
   b. Écrire un programme Python qui affiche les valeurs de ~N~, de ~1~ à ~60~, qui font mieux que toutes les précédentes. Pourquoi avoir choisi ~12~ ?
