# Boutons — CYD WARSHIP

Pour l'accueil, deux boutons **JOUER** et **PALMARÈS**, chacun décliné en version originale RGBA et sprite CYD. Les quatre fichiers sont des exports déjà existants, déplacés **sans retouche**.

## JOUER

**Taille originale — 1107 × 252 px**

![Bouton JOUER original RGBA](bouton_jouer_original_1107x252_RGBA.png)

**Taille CYD — 140 × 32 px**

![Bouton JOUER CYD RGBA](bouton_jouer_CYD_140x32_RGBA.png)

## PALMARÈS

**Taille originale — 1163 × 250 px**

![Bouton PALMARÈS original RGBA](bouton_palmares_original_1163x250_RGBA.png)

**Taille CYD — 140 × 30 px**

![Bouton PALMARÈS CYD RGBA](bouton_palmares_CYD_140x30_RGBA.png)

Ces sprites proviennent de l'[accueil composé](../../maquettes/accueil/legacy/accueil_cyd_warship_320x240.png). JPEG originaux PO : [JOUER](../../draft/Bouton_jouer.jpeg) et [PALMARÈS](../../draft/Bouton_palmares.jpeg). [GO sur PC — PR #90](https://github.com/Kharn27/ESP32-OTA-Battleship/pull/90#issuecomment-6740684237) ; [mandat de classement — Issue #103](https://github.com/Kharn27/ESP32-OTA-Battleship/issues/103). Les états **appuyé/enfoncé** restent à créer et les zones tactiles à valider ; **aucun test physique CYD** n'est revendiqué.

## Variantes B — lettrages harmonisés (BTN-TYPO-02, Issue #159)

