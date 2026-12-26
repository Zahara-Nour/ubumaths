Un organisme vivant renouvelle sans cesse son carbone 14. À sa mort, cet apport s'arrête et le carbone 14 disparaît peu à peu. On modélise la proportion de carbone 14 qui reste ~t~ années après la mort par $p(t)=e^{-\lambda t}$, où $\lambda$ est un réel strictement positif. La **demi-vie** du carbone 14 est de ~5730~ ans : au bout de ce temps, il en reste la moitié.

Source : H. Godwin, « Half-life of Radiocarbon », Nature, 1962.

1. Quelle équation $\lambda$ vérifie-t-il ? En déduire, sans valeur approchée, la proportion qui reste au bout de ~n~ demi-vies, où ~n~ est un entier naturel. Contrôler enfin que $\lambda=1.21\times10^{-4}$ convient, à ~0.001~ près ; on prend cette valeur dans la suite.
2. Étudier le sens de variation de ~p~. Montrer que la perte de carbone 14 par an est proportionnelle à ce qui reste, puis calculer le pourcentage perdu en un siècle.
3. Une momie a été trouvée dans les Alpes en 1991. On suppose qu'il lui reste ~53~ % de son carbone 14. Écrire une fonction Python `age(r)` qui renvoie le plus petit entier ~t~ tel que $e^{-\lambda t}$ soit inférieur ou égal à ~r~. Dater la momie, puis encadrer son âge si la proportion est seulement comprise entre ~52~ % et ~54~ %.
4. Cette méthode permet-elle de dater un os vieux de ~50000~ ans ? Un fossile de dinosaure, vieux de ~66~ millions d'années ?
