# Chantier `idees-6e-geometrie-base`

## Reprendre ici

_Mis à jour le 2026-11-29, après #3420._

- **État** : tout est en prod. 4 brouillons rangés et tagués (6fd368e5 CM2-095, e2a67ab0 CM2-096,
  9a0f5acb et ee6f2ff8 CM2-088), vérifiés par MCP ; 6 variations des 4 publiés en prod et vues à
  l'écran (justes).
- **Prochaine action** : lire les verdicts de David (`question_template_reviews`, après le
  2026-11-29), corriger, `publier-lot.ts --dir scripts/questions/idees-6e-geometrie-base-neufs` en
  simulation (nouveau worktree), puis David `--publier` ; fin : tableau de répartition, réservations
  levées, journal versé.
- **En attente de David** : relecture dans `/dev/modeles?point=CM2-088`, `?point=CM2-095`,
  `?point=CM2-096` (et les 6 variations des publiés).
- **Pièges en cours** : texte à trous (N2) jugé sur la position AFFICHÉE (`trous-attendus.ts`) ;
  noms des points petits sur téléphone = outil n° 37. Modèles réservés : 7685b599, 464b1661,
  5834743b, 82351474.
- **Worktree / branche** : aucun (le prochain sur `origin/main`, sujet `idees-6e-geometrie-base`).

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
- 2026-11-29 : #3408 mergée. David crée les 4 brouillons en prod. Migration de contenu trouvée déjà
  jouée en prod (variations comptées par MCP : 5, 5, 4, 3). Essai local des 6 variations publiées
  (copies « (essai local) ») : justes ; noms des points à ~6 px sur téléphone (outil n° 37, déjà noté).
  Migration de rangement générée, garde des niveaux verte, intégration verte et rouge sans le SQL.

- 2026-11-29 : #3420 mergée (security-auditor sans finding bloquant). `db:migrate --include-all`
  (refus « inserted before », essai à blanc : seule notre migration) ; rangement vérifié en prod.
