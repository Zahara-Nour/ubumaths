Un modèle simple, avec deux facteurs tirés au hasard, prévoit une proportion de graines ridées. On la confronte aux récoltes, sans oublier qu'un modèle non rejeté n'est pas un modèle prouvé.

1. On note sur l'arbre le facteur reçu du premier parent, puis celui reçu du second.

   ```probtree
   R:1/2
     R:1/2
     r:1/2
   r:1/2
     R:1/2
     r:1/2
   ```

   Chacun des quatre chemins a la probabilité $\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{1}{4}$. La graine est ridée seulement si elle reçoit $\text{r}$ deux fois : **elle est ridée avec la probabilité $\dfrac{1}{4}$**, et ronde avec la probabilité $\dfrac{3}{4}$.

   Une graine ronde et pure a reçu $\text{R}$ deux fois, avec la probabilité $\dfrac{1}{4}$. La probabilité qu'elle soit pure, sachant qu'elle est ronde, est donc :

   $$\dfrac{1}{4}\div\dfrac{3}{4}=\dfrac{1}{3}$$

   **Une graine ronde sur trois, en moyenne, est pure.**

2. On répète $7\,324$ fois la même épreuve, « observer une graine », de façon indépendante. Elle a deux issues : la graine est ridée (succès) ou non. ~X~ compte les succès. Dans le modèle, ~X~ suit donc la loi $\mathcal{B}\left(7\,324\,;\dfrac{1}{4}\right)$. Pour l'autre valeur, on utilise la loi $\mathcal{B}(7\,324\,;0.26)$. Le logiciel donne :

   | | $0.25$ | $0.26$ |
   | --- | --- | --- |
   | $a$ | $1\,759$ | $1\,831$ |
   | $b$ | $1\,904$ | $1\,978$ |
   | $P(X\leqslant a-1)$ | $0.0248$ | $0.0244$ |
   | $P(X\leqslant a)$ | $0.0265$ | $0.0260$ |
   | $P(X\leqslant b-1)$ | $0.9744$ | $0.9742$ |
   | $P(X\leqslant b)$ | $0.9760$ | $0.9757$ |

   Le nombre $1\,850$ est dans $[1\,759\,;1\,904]$ : **la récolte est compatible avec la probabilité $\dfrac{1}{4}$**. Il est aussi dans $[1\,831\,;1\,978]$ : **elle est également compatible avec ~0.26~**.

   **La récolte ne prouve donc pas que la probabilité est $\dfrac{1}{4}$** : elle ne permet pas de choisir entre ces deux valeurs. Ce qui parle pour $\dfrac{1}{4}$, c'est que le modèle explique cette valeur, alors que rien n'explique ~0.26~.

3.
   a. Une plante hybride donne une graine de grande plante avec la probabilité $\dfrac{3}{4}$, d'après la question 1). Elle est classée pure si ses ~10~ graines donnent toutes de grandes plantes. Les graines sont indépendantes :

      $$\left(\dfrac{3}{4}\right)^{10}\approx0.0563$$

      **L'erreur se produit avec une probabilité d'environ ~0.056~**, soit plus d'une fois sur ~20~.

      Avec ~m~ graines, cette probabilité est $0.75^m$. La fonction $\ln$ est strictement croissante, donc :

      $$\begin{align*} 0.75^m\leqslant0.01 &\iff m\ln(0.75)\leqslant\ln(0.01) \\ &\iff m\geqslant\dfrac{\ln(0.01)}{\ln(0.75)} \end{align*}$$

      On a divisé par $\ln(0.75)$, strictement négatif car ~0.75<1~ : le sens de l'inégalité change. Or $\dfrac{\ln(0.01)}{\ln(0.75)}\approx16.008$. **Il faut semer au moins ~17~ graines.**
   b. D'après la question 1), la plante est pure avec la probabilité $\dfrac{1}{3}$, hybride avec la probabilité $\dfrac{2}{3}$. Une plante pure ne donne que de grandes plantes : elle est toujours classée pure. Soit ~C~ l'évènement « la plante est classée pure ». D'après la formule des probabilités totales :

      $$\begin{align*} P(C) &= \dfrac{1}{3}\times1+\dfrac{2}{3}\times\left(\dfrac{3}{4}\right)^{10} \\ &\approx 0.3709 \end{align*}$$

      **Une grande plante est classée pure avec une probabilité d'environ ~0.3709~**, et non $\dfrac{1}{3}$.

4.
   a. On répète ~600~ fois la même épreuve, « tester une plante », de façon indépendante. Le succès est « la plante est classée pure ». ~Y~ compte les succès : ~Y~ suit la loi $\mathcal{B}(600\,;0.3709)$.

      $$E(Y)=600\times0.3709=222.54$$

      **Mendel aurait dû attendre en moyenne environ ~223~ plantes classées pures, et non ~200~**, car des plantes hybrides sont classées pures par erreur. Le logiciel donne :

      | $k$ | $P(Y\leqslant k)$ |
      | --- | --- |
      | $198$ | $0.0205$ |
      | $199$ | $0.0251$ |
      | $245$ | $0.9733$ |
      | $246$ | $0.9780$ |

      L'intervalle est $[199\,;246]$. **La valeur ~201~ est dedans, mais de peu : on ne rejette pas le modèle.**
   b. Avec la probabilité ~0.3709~ :

      $$\begin{align*} &P(199\leqslant Y\leqslant201) \\ &= P(Y\leqslant201)-P(Y\leqslant198) \\ &\approx 0.0370-0.0205 \\ &\approx 0.0165 \end{align*}$$

      Avec la probabilité $\dfrac{1}{3}$, on trouve environ ~0.103~, soit six fois plus. **Le résultat est très proche de ce que Mendel attendait, et plutôt loin de ce qu'il aurait dû observer.** C'est ce qui a pu surprendre Fisher.

      **Cette seule expérience ne prouve rien** : la valeur ~201~ n'est pas rejetée. Fisher s'appuyait sur l'ensemble des expériences de Mendel, dont les résultats lui semblaient trop proches de la théorie. Les historiens en ont longuement discuté. Les lois de Mendel, elles, ont été confirmées depuis.
