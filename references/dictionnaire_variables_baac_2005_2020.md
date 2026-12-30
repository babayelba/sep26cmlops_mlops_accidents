# Dictionnaire des variables BAAC (2005–2020)

**Source principale :** Observatoire national interministériel de la sécurité routière (ONISR), *Description des bases de données annuelles des accidents corporels de la circulation routière – Années de 2005 à 2020*, 10 novembre 2021.

**Périmètre de ce document :** dictionnaire de référence construit à partir du document ONISR fourni. Les variables et modalités ci-dessous reprennent les définitions de cette source. Les différences constatées dans les fichiers annuels doivent être vérifiées avant toute harmonisation.

> **Attention – évolutions temporelles :** l'ONISR signale une évolution de la base en 2019, avec de nouvelles modalités et de nouvelles variables. La qualification de « blessé hospitalisé » à partir de 2018 n'est pas directement comparable aux années antérieures. Le document recommande également de consulter la fiche BAAC et le guide de codification.

## 1. Structure des données

La base annuelle est organisée en quatre fichiers CSV :

| Fichier | Rôle | Clé de rattachement |
|---|---|---|
| `caracteristiques` | Circonstances générales de l'accident | `Num_Acc` |
| `lieux` | Description du lieu principal de l'accident | `Num_Acc` |
| `vehicules` | Véhicules impliqués | `Num_Acc` |
| `usagers` | Personnes impliquées | `Num_Acc` |

`Num_Acc` identifie l'accident et permet de relier les quatre fichiers. Pour rattacher les usagers aux véhicules, le document ONISR décrit les identifiants `id_vehicule` et `Num_Veh`.

Le document indique que les cellules vides, les zéros ou les points peuvent correspondre à une donnée non renseignée ou sans objet. Il faut donc interpréter ces valeurs selon la variable et l'année, plutôt que de les remplacer systématiquement.

## 2. Fichier `caracteristiques`

Ce fichier décrit les circonstances générales de l'accident.

| Variable | Définition / modalités indiquées par l'ONISR |
|---|---|
| `Num_Acc` | Numéro d'identifiant de l'accident. |
| `jour` | Jour de l'accident. |
| `mois` | Mois de l'accident. |
| `an` | Année de l'accident. |
| `hrmn` | Heure et minutes de l'accident. |
| `lum` | Conditions d'éclairage : `1` plein jour ; `2` crépuscule ou aube ; `3` nuit sans éclairage public ; `4` nuit avec éclairage public non allumé ; `5` nuit avec éclairage public allumé. |
| `dep` | Département : code INSEE du département (2A Corse-du-Sud, 2B Haute-Corse). |
| `com` | Commune : code INSEE composé du code INSEE du département suivi de trois chiffres. |
| `agg` | Localisation : `1` hors agglomération ; `2` en agglomération. |
| `int` | Intersection : `1` hors intersection ; `2` intersection en X ; `3` en T ; `4` en Y ; `5` intersection à plus de quatre branches ; `6` giratoire ; `7` place ; `8` passage à niveau ; `9` autre intersection. |
| `atm` | Conditions atmosphériques : `-1` non renseigné ; `1` normale ; `2` pluie légère ; `3` pluie forte ; `4` neige-grêle ; `5` brouillard-fumée ; `6` vent fort-tempête ; `7` temps éblouissant ; `8` temps couvert ; `9` autre. |
| `col` | Type de collision : `-1` non renseigné ; `1` deux véhicules – frontale ; `2` deux véhicules – par l'arrière ; `3` deux véhicules – par le côté ; `4` trois véhicules et plus – en chaîne ; `5` trois véhicules et plus – collisions multiples ; `6` autre collision ; `7` sans collision. |
| `adr` | Adresse postale ; variable renseignée pour les accidents survenus en agglomération. |
| `lat` | Latitude. |
| `long` | Longitude. |

## 3. Fichier `lieux`

Ce fichier décrit le lieu principal de l'accident, même lorsque celui-ci s'est déroulé à une intersection.

