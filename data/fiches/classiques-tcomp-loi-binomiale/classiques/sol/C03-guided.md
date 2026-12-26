Un modèle simple, avec deux facteurs tirés au hasard, prévoit une proportion de graines ridées. On la confronte aux récoltes, sans oublier qu'un modèle non rejeté n'est pas un modèle prouvé.

1.
   a. On note sur l'arbre le facteur reçu du premier parent, puis celui reçu du second.

      ```probtree
      R:1/2
        R:1/2
        r:1/2
      r:1/2
        R:1/2
        r:1/2
      ```

      La graine est ridée seulement si elle reçoit $\text{r}$ deux fois :

      $$\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{1}{4}$$

      **Une graine est ridée avec la probabilité $\dfrac{1}{4}$**, et ronde avec la probabilité $\dfrac{3}{4}$. Le modèle explique pourquoi les graines ridées réapparaissent : le facteur $\text{r}$ était présent, mais il ne se voyait pas.
   b. Une graine ronde et pure a reçu $\text{R}$ deux fois, avec la probabilité $\dfrac{1}{4}$. La probabilité qu'elle soit pure, sachant qu'elle est ronde, est donc :

      $$\dfrac{1}{4}\div\dfrac{3}{4}=\dfrac{1}{3}$$

      **Une graine ronde sur trois, en moyenne, est pure.** Les deux autres sont hybrides.

2.
   a. On répète $7\,324$ fois la même épreuve, « observer une graine », de façon indépendante. Elle a deux issues : la graine est ridée (succès, de probabilité $\dfrac{1}{4}$) ou non. ~X~ compte les succès : **~X~ suit la loi $\mathcal{B}\left(7\,324\,;\dfrac{1}{4}\right)$**.

      $$E(X)=7\,324\times\dfrac{1}{4}=1\,831$$

      $$\sigma(X)=\sqrt{7\,324\times\dfrac{1}{4}\times\dfrac{3}{4}}\approx37.06$$

      On attend en moyenne $1\,831$ graines ridées. Mendel en a compté ~19~ de plus, soit un écart d'environ un demi-écart type.
   b. Le logiciel donne :

      | $k$ | $P(X\leqslant k)$ |
      | --- | --- |
      | $1\,758$ | $0.0248$ |
      | $1\,759$ | $0.0265$ |
      | $1\,903$ | $0.9744$ |
      | $1\,904$ | $0.9760$ |

      L'intervalle est $[1\,759\,;1\,904]$, de probabilité environ ~0.951~, et $1\,850$ est dedans. **On ne rejette pas le modèle : la récolte est compatible avec la probabilité $\dfrac{1}{4}$.**

3.
   a. Le logiciel donne :

      | | $0.24$ | $0.26$ | $0.27$ |
      | --- | --- | --- | --- |
      | $a$ | $1\,686$ | $1\,831$ | $1\,903$ |
      | $b$ | $1\,830$ | $1\,978$ | $2\,052$ |
      | $P(X\leqslant a-1)$ | $0.0236$ | $0.0244$ | $0.0239$ |
      | $P(X\leqslant a)$ | $0.0252$ | $0.0260$ | $0.0254$ |
      | $P(X\leqslant b-1)$ | $0.9748$ | $0.9742$ | $0.9740$ |
      | $P(X\leqslant b)$ | $0.9763$ | $0.9757$ | $0.9755$ |

      Le nombre $1\,850$ est hors de $[1\,686\,;1\,830]$ et de $[1\,903\,;2\,052]$ : on rejette ~0.24~ et ~0.27~. Mais il est dans $[1\,831\,;1\,978]$ : on ne rejette pas ~0.26~. **La récolte seule ne permet pas de choisir entre ~0.25~ et ~0.26~.**
   b. Il y a $6\,022+2\,001=8\,023$ graines, que l'on suppose indépendantes. ~Z~ compte les graines vertes, donc ~Z~ suit la loi $\mathcal{B}\left(8\,023\,;\dfrac{1}{4}\right)$. On a $E(Z)=2\,005.75$ et $\sigma(Z)\approx38.79$. Le logiciel donne :

      | $k$ | $P(Z\leqslant k)$ |
      | --- | --- |
      | $1\,929$ | $0.0243$ |
      | $1\,930$ | $0.0258$ |
      | $2\,081$ | $0.9742$ |
      | $2\,082$ | $0.9757$ |

      L'intervalle est $[1\,930\,;2\,082]$, et $2\,001$ est dedans : **on ne rejette pas le modèle**.

      Ce n'est toujours pas une preuve. Mais la valeur $\dfrac{1}{4}$ n'a pas été choisie pour coller aux graines ridées : elle vient d'une explication. **Cette explication a prévu un autre résultat, et l'observation est en accord avec elle.** Rien, en revanche, n'explique la valeur ~0.26~.