**Versions B retenues pour les futurs usages** : GO artistique PO du [18 novembre 2026 (Issue #157)](https://github.com/Kharn27/ESP32-OTA-Battleship/issues/157#issuecomment-6983850624), statut `VALIDATED_PO_PC` **pour JOUER B et PALMARÈS B seulement**. Les variantes A restent archivées uniquement en `draft/`.

Les quatre fichiers ci-dessous ont été publiés par **référence aux blobs Git exacts de l'étude PR #158**, sans édition, recompression, redimensionnement ou modification de pixels.

### JOUER B

**Master HD — 1107 × 252 px, source non runtime**

![JOUER B master HD](bouton_jouer_B_original_1107x252_RGBA.png)

**Sprite CYD — 140 × 32 px, non intégré au firmware**

![JOUER B 140 × 32](bouton_jouer_B_CYD_140x32_RGBA.png)

### PALMARÈS B

**Master HD — 1163 × 250 px, source non runtime**

![PALMARÈS B master HD](bouton_palmares_B_original_1163x250_RGBA.png)

**Sprite CYD — 140 × 30 px, non intégré au firmware**

![PALMARÈS B 140 × 30](bouton_palmares_B_CYD_140x30_RGBA.png)

### Règle de compatibilité et traçabilité

Les versions **historiques** de JOUER et PALMARÈS ci-dessus sont **conservées**, avec leur GO artistique initial en [PR #90](https://github.com/Kharn27/ESP32-OTA-Battleship/pull/90). Elles restent référencées par la recette figée de l'accueil `maquettes/accueil/legacy/compose_accueil.py`. **Aucune substitution silencieuse** dans la maquette historique ou le firmware : choisir B pour une nouvelle intégration fera l'objet d'un mandat ultérieur.

[Étude/source reproductible et preuves natives 320 × 240 / ×4 NEAREST](../../draft/etudes/boutons_typographie/README.md) ; [manifest d'assets (IDs, SHA-256, provenance, GO)](../manifest.json) ; [Issue de publication #159](https://github.com/Kharn27/ESP32-OTA-Battleship/issues/159).

**Statut : `VALIDATED_PO_PC` / `ON_DEVICE_UNVERIFIED`.** La validation PC et le stockage des PNG ne constituent pas un test CYD, une caractérisation de la Flash/RAM ou une intégration tactile.

## ATTAQUER — variantes picturales approuvées (BTN-ATK-02, Issue #144)

Les **quatre sprites PNG RGBA aux dimensions CYD** ci-dessous sont des copies **strictement identiques octet pour octet** aux exports validés du dossier [d'étude BTN-ATK-01](../../draft/etudes/bouton_attaquer/README.md). Ils ont reçu le [GO artistique explicite du PO le 16/11/2026](https://github.com/Kharn27/ESP32-OTA-Battleship/pull/141#issuecomment-6924527916). Aucune retouche, recompression ou régénération n'a été appliquée lors de leur promotion.

### ON — canon en tir

**Master HD détouré — 2000 × 500 px (source, non runtime)**

![ATTAQUER ON master HD, 2000 × 500](attaquer_on_original_2000x500_RGBA.png)

**140 × 35 px**

![ATTAQUER ON, canon en tir, 140 × 35](attaquer_on_140x35_RGBA.png)

**112 × 28 px**

![ATTAQUER ON, canon en tir, 112 × 28](attaquer_on_112x28_RGBA.png)

### OFF — canon au repos

**Master HD détouré — 2000 × 500 px (source, non runtime)**

![ATTAQUER OFF master HD, 2000 × 500](attaquer_off_original_2000x500_RGBA.png)

**140 × 35 px**

![ATTAQUER OFF, canon au repos, 140 × 35](attaquer_off_140x35_RGBA.png)

**112 × 28 px**

![ATTAQUER OFF, canon au repos, 112 × 28](attaquer_off_112x28_RGBA.png)

### Provenance, usage et limites

- **Masters HD (demande PO BTN-ATK-03 #147) :** copies strictement identiques, sans retouche, des fichiers détourés `draft/etudes/bouton_attaquer/source_{on,off}_cutout_2000x500_RGBA.png`. Le master OFF possède une vraie transparence grâce au masque de l'étude. Il s'agit des sources de résolution **2000 × 500 px**, non des originaux `draft/Bouton_Attaquer_on/off.png` (2172 × 724 px) ; ils sont catalogués en `HD_MASTER_NOT_RUNTIME` et **ne doivent pas être intégrés tels quels au firmware CYD**. Poids combiné des masters : **2 781 854 octets sur disque** ; cette valeur n'est pas une mesure Flash/RAM de firmware.


- **Sources de travail réelles :** `draft/etudes/bouton_attaquer/source_upload_on_2048x682.png` et `source_upload_off_2048x682.png`, avec masque `mask_off_2000x500_L.png`. Elles ne sont **pas** identiques aux originaux PO `draft/Bouton_Attaquer_on/off.png` de 2172 × 724 px ; cette différence a été [acceptée par le PO](https://github.com/Kharn27/ESP32-OTA-Battleship/pull/141#issuecomment-6924527916).
- **Exports certifiés :** `draft/etudes/bouton_attaquer/attaquer_{on,off}_{140x35,112x28}_RGBA.png`. La recette `draft/etudes/bouton_attaquer/generate.py --check` et les preuves 320 × 240 / zoom ×4 NEAREST restent en `draft/` ; elles ne sont pas dupliquées dans le catalogue.
- **Sens pictural uniquement :** ON représente le canon qui vient de tirer, OFF le canon au repos. Cela ne définit **ni** l'état applicatif enabled/disabled **ni** l'état tactile `pressed` (GUI-01). L'action de combat reste nommée **FEU** dans la Bible et la maquette G04-R2 ; aucune décision d'intégration dans cet écran n'est prise ici.
- **Statut :** `VALIDATED_PO_PC` (artistique) / `ON_DEVICE_UNVERIFIED`. Aucun test réel CYD, budget RAM, décodage firmware ou comportement tactile n'est revendiqué. Les quatre fichiers PNG représentent **38 677 octets cumulés sur disque**, sans préjuger de leur consommation Flash réelle après intégration.

## Famille F — standard unique 140 × 35 (BTN-FMT-02, Issue #164)

**GO artistique PO du 19/11/2026 :** [PR #165, décision spécifique à la famille F](https://github.com/Kharn27/ESP32-OTA-Battleship/pull/165#issuecomment-7010605602), étude BTN-FMT-01 #163 fusionnée au commit `fc2210efb6622ea2c121e95bf0202213afc58ee6`. Les cinq sprites ci-dessous sont publiés à l'identique, par référence aux blobs Git de l'étude, **sans nouvelle retouche, recompression ni redimensionnement**. Statut `VALIDATED_PO_PC` / `ON_DEVICE_UNVERIFIED` ; aucune intégration embarquée.

La norme de cette famille de boutons illustrés est **140 × 35 px RGBA, ratio 4:1**. Les formats historiques 140 × 30 et 140 × 32 et toutes les versions B restent intacts, ainsi que leurs IDs et leurs GO propres. La famille F est la référence pour les **futures** intégrations après mandat ; aucune substitution dans un écran ou le code. Les variantes compactes **112 × 28** ATTAQUER existantes sont conservées et ne sont utilisables que si explicitement nécessaires et validées ; aucune variante compacte F nouvelle n'est publiée. ON/OFF désigne le canon en tir/au repos, non les états logiciels enabled/disabled ou pressed ; aucune modification de l'action FEU.

| Visuel | ID stable | Fichier (140 × 35 RGBA) | SHA-256 |
| --- | --- | --- | --- |
| JOUER | `boutons.jouer.f.140x35` | [jouer_f_140x35_RGBA.png](jouer_f_140x35_RGBA.png) | `bb8c788b29481c80b8ec09552410e539ba5a5d0a642f514f5cdf6e32d285fbea` |
| PALMARÈS | `boutons.palmares.f.140x35` | [palmares_f_140x35_RGBA.png](palmares_f_140x35_RGBA.png) | `b2684eb5cb9527371656f9cb0c68cd995b1a55deac0378f533deb0cbb89a1c1a` |
| ATTAQUER ON | `boutons.attaquer.on.f.140x35` | [attaquer_on_f_140x35_RGBA.png](attaquer_on_f_140x35_RGBA.png) | `99d494ceb508f75b8da755fc6ff4016039417b74aba284f56520a09decd73152` |
| ATTAQUER OFF | `boutons.attaquer.off.f.140x35` | [attaquer_off_f_140x35_RGBA.png](attaquer_off_f_140x35_RGBA.png) | `5e501830edfe8fcaa0e10d5191ca1a69d0b4dbb71f890dd8d84454f31000413e` |
| ABANDON | `boutons.abandon.f.140x35` | [abandon_f_140x35_RGBA.png](abandon_f_140x35_RGBA.png) | `0dce9cd693069cf5902902e116ad8bf6cdfb4d3a3a707c112190df8e760b46c8` |

**JOUER F — taille native**

![JOUER F 140 × 35](jouer_f_140x35_RGBA.png)

**PALMARÈS F — taille native**

![PALMARÈS F 140 × 35](palmares_f_140x35_RGBA.png)

**ATTAQUER ON F — taille native**

![ATTAQUER ON F 140 × 35](attaquer_on_f_140x35_RGBA.png)

**ATTAQUER OFF F — taille native**

![ATTAQUER OFF F 140 × 35](attaquer_off_f_140x35_RGBA.png)

**ABANDON F — taille native**

![ABANDON F 140 × 35](abandon_f_140x35_RGBA.png)

### Masters et filiation (non runtime)

| ID | Master HD | Dimensions | SHA-256 |
| --- | --- | --- | --- |
| `boutons.jouer.f.master` | [jouer_f_recompose_HD_1108x277_RGBA.png](jouer_f_recompose_HD_1108x277_RGBA.png) | 1108 × 277 | `cdb0754e83c9f8b253f9e0ee4ca82bd8e9174fdfe424ddb0afec397f0326ed0c` |
| `boutons.palmares.f.master` | [palmares_f_recompose_HD_1164x291_RGBA.png](palmares_f_recompose_HD_1164x291_RGBA.png) | 1164 × 291 | `853e38bea5c50dcff423b46482b553f065788572ace2c36c4edf4b908eaf2c87` |
| `boutons.abandon.f.master` | [abandon_f_master_2124x531_RGBA.png](abandon_f_master_2124x531_RGBA.png) | 2124 × 531 | `cc09fc6f605236657aae5b282bdea1f4c8b6bd2b8617b52f7545b77b50239bc7` |

- JOUER/PALMARÈS : copies binaires des masters recomposés F de #165, issus des masters B historiques inchangés. Recette : extension localisée des bandes métalliques libres et déplacement des capsules, puis réduction RGBA prémultipliée LANCZOS de ratio 4:1.
- ATTAQUER ON/OFF : mêmes octets que les sprites historiques 140 × 35 ; les masters `boutons.attaquer.on.original` et `boutons.attaquer.off.original` (2000 × 500) restent les sources HD déjà cataloguées, aucune copie HD supplémentaire. Les nouveaux IDs F et anciens IDs sont volontairement distincts malgré l'identité binaire des deux paires, conformément à #164.
- ABANDON : véritable original PO [draft/Bouton_Abandon.png](../../draft/Bouton_Abandon.png), 2172 × 724 RGBA, blob Git `3818cb092456e1ff222d8b2dacf9f9aa55266135`, SHA-256 `1b7c026a5ebcf7283de9ce93bf740fab350aa4aaf22da80641c34fe421c8719f`. Le master est le crop exact `(24,95,2148,626)` utilisé par `generate.py` de #165, 2124 × 531. Le blob PNG préexistant `3646f05dbfec07eeba8807c447d4b6cdcebe9749` (étude #150, non fusionnée) sert uniquement de transport binaire : il doit être reconstruit **octet pour octet depuis l'original de main** et sa réduction doit reproduire l'export approuvé #165. Aucun autre fichier de #150, aucune variante compacte ABANDON et aucun GO #150 ne sont importés. La validation est exclusivement celle de #165 ; aucune source PO modifiée.

### Preuves et reproductibilité

Sources, recettes et planches originales : [étude #163](../../draft/etudes/boutons_format_uniforme/README.md), [rapport des empreintes](../../draft/etudes/boutons_format_uniforme/rapport.json), [famille sombre/clair 320 × 240](../../draft/etudes/boutons_format_uniforme/preuves/famille_f_sombre_clair_320x240.png), [gabarit natif 320 × 240](../../draft/etudes/boutons_format_uniforme/preuves/gabarit_contexte_320x240.png), [comparatif sombre](../../draft/etudes/boutons_format_uniforme/preuves/comparatif_sombre_320x240.png), [comparatif clair](../../draft/etudes/boutons_format_uniforme/preuves/comparatif_clair_320x240.png). Les aperçus ×4 NEAREST de la même étude restent disponibles, et les mentions « candidat » historiques sont conservées sans retouche ; le GO explicite ci-dessus lève cette réserve pour les cinq exports F. Aucun écran complet n'est ajouté au catalogue.

Depuis la racine du dépôt (environnement Pillow/NumPy épinglé, DejaVu Sans Bold pour les légendes des preuves) :

```bash
python3 -m pip install -r draft/etudes/boutons_format_uniforme/requirements.txt
python3 assets/boutons/check_f_family.py
python3 scripts/check_graphic_pipeline.py
python3 maquettes/accueil/legacy/compose_accueil.py --repo . --out maquettes/accueil/legacy --check
```

Le contrôle dédié vérifie la génération des 20 PNG et du rapport de l'étude en lecture seule, l'égalité des cinq sprites aux exports validés, dimensions, mode RGBA, alpha, SHA-256, GO et filiation, l'identité des deux masters F recomposés, et reconstruit le master ABANDON et son export depuis l'original Git. La règle 140 × 35 ne s'applique qu'aux cinq IDs F ; aucune modification de la règle des autres familles ou formats historiques. Aucun budget Flash/RAM ni rendu sur CYD réelle n'est attesté.

[Manifest](../manifest.json) · [Mission #164](https://github.com/Kharn27/ESP32-OTA-Battleship/issues/164).