| Variable | Définition / modalités indiquées par l'ONISR |
|---|---|
| `Num_Acc` | Identifiant de l'accident, identique à celui du fichier `caracteristiques`. |
| `catr` | Catégorie de route : `1` autoroute ; `2` route nationale ; `3` route départementale ; `4` voie communale ; `5` hors réseau public ; `6` parc de stationnement ouvert à la circulation publique ; `7` routes de métropole urbaine ; `9` autre. |
| `voie` | Numéro de la route. |
| `v1` | Indice numérique du numéro de route (ex. : 2 bis, 3 ter). |
| `v2` | Lettre indice alphanumérique de la route. |
| `circ` | Régime de circulation : `-1` non renseigné ; `1` à sens unique ; `2` bidirectionnelle ; `3` à chaussées séparées ; `4` avec voies d'affectation variable. |
| `nbv` | Nombre total de voies de circulation. |
| `vosp` | Existence d'une voie réservée, que l'accident ait eu lieu ou non sur cette voie : `-1` non renseigné ; `0` sans objet ; `1` piste cyclable ; `2` bande cyclable ; `3` voie réservée. |
| `prof` | Profil en long / déclivité : `-1` non renseigné ; `1` plat ; `2` pente ; `3` sommet de côte ; `4` bas de côte. |
| `pr` | Numéro du PR de rattachement (borne amont). La valeur `-1` signifie que le PR n'est pas renseigné. |
| `pr1` | Distance en mètres au PR, par rapport à la borne amont. La valeur `-1` signifie que le PR n'est pas renseigné. |
| `plan` | Tracé en plan : `-1` non renseigné ; `1` partie rectiligne ; `2` en courbe à gauche ; `3` en courbe à droite ; `4` en S. |
| `lartpc` | Largeur du terre-plein central (TPC), s'il existe, en mètres. |
| `larrout` | Largeur de la chaussée affectée à la circulation des véhicules ; les bandes d'arrêt d'urgence, TPC et places de stationnement ne sont pas compris. |
| `surf` | État de la surface : `-1` non renseigné ; `1` normale ; `2` mouillée ; `3` flaques ; `4` inondée ; `5` enneigée ; `6` boue ; `7` verglacée ; `8` corps gras-huile ; `9` autre. |
| `infra` | Aménagement / infrastructure : `-1` non renseigné ; `0` aucun ; `1` souterrain-tunnel ; `2` pont-autopont ; `3` bretelle d'échangeur ou de raccordement ; `4` voie ferrée ; `5` carrefour aménagé ; `6` zone piétonne ; `7` zone de péage ; `8` chantier ; `9` autres. |
| `situ` | Situation de l'accident : `-1` non renseigné ; `0` aucun ; `1` sur chaussée ; `2` sur bande d'arrêt d'urgence ; `3` sur accotement ; `4` sur trottoir ; `5` sur piste cyclable ; `6` sur autre voie spéciale ; `8` autres. |
| `vma` | Vitesse maximale autorisée sur le lieu et au moment de l'accident. |

## 4. Fichier `vehicules`

Ce fichier décrit les véhicules impliqués.

| Variable | Définition / modalités indiquées par l'ONISR |
|---|---|
| `Num_Acc` | Identifiant de l'accident. |
| `id_vehicule` | Identifiant unique du véhicule, repris pour chacun des usagers occupant ce véhicule, y compris les piétons rattachés aux véhicules qui les ont heurtés. |
| `Num_Veh` | Identifiant alphanumérique du véhicule, repris pour chacun de ses usagers, y compris les piétons rattachés aux véhicules qui les ont heurtés. |
| `senc` | Sens de circulation : `-1` non renseigné ; `0` inconnu ; `1` PK/PR/numéro d'adresse croissant ; `2` PK/PR/numéro d'adresse décroissant ; `3` absence de repère. |
| `catv` | Catégorie du véhicule : `00` indéterminable ; `01` bicyclette ; `02` cyclomoteur < 50 cm³ ; `03` voiturette ; `04` à `06` références inutilisées depuis 2006 ; `07` VL seul ; `08` et `09` références inutilisées depuis 2006 ; `10` VU seul (PTAC de 1,5 à 3,5 t) ; `11` et `12` références inutilisées depuis 2006 ; `13` PL seul (PTAC > 3,5 t et ≤ 7,5 t) ; `14` PL seul > 7,5 t ; `15` PL > 3,5 t avec remorque ; `16` tracteur routier seul ; `17` tracteur routier avec semi-remorque ; `18` et `19` références inutilisées depuis 2006 ; `20` engin spécial ; `21` tracteur agricole ; `30` scooter < 50 cm³ ; `31` motocyclette > 50 cm³ et ≤ 125 cm³ ; `32` scooter > 50 cm³ et ≤ 125 cm³ ; `33` motocyclette > 125 cm³ ; `34` scooter > 125 cm³ ; `35` quad léger ≤ 50 cm³ ; `36` quad lourd > 50 cm³ ; `37` autobus ; `38` autocar ; `39` train ; `40` tramway ; `41` 3RM ≤ 50 cm³ ; `42` 3RM > 50 cm³ et ≤ 125 cm³ ; `43` 3RM > 125 cm³ ; `50` EDP à moteur ; `60` EDP sans moteur ; `80` VAE ; `99` autre véhicule. |
| `obs` | Obstacle fixe heurté : `-1` non renseigné ; `0` sans objet ; `1` véhicule en stationnement ; `2` arbre ; `3` glissière métallique ; `4` glissière béton ; `5` autre glissière ; `6` bâtiment, mur, pile de pont ; `7` support de signalisation ou poste d'appel d'urgence ; `8` poteau ; `9` mobilier urbain ; `10` parapet ; `11` îlot, refuge, borne haute ; `12` bordure de trottoir ; `13` fossé, talus, paroi rocheuse ; `14` autre obstacle fixe sur chaussée ; `15` autre obstacle fixe sur trottoir ou accotement ; `16` sortie de chaussée sans obstacle ; `17` buse-tête d'aqueduc. |
| `obsm` | Obstacle mobile heurté : `-1` non renseigné ; `0` aucun ; `1` piéton ; `2` véhicule ; `4` véhicule sur rail ; `5` animal domestique ; `6` animal sauvage ; `9` autre. |
| `choc` | Point de choc initial : `-1` non renseigné ; `0` aucun ; `1` avant ; `2` avant droit ; `3` avant gauche ; `4` arrière ; `5` arrière droit ; `6` arrière gauche ; `7` côté droit ; `8` côté gauche ; `9` chocs multiples (tonneaux). |
| `manv` | Manœuvre principale avant l'accident : `-1` non renseigné ; `0` inconnue ; `1` sans changement de direction ; `2` même sens, même file ; `3` entre deux files ; `4` marche arrière ; `5` à contresens ; `6` franchissement du terre-plein central ; `7` couloir bus même sens ; `8` couloir bus sens inverse ; `9` insertion ; `10` demi-tour sur chaussée ; `11` changement de file à gauche ; `12` changement de file à droite ; `13` déport à gauche ; `14` déport à droite ; `15` tourne à gauche ; `16` tourne à droite ; `17` dépasse à gauche ; `18` dépasse à droite ; `19` traverse la chaussée ; `20` manœuvre de stationnement ; `21` manœuvre d'évitement ; `22` ouverture de porte ; `23` arrêté (hors stationnement) ; `24` en stationnement (avec occupants) ; `25` circule sur trottoir ; `26` autres manœuvres. |
| `motor` | Type de motorisation : `-1` non renseigné ; `0` inconnue ; `1` hydrocarbures ; `2` hybride électrique ; `3` électrique ; `4` hydrogène ; `5` humaine ; `6` autre. |
| `occutc` | Nombre d'occupants dans le transport en commun. |

