---
status: tri du matin en service à partir de la nuit du 2026-12-07
---

# Tri du matin : les nuits triées

Une section par nuit triée, la plus récente en tête. Écrite par la session `trier-nuit-<date>`
que la tâche de nuit ouvre quand il y a des rouges nouveaux (skill `/trier-nuit`, décision de
David du 2026-12-06), ou par une session lancée à la main. Les nuits du 2026-11-26 au 2026-12-06
sont triées dans le journal du chantier `verifs-auto` (`docs/wip/verifs-auto-progress.md`, puis
son archive).

Rouges connus, à ne pas retrier (au 2026-12-06) : #2866 #2536 #2492 sous Firefox (plantage du
Firefox de Playwright 1.65, corrigé par Playwright 1.66) ; #2978 sous Firefox (E88) ; #2634
Tortue Chrome + Android (charge) ; #1816 #1822 Chrome + Firefox (E101, lot `editeur-apercu`).

## Nuit du 2026-12-07

_Main joué : 098f910784. 11 rouges nouveaux (5 tests), 0 preuve cassée. Session
`trier-nuit-2026-12-07`, PR `test/verifs-nuit-2026-12-07`._

- **atelier-graphe › lecture graphique** (Chrome, Firefox, Firefox 390, Android, Safari,
  iPhone ; second essai compris) : **défaut du test, périmé par un changement voulu**.
  becfc8775b (2026-12-06, demande de David) met une seule étiquette collée au point,
  `f(2) = 4`, au lieu des deux étiquettes `2` et `4`. Attendus remis sur le nouveau texte
  (`f(2) = 4`, `f(-1) = 1`…, `f(3) ≈ 1,73`). Rejoué vert sur Chrome, Firefox et Android.
- **gamification › #1587 #1575 #1582 un Mathou naît** (Chrome) : **défaut du test (garde de
  décor)**. Base locale remplie le 2026-11-23, plus d'essai d'eleve12 depuis le 24 : ses 11
  Mathoux dorment, la garde devait sauter le test (« décor passé »). Elle comptait les essais
  posés plus tôt par les tests voisins du même fichier (retirés seulement à la fin) : rouge
  dans la suite, sauté seul. La garde ignore maintenant les essais d'après `startedAt`.
  Attendu inchangé. Fichier entier rejoué sur Chrome : 20 verts, celui-ci sauté (décor
  passé). Le test ne redeviendra vert qu'après un `pnpm db:neuf` (David).
- **fiches › #1445 #1446 #1457 Imprimer une copie par élève** (Safari, iPhone ; second essai
  compris) : **défaut du test (course)**. Le test n'avait jamais tourné sous WebKit (sauté
  jusqu'au 6, tant qu'un test plus haut dans la suite échouait). La trace montre le clic sur
  « Imprimer une copie par élève » parti pendant l'hydratation de l'aperçu : navigation
  lancée puis abandonnée (modules annulés, « Importing a module script failed »), l'aperçu
  reste, `waitForURL(/copies/)` attend 60 s. Aucune requête `/copies` au serveur. Aperçu
  ouvert par `gotoSettled` avant le clic, attendu inchangé. Rejoué vert sur Chrome et
  Firefox ; WebKit interdit la nuit : la nuit suivante dira si ça tient. (Chrome et Firefox
  joués ensemble, ils se marchent dessus sur le décor : un projet à la fois.)
- **atelier-cartes › cartes valeur, suite, liste (lot 4a)** (Android ; second essai compris)
  : **non classé, à surveiller**. Après « Simuler avec probabilités M », la commande est
  bien dans la console mais le champ n'a pas le focus (l.566). Android seul ; rouge le 28/11,
  le 4/12 et le 7/12, instable le 1/12 et le 6/12. Pas de charge visible (test au rythme
  normal, 9,5 s, dans la trace). Non reproduit : 6 rejeux seul, 6 sous ralenti ×8, 24 à
  6 workers, tous verts. Rien changé ; ni « charge » ni écart sans reproduction.
- **base-locale-paquet9 › #3011 Notifications** (iPhone ; second essai compris) : **non
  classé, à surveiller**. La notification est listée, mais le compteur dit 0 (« 0 au total »
  au lieu de « 1 / 1 affichées »). Les deux routes (`unread`, `unread-count`) rendent le
  même total (`getUnreadCount` appelle `getUnreadNotifications`) ; toutes répondent 200
  dans la trace, dont WebKit ne garde pas les corps. Vert sur Safari ordinateur cette nuit,
  instable sur iPhone le 28/11 et sur Safari le 6/12. WebKit interdit ici : pas de rejeu.
  Rien changé.