4.
   a. La plante est classée pure si ses ~10~ graines donnent toutes de grandes plantes. Pour une plante hybride, les graines sont indépendantes :

      $$\left(\dfrac{3}{4}\right)^{10}\approx0.0563$$

      **Une plante hybride est classée pure par erreur avec une probabilité d'environ ~0.056~**, soit plus d'une fois sur ~20~.
   b. Avec ~m~ graines, la probabilité d'erreur est $0.75^m$. La fonction $\ln$ est strictement croissante, donc :

      $$\begin{align*} 0.75^m\leqslant0.01 &\iff m\ln(0.75)\leqslant\ln(0.01) \\ &\iff m\geqslant\dfrac{\ln(0.01)}{\ln(0.75)} \end{align*}$$

      On a divisé par $\ln(0.75)$, strictement négatif car ~0.75<1~ : le sens de l'inégalité change. Or $\dfrac{\ln(0.01)}{\ln(0.75)}\approx16.008$. **Il faut semer au moins ~17~ graines.** Avec ~16~ graines, la probabilité d'erreur est encore juste au-dessus de ~1~ %, environ ~0.01002~.
   c. Soit ~A~ l'évènement « la plante est pure » et ~C~ l'évènement « la plante est classée pure ». Une plante pure est toujours classée pure. D'après la formule des probabilités totales :

      $$\begin{align*} P(C) &= P(A)\times1+P(\overline{A})\times\left(\dfrac{3}{4}\right)^{10} \\ &= \dfrac{1}{3}\times1+\dfrac{2}{3}\times\left(\dfrac{3}{4}\right)^{10} \\ &\approx 0.3709 \end{align*}$$

      **Une grande plante est classée pure avec une probabilité d'environ ~0.3709~**, et non $\dfrac{1}{3}$.

5.
   a. Certaines plantes hybrides sont classées pures par erreur. **Le nombre de plantes classées pures doit donc dépasser, en moyenne, le tiers des plantes.** On répète ~600~ fois la même épreuve, « tester une plante », de façon indépendante. Le succès est « la plante est classée pure ». ~Y~ compte les succès : ~Y~ suit la loi $\mathcal{B}(600\,;0.3709)$.

      $$E(Y)=600\times0.3709=222.54$$

      $$\sigma(Y)=\sqrt{600\times0.3709\times0.6291}\approx11.83$$

      **Mendel aurait dû attendre en moyenne environ ~223~ plantes classées pures, et non ~200~.**
   b. Le logiciel donne :

      | $k$ | $P(Y\leqslant k)$ |
      | --- | --- |
      | $198$ | $0.0205$ |
      | $199$ | $0.0251$ |
      | $245$ | $0.9733$ |
      | $246$ | $0.9780$ |

      L'intervalle est $[199\,;246]$. **La valeur ~201~ est dedans, mais de peu : on ne rejette pas le modèle.** En effet, $P(Y\leqslant201)\approx0.037$.
   c. Avec la probabilité ~0.3709~ :

      $$\begin{align*} &P(199\leqslant Y\leqslant201) \\ &= P(Y\leqslant201)-P(Y\leqslant198) \\ &\approx 0.0370-0.0205 \\ &\approx 0.0165 \end{align*}$$

      Avec la probabilité $\dfrac{1}{3}$, on trouve environ ~0.103~, soit six fois plus. **Le résultat est très proche de ce que Mendel attendait, et plutôt loin de ce qu'il aurait dû observer.** C'est ce qui a pu surprendre Fisher.

      **Cette seule expérience ne prouve rien** : la valeur ~201~ n'est pas rejetée. Fisher s'appuyait sur l'ensemble des expériences de Mendel, dont les résultats lui semblaient trop proches de la théorie. Les historiens en ont longuement discuté. Les lois de Mendel, elles, ont été confirmées depuis.