## 5. Fichier `usagers`

Ce fichier décrit les personnes impliquées dans l'accident.

| Variable | Définition / modalités indiquées par l'ONISR |
|---|---|
| `Num_Acc` | Identifiant de l'accident. |
| `id_vehicule` | Identifiant unique du véhicule auquel l'usager est rattaché, y compris pour les piétons rattachés aux véhicules qui les ont heurtés. |
| `Num_Veh` | Identifiant alphanumérique du véhicule auquel l'usager est rattaché. |
| `place` | Place occupée par l'usager dans le véhicule. Le détail est présenté sous forme de schéma à la page 11 du document ONISR. La valeur `10` correspond au piéton (non applicable). |
| `catu` | Catégorie d'usager : `1` conducteur ; `2` passager ; `3` piéton. |
| `grav` | Gravité des blessures de l'usager : `1` indemne ; `2` tué ; `3` blessé hospitalisé ; `4` blessé léger. |
| `sexe` | Sexe de l'usager : `1` masculin ; `2` féminin. |
| `an_nais` | Année de naissance de l'usager. |
| `trajet` | Motif du déplacement : `-1` non renseigné ; `0` non renseigné ; `1` domicile-travail ; `2` domicile-école ; `3` courses-achats ; `4` utilisation professionnelle ; `5` promenade-loisirs ; `9` autre. |
| `secu1`, `secu2`, `secu3` | À partir de 2019, variables de présence et d'utilisation des équipements de sécurité. Modalités indiquées : `-1` non renseigné ; `0` aucun équipement ; `1` ceinture ; `2` casque ; `3` dispositif enfants ; `4` gilet réfléchissant ; `5` airbag (2RM/3RM) ; `6` gants (2RM/3RM) ; `7` gants + airbag (2RM/3RM) ; `8` non déterminable ; `9` autre. |
| `locp` | Localisation du piéton : `-1` non renseigné ; `0` sans objet ; `1` sur chaussée à plus de 50 m du passage piéton ; `2` sur chaussée à moins de 50 m du passage piéton ; `3` sur passage piéton sans signalisation lumineuse ; `4` sur passage piéton avec signalisation lumineuse ; `5` sur trottoir ; `6` sur accotement ; `7` sur refuge ou BAU ; `8` sur contre-allée ; `9` inconnue. |
| `actp` | Action du piéton : `-1` non renseigné ; `0` non renseigné ou sans objet ; `1` se déplaçant dans le sens du véhicule heurtant ; `2` se déplaçant en sens inverse ; `3` traversant ; `4` masqué ; `5` jouant-courant ; `6` avec animal ; `9` autre ; `A` monte/descend du véhicule ; `B` inconnue. |
| `etatp` | Précise si le piéton accidenté était seul ou non : `-1` non renseigné ; `1` seul ; `2` accompagné ; `3` en groupe. |

