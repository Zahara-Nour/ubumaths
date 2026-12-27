# Chantier `ecarts-accents-styles-fiche` — accents des styles de fiche (V424)

## Reprendre ici

_Mis à jour le 2026-12-27, lot clos (#4709)._

- **État** : lot clos. V424 corrigé (code, seed local, base) et barré au registre ; migration `20261227092633` appliquée en prod, les cinq lignes relues.
- **Prochaine action** : aucune.
- **En attente de David** : rien.

## Journal

### 2026-12-27

- Vérifié : les cinq descriptions sont sans accents dans `default-templates.ts` et dans `worksheet_styles` en prod.
- Test d'intégration rouge sans la migration (cinq textes), vert avec (20/20).
- `security-auditor` : aucun finding bloquant ; garde ajoutée au rollback, seed local corrigé.
- Vu à l'écran : page des modèles, fenêtre « Templates par défaut », les cinq textes ont leurs accents.
- Les gabarits de Chiphre dans `worksheet_templates` gardent en prod les anciens textes : aucune page ne les affiche (celle des modèles ne liste que les gabarits du prof et prend ceux de Chiphre dans le code).
