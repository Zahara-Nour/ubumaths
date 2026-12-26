En 2000, le statisticien Robert Matthews publie un article au titre moqueur : « Les cigognes apportent les bébés » (« Storks Deliver Babies », revue Teaching Statistics). Voici ses données pour ~17~ pays d'Europe : la surface ~s~ en milliers de km², le nombre ~x~ de couples de cigognes et le nombre ~y~ de naissances par an, en milliers. La calculatrice donne les droites des moindres carrés et les coefficients de corrélation ~r~.

| Pays | Surface $s$ | Couples $x$ | Naissances $y$ |
| --- | --- | --- | --- |
| Albanie | $29$ | $100$ | $83$ |
| Autriche | $84$ | $300$ | $87$ |
| Belgique | $31$ | $1$ | $118$ |
| Bulgarie | $111$ | $5\,000$ | $117$ |
| Danemark | $43$ | $9$ | $59$ |
| France | $544$ | $140$ | $774$ |
| Allemagne | $357$ | $3\,300$ | $901$ |
| Grèce | $132$ | $2\,500$ | $106$ |
| Pays-Bas | $42$ | $4$ | $188$ |
| Hongrie | $93$ | $5\,000$ | $124$ |
| Italie | $301$ | $5$ | $551$ |
| Pologne | $313$ | $30\,000$ | $610$ |
| Portugal | $92$ | $1\,500$ | $120$ |
| Roumanie | $238$ | $5\,000$ | $367$ |
| Espagne | $505$ | $8\,000$ | $439$ |
| Suisse | $41$ | $150$ | $82$ |
| Turquie | $779$ | $25\,000$ | $1\,576$ |

```nuage
titre: Cigognes et naissances dans 17 pays
nom x: couples de cigognes
nom y: naissances (milliers)
x: 100 ; 300 ; 1 ; 5000 ; 9 ; 140 ; 3300 ; 2500 ; 4 ; 5000 ; 5 ; 30000 ; 1500 ; 5000 ; 8000 ; 150 ; 25000
y: 83 ; 87 ; 118 ; 117 ; 59 ; 774 ; 901 ; 106 ; 188 ; 124 ; 551 ; 610 ; 120 ; 367 ; 439 ; 82 ; 1576
description: 17 points. Quinze sont à gauche, deux sont loin à droite.
```

1. Déterminer la droite des moindres carrés de ~y~ en ~x~ (pente à quatre décimales, ordonnée à l'origine au dixième) et ~r~ (au centième). Matthews calcule que, sans aucun lien entre ~x~ et ~y~, le hasard donnerait une corrélation aussi forte moins d'une fois sur cent. A-t-on prouvé que les cigognes apportent les bébés ?
2. Mettre ce modèle à l'épreuve de deux façons : comparer les naissances prévues et réelles pour les Pays-Bas et pour l'Italie ; puis recalculer ~r~ (au centième) sans la Pologne ni la Turquie. Est-il honnête de retirer ces deux points ?
3. Quel rôle la surface joue-t-elle ? Appuyer la réponse sur deux coefficients de corrélation, calculés au centième pour les ~17~ pays.
4. Pour corriger l'effet de la surface, on rapporte tout à $1\,000$ km². Calculer le nombre de couples (au dixième) et les naissances, en milliers (au centième), pour $1\,000$ km² aux Pays-Bas et en Pologne. Un tableur calcule ces deux quotients pour les ~17~ pays et trouve entre eux $r\approx-0.25$. Peut-on en conclure que les cigognes empêchent les naissances ?
5. Pour chaque corrélation, proposer une explication qui ne soit pas un lien de cause à effet entre les deux grandeurs : les ventes de glaces et les noyades ; la pointure et la vitesse de lecture à l'école primaire ; le nombre de pompiers envoyés et les dégâts de l'incendie. Que faudrait-il pour établir un lien de cause à effet ?