## 6. Points de vigilance pour notre étude

### 6.1 Ne pas confondre `grav` et une gravité calculée au niveau accident

Dans le fichier `usagers`, `grav` décrit la gravité des blessures **d'un usager**. Un accident peut donc avoir plusieurs valeurs de `grav`, selon les personnes impliquées.

Pour construire une cible au niveau accident, il faudra définir explicitement une règle d'agrégation. Par exemple, une cible binaire « accident avec au moins un usager tué » pourrait être construite à partir de `grav == 2`, après agrégation par `Num_Acc`. Cette règle est un choix de modélisation du projet, et non une variable directement fournie dans le fichier `caracteristiques`.

### 6.2 Évolutions entre les années

- Le document indique une évolution de la base en 2019 : nouvelles modalités et nouvelles variables.
- La qualification de blessé hospitalisé à partir de 2018 n'est pas comparable directement aux années précédentes.
- Les variables `secu1`, `secu2`, `secu3` décrites dans le document correspondent à l'organisation à partir de 2019. Le fichier 2005 observé dans notre projet contient une variable `secu` unique : sa définition détaillée et ses modalités historiques doivent être vérifiées dans le guide de codification correspondant à 2005.
- Certaines variables décrites dans le document, comme `vma`, `id_vehicule` ou `motor`, peuvent être absentes des fichiers de certaines années. Ne pas les créer artificiellement.

### 6.3 Données manquantes et valeurs particulières

L'ONISR précise que les cellules vides, `0` ou `.` peuvent signaler une information non renseignée ou sans objet. Les valeurs doivent être analysées variable par variable. Conserver les fichiers bruts inchangés et réaliser les corrections dans des données intermédiaires.

### 6.4 Qualité des données

L'ONISR précise que la base publiée est une base brute qui n'a pas été corrigée des erreurs de saisie. Les contrôles de doublons, de clés, de valeurs manquantes, de cohérence et de modalités font donc partie du travail de préparation.

## 7. Correspondance avec les fichiers 2005 déjà explorés

Les fichiers 2005 chargés dans le notebook comportent notamment :

- `caracteristiques` : `Num_Acc`, `an`, `mois`, `jour`, `hrmn`, `lum`, `agg`, `int`, `atm`, `col`, `com`, `adr`, `gps`, `lat`, `long`, `dep`.
- `lieux` : `Num_Acc`, `catr`, `voie`, `v1`, `v2`, `circ`, `nbv`, `pr`, `pr1`, `vosp`, `prof`, `plan`, `lartpc`, `larrout`, `surf`, `infra`, `situ`, `env1`.
- `vehicules` : `Num_Acc`, `senc`, `catv`, `occutc`, `obs`, `obsm`, `choc`, `manv`, `num_veh`.
- `usagers` : `Num_Acc`, `place`, `catu`, `grav`, `sexe`, `trajet`, `secu`, `locp`, `actp`, `etatp`, `an_nais`, `num_veh`.

**Écarts à documenter :**
- Le document ONISR 2005–2020 décrit `id_vehicule` et `Num_Veh`, alors que les fichiers 2005 explorés utilisent `num_veh` et ne contiennent pas `id_vehicule`.
- Le document décrit `secu1`, `secu2`, `secu3` à partir de 2019, alors que le fichier 2005 utilise `secu`.
- Le document décrit `motor` et `vma`, qui ne figurent pas dans les quatre fichiers 2005 explorés.
- Le document décrit `vosp`, mais pas `env1`, présent dans le fichier `lieux` 2005. La définition de `env1` reste à compléter à partir d'une documentation historique adaptée.
- Le document ne fournit pas dans son texte une définition détaillée de la variable `gps` présente dans notre fichier `caracteristiques` 2005. La documentation géographique complémentaire de l'ONISR pourra être utilisée pour ce champ.

## 8. Référence

ONISR, *Description des bases de données annuelles des accidents corporels de la circulation routière – Années de 2005 à 2020*, 10 novembre 2021, document PDF fourni dans le cadre du projet.

Document complémentaire déjà identifié : ONISR, *Informations sur la localisation des accidents corporels de la circulation sur 5 années – France métropolitaine*, 17 novembre 2011. Cette documentation complémentaire porte principalement sur les champs de localisation et ne remplace pas le présent dictionnaire.
