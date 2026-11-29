# Chantier `idees-6e-geometrie-base`

## Reprendre ici

_Mis à jour le 2026-11-29, lot écrit (PR des fichiers à ouvrir)._

- **État** : phase 0 validée par David (« je valide », toutes les recommandations, outils 106 et 107
  compris). Lot écrit : 4 modèles neufs (`scripts/questions/idees-6e-geometrie-base-neufs/`, 65
  specs vertes) et 6 variations de 4 publiés (`…-publies/`, migration de contenu générée).
- **Prochaine action** : PR des fichiers, CI, merge ; puis worktree de rangement, `create-questions
--publier` des 4 neufs par David (chemin absolu), migration de rangement, `db:migrate`.
- **En attente de David** : rien avant le merge.
- **Pièges en cours** : le texte à trous (N2) se juge sur la position AFFICHÉE des étiquettes ; le
  script Python écrit « =étiquette », `scripts/questions/trous-attendus.ts` les place (relancer après
  le Python). Modèles réservés : 7685b599, 464b1661, 5834743b, 82351474.
- **Worktree / branche** : `../ubumaths-wt-idees-6e-geometrie-base`, `docs/idees-6e-geometrie-base`.

Page à cocher : https://claude.ai/artifact/TLLGHdSyT5tZziiiRerwaz (Oui / Non / Autrement + note,
collection `verdicts`).

## Phase 0 (2026-11-29)

| Fiche | Idée                                                   | Recommandation                     | Point            |
| ----- | ------------------------------------------------------ | ---------------------------------- | ---------------- |
| F1    | Tracer droite, segment, demi-droite (outil 85)         | nouveau modèle, 2 variations       | CM2-095 (CM2, 6) |
| F2    | Compléter un programme de construction (texte à trous) | nouveau modèle, 2 variations       | CM2-096 (CM2, 6) |
| F6    | Nommer un polygone par ses sommets ; côté, diagonale   | nouveau modèle, 2 variations       | CM2-088 (CM2, 6) |
| F7    | Coder une figure d'après l'énoncé (outil 86)           | nouveau modèle, 2 variations       | CM2-088 (CM2, 6) |
| F3    | Décrire le tracé avec des mots                         | v4 de 7685b599                     | CM2-088          |
| F4    | De la phrase à la figure                               | v5 de 7685b599                     | CM2-088          |
| F5    | ∈ / ∉ avec un segment, une demi-droite                 | v4, v5 de 464b1661                 | CM2-088          |
| F8    | Lire les codes d'une figure composée                   | v4 de 5834743b                     | CM2-088          |
| F10   | Carré, rectangle d'après un schéma codé                | v3 de 82351474                     | CM2-094          |
| F9    | Faces et arêtes d'un solide composé                    | rien maintenant, outil O2 (n° 107) | CM2-099          |
| F11   | Points alignés à l'œil                                 | rien (cycle 2, Oui / Non)          | —                |

Question d'accès : personne ne gagne d'accès (rangement de modèles).

## Lot (2026-11-29)

- Phase 0 validée par David dans la conversation (« je valide ») : les 11 recommandations telles
  quelles ; outils 106 (losange) et 107 (assemblage de solides) passés à « À faire ».
- Modèles neufs (`docs/wip/questions/idees-6e-geometrie-base-neufs.py`) : N1 tracer (CM2-095,
  22 specs), N2 programme de construction en texte à trous (CM2-096, 15), N3 nommer un polygone
  (CM2-088, 13), N4 coder une figure (CM2-088, outil 86, 15). Niveaux CM2 et 6e.
- Variations (`docs/wip/questions/idees-6e-geometrie-base-publies.py`) : 7685b599 v4, v5 ;
  464b1661 v4, v5 (vérités ∈ / ∉ calculées sur les coordonnées) ; 5834743b v4 ; 82351474 v3.
  Migration `20261129180515_questions_idees_6e_geometrie_base_publies_contenu.sql` + fixture.
- Essai en base locale : les 4 neufs créés en brouillon et regardés dans `/dev/modeles` (énoncé,
  quadrillage et palette de N1, réserve et trous de N2, polygones et choix de N3, palette Noms /
  Codes de N4) ; ids locaux retirés des fichiers.
- Erreurs prévues : les cases sont des choix, des trous ou des figures à compléter ; leurs erreurs
  typiques sont dans les specs, et les messages des figures sont ceux des juges (outils 85, 86).
