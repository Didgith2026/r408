# R408WEB – Formation à la prévention des risques liés au travail en hauteur

Version web du logiciel WinDev **EDUCR408WIN03** : les mêmes écrans, les mêmes questions et les mêmes règles, dans une page HTML/CSS/JavaScript sans serveur ni installation. Le site est prêt pour **GitHub Pages**.

## Contenu

| | |
|---|---|
| `index.html` | la page unique : accueil, menu, introduction du module, question, aide, fin |
| `css/style.css` | la mise en forme (scène de 1280 × 800 mise à l'échelle de l'écran) |
| `js/app.js` | le moteur du questionnaire |
| `js/acces.js` | les codes d'accès des élèves (empreintes), produit par l'espace formateur |
| `js/data.js` | **les données** : 28 modules, 376 questions (image, aide, position des boutons, bonne réponse) |
| `img/` | les 731 images utilisées (écrans PowerPoint, aides, boutons), 57 Mo |
| `outils/` | les scripts qui ont produit `data.js` (voir plus bas) |

## Règles du jeu (identiques au logiciel)

- **L'ordre des questions est tiré au hasard** à chaque début de module : deux élèves, ou deux essais du même élève, n'ont pas le même ordre. Les numéros dessinés sur les écrans (porte-documents à gauche, « 6 / 17 » en bas à droite) sont recouverts par le vrai rang de la question.
- L'ordre des réponses ne change pas : le texte des réponses fait partie de l'image de l'écran.
- Mauvaise réponse : point **jaune**, le bouton se grise. Il est possible de réessayer.
- Bonne réponse : point **vert**, puis le bouton « + » mène à la question suivante.
- Quand il ne reste que la bonne réponse, elle s'affiche d'elle-même.
- Le bouton « Besoin d'aide » ouvre l'écran d'explication, qui n'est plus disponible une fois la question terminée.
- Fin du module : **TOP !** pour 0 erreur, **COOL !** pour 1, **BOF !** pour 2, au-delà **DOMMAGE ! IL FAUT RECOMMENCER**.
- Le dernier score de chaque module est gardé **au nom de l'élève** dans le navigateur de l'appareil (`localStorage`). Rien n'est envoyé sur Internet.
- Au clavier : **A**, **B** ou **C** pour répondre, **Entrée** pour continuer, **Échap** pour fermer l'aide.

## Code d'accès à la formation (créé et donné par le formateur)

Les élèves doivent taper un code pour entrer dans la formation (écran « Code d'accès », juste après **ENTRER**). Le formateur crée et gère ces codes lui-même.

**Côté formateur**
1. Accueil → **🔒 Espace formateur** → code formateur → bouton **🔑 Codes d'accès**.
2. Remplir **Classe ou groupe** (facultatif, sert aussi de classe pré-remplie à l'élève), éventuellement **Code** (sinon un code du type `HJCA-S558-K7QD` est tiré au hasard) et **Valable jusqu'au** (facultatif), puis **＋ Créer le code**. On peut créer un code par classe ou par session.
3. Le code apparaît en clair dans le tableau (bouton **Copier**), avec l'état **À publier**. Donnez-le à vos élèves.
4. **Le code ne marche pour les élèves qu'après cette étape.** Le bandeau en haut du tableau indique l'état réel : **orange** = des modifications ne sont pas encore en ligne, **vert** = tout est en ligne, **rouge** = impossible de vérifier (pas de connexion). Il relit le site publié toutes les 10 secondes et passe au vert tout seul. Procédure : cliquer sur **📋 Copier le contenu**, puis **double-cliquer sur `Publier sur GitHub.bat`** (dossier `R408WEB`). Ce fichier lit le presse-papiers (sinon le dernier `acces*.js` du dossier Téléchargements), affiche la liste de ce qui va partir (codes ajoutés/retirés, fichiers modifiés) et demande **O/N** ; puis il envoie sur GitHub, suit la construction du site et **contrôle en ligne, fichier par fichier,** que la version publiée est bien la vôtre : il affiche « ✔ EN LIGNE ET VÉRIFIÉ » (en général 30 à 90 secondes). Il publie aussi toutes les autres modifications du site (code, images). Si le délai dépasse 5 minutes, il le dit : relancer le fichier ne fait alors que vérifier. Options en ligne de commande : `-SansPublier` (essai, ne touche à rien), `-VerifierSeulement`, `-Oui` (sans question). Le bouton **⬇ télécharger acces.js** reste possible, mais certains navigateurs bloquent les téléchargements `.js`.
5. **Retirer** un code (puis refaire l'étape 4) le rend inutilisable : même un élève qui l'avait déjà saisi doit en retaper un autre. Un code dont la date est dépassée est refusé automatiquement (« expiré »). Le fichier `acces.js` est relu à chaque visite avec une adresse unique : aucun cache ne retarde l'effet au-delà de la construction du site par GitHub.

**Côté élève** : il tape le code une seule fois par appareil (la saisie accepte minuscules, majuscules et tiret). Il n'a plus à le retaper tant que le code reste en ligne et valable. Après 5 codes faux, la saisie est bloquée 15 secondes.

À savoir :
- **Aucun code en ligne = accès libre** (c'est l'état de départ, `js/acces.js` est vide). Le contrôle s'active dès qu'un premier code est publié.
- Le site ne contient que les **empreintes SHA-256** des codes, jamais les codes. Les codes en clair ne sont connus que du navigateur du formateur (sur le poste où il les a créés). Sur un autre poste, un code créé ailleurs apparaît comme « inconnu sur ce poste » : il fonctionne toujours, et le bouton **Saisir le code** permet de le retaper pour qu'il s'affiche (le site vérifie qu'il correspond bien à la ligne).
- Comme pour le code formateur, c'est un **verrou, pas une sécurité forte** : le site est statique, et les images restent accessibles à qui connaît leur adresse. Il empêche l'élève ou le passant d'entrer dans la formation sans le code.

## Élèves, bilans et récapitulatif du formateur

> **Envoi automatique des résultats (facultatif)** : voir [GUIDE_GOOGLE_SHEETS.md](GUIDE_GOOGLE_SHEETS.md). Une fois branché sur une feuille Google, les résultats des élèves arrivent tout seuls dans le récapitulatif (bouton **☁ Recharger**) ; sans cela, le principe ci-dessous (bilans CSV à importer) reste valable.

**Côté élève**
- Après **ENTRER**, l'élève tape son nom, son prénom et, s'il le veut, sa classe. Sur un poste partagé, les élèves déjà venus apparaissent : un clic sur son nom suffit.
- Ses scores sont rangés à son nom : dernier essai, meilleur essai, nombre d'essais et date.
- Le bouton **📋 Mon bilan** affiche ses résultats. **⬇ Télécharger mon bilan (Excel)** produit un fichier `bilan_R408_NOM_Prénom_date.csv`, que l'élève remet au formateur (ENT, mail, clé USB…).
- **◀ Changer d'élève** permet de passer au suivant.

**Côté formateur**
- Sur l'écran d'accueil, cliquer sur **🔒 Espace formateur**, puis taper le code d'accès (majuscules ou minuscules, peu importe). Le code n'est pas écrit dans ce fichier : le formateur le connaît. Le site ne contient que son **empreinte SHA-256**, dans `EMPREINTE_CODE` au début de `js/app.js`, et on ne peut pas retrouver le code à partir de cette empreinte.
- **Changer le code** : calculer l'empreinte du nouveau code avec cette commande PowerShell, en remplaçant `NOUVEAU-CODE` par le code choisi :

      $c = "NOUVEAU-CODE".ToUpper(); -join ([Security.Cryptography.SHA256]::Create().ComputeHash([Text.Encoding]::UTF8.GetBytes($c)) | % { $_.ToString('x2') })

  Coller ensuite le résultat (64 caractères) à la place de l'ancienne valeur de `EMPREINTE_CODE`, puis publier le site.
- Pour une vraie sécurité, il faudrait un serveur. Ici, le verrou empêche les élèves d'ouvrir le tableau, ce qui suffit, puisque les résultats sont de toute façon enregistrés sur l'appareil de chacun.
- Le **tableau récapitulatif** donne une ligne par élève et une colonne par module : les 9 modules de Législation en bleu, puis ceux de Technologie. Chaque case indique le nombre d'erreurs au dernier essai : vert pour 0, jaune pour 1 ou 2, rouge à partir de 3. Le survol d'une case donne le détail.
- **📂 Importer des bilans élèves** : sélectionnez d'un coup tous les fichiers `.csv` reçus. Ils sont fusionnés dans le tableau, et pour chaque module c'est le résultat le plus récent qui est gardé.
- **⬇ Exporter tout (Excel)** : produit `recapitulatif_R408_date.csv` avec une ligne par élève et par module (nom, classe, module, justes, erreurs, appréciation, meilleur essai, essais, date). Le fichier s'ouvre directement dans Excel ou LibreOffice.
- **Effacer les données du poste** : supprime tous les élèves enregistrés sur cet appareil. Pensez à exporter avant.

**Selon la façon d'utiliser le site**
- **PC partagé ou clé USB** : tous les élèves sont enregistrés sur le même appareil. Le formateur ouvre l'espace formateur sur ce poste et voit tout le monde, sans import.
- **Internet ou serveur, chaque élève sur son appareil** : les résultats restent sur l'appareil de l'élève. Chacun télécharge son bilan et l'envoie, puis le formateur importe tous les fichiers.

## Le site en ligne

- Adresse du site : **https://didgith2026.github.io/r408/**
- Dépôt GitHub : https://github.com/Didgith2026/r408

**Mettre à jour le site après une modification** (correction de `data.js`, nouvelle image…) : dans un terminal ouvert dans le dossier `R408WEB`, lancer ces trois commandes. Le site en ligne est à jour une à deux minutes plus tard. Si vous avez modifié `app.js`, `data.js` ou `style.css`, augmentez d'abord le numéro `?v=3` qui suit leur nom dans `index.html` (par exemple `?v=4`) : sans cela, les navigateurs risquent de garder l'ancienne version en mémoire.

    git add -A
    git commit -m "Correction des réponses"
    git push

## Publier sur GitHub Pages (première fois, déjà fait)

1. Créer un dépôt sur GitHub, par exemple `r408`.
2. Envoyer le **contenu** du dossier `R408WEB` à la racine du dépôt : `index.html` doit se trouver à la racine. Le dossier `outils` peut être laissé de côté.
3. Dans le dépôt, ouvrir **Settings → Pages**, choisir *Deploy from a branch*, puis la branche `main` et le dossier `/ (root)`.
4. Après une minute environ, le site est en ligne à l'adresse `https://<votre-compte>.github.io/r408/`.

GitHub respecte les majuscules et les minuscules des noms de fichiers. Les noms dans `data.js` correspondent exactement aux fichiers de `img/` : il ne faut pas les renommer.

Pour tester sur le PC avant de publier, servir le dossier avec un petit serveur local, par exemple avec la commande suivante, puis ouvrir `http://localhost:8000` :

    python -m http.server 8000

Le double-clic sur `index.html` fonctionne aussi dans la plupart des navigateurs.

## D'où viennent les données

Les fichiers `.wdw` de WinDev sont compressés et ne sont pas lisibles. Les données ont été retrouvées de deux façons.

- **19 modules « Technologie »** (262 questions) : ils viennent de la version Android `EXE\Application Android\EDUCR408TAB03.apk` (septembre 2021). Son code Java, généré par WinDev, donne pour chaque fenêtre l'image affichée, la position et la lettre des boutons, le bouton qui ajoute un point vert (la bonne réponse), la fenêtre d'aide et la fenêtre suivante. Les réponses sont donc exactement celles du logiciel de 2021.
- **9 modules « Législation »** (114 questions) : Histoire des techniques, Bases réglementaires, Acteurs externes, Acteurs internes, Obligations constructeurs, Responsabilités juridiques, Dispositions légales, Coût et conséquences des AT, Familles de risques. Ces modules ont été ajoutés après la version Android. L'enchaînement des fenêtres et les aides viennent du cache de compilation du projet (`EDUCR408WIN03.cpl`), mais **la bonne réponse a été choisie en lisant chaque écran et son aide**.

## À vérifier par le formateur

- **Les 114 réponses des modules Législation**, à repasser une fois chacun. Le plus simple est de faire le module en répondant juste à chaque question. Si le logiciel signale une erreur, corriger le chiffre `ok` de la question dans `js/data.js` (0 = A, 1 = B, 2 = C).
- **AI22**, « Le droit d'alerte et de retrait » (Acteurs internes, question 22) : c'est le seul vrai doute. La réponse C (« … vous devez abandonner le chantier ») a été retenue, mais l'aide ne tranche pas clairement entre A et C. Cette question porte la marque `"v": 1` dans `data.js`.
- **AE1** : dans le logiciel, le bouton d'aide ouvrait l'aide du module « Accès » (`FEN_ACAIDE1`), ce qui semble être une erreur de copier-coller. La version web affiche `AEAIDE1` (inspecteur du travail).
- **DL13** (médicaments) : aucune image d'aide n'a été trouvée, donc le bouton d'aide est masqué.
- Les **vidéos** (`Accident.avi`, `ECHAF.avi`, 45 à 66 Mo) ne sont pas reprises. Les navigateurs ne lisent pas le format AVI. Il faudrait les convertir en MP4 ou les déposer sur une plateforme vidéo.
- Les **titres et icônes du menu Législation** ont été repris des écrans d'introduction. Les icônes ont été choisies parmi les images du projet.

## Modifier une question

Dans `js/data.js`, une question ressemble à ceci :

    {"f": "FEN_AA1", "i": "FAA1.JPG", "a": "FAAAIDE1.JPG", "b": [[1000, 200], [1000, 282]], "ok": 1}

- `f` : nom de la fenêtre WinDev d'origine (repère seulement).
- `i` : image de la question. `a` : image d'aide, ou `null` s'il n'y en a pas.
- `b` : positions (x, y) des boutons A, B, C dans l'écran de 1280 × 800.
- `ok` : bonne réponse (0 = A, 1 = B, 2 = C).

Pour **remplacer un écran**, il suffit de déposer la nouvelle image dans `img/` sous le même nom. Pour **ajouter une question**, copier une ligne, changer l'image et `ok`, puis ajouter l'image dans `img/`.

## Outils (`outils/`)

- `extraire_apk.py classes.dex fen.json` : lit le code de l'APK et en tire toutes les fenêtres.
- `modules_depuis_apk.py fen.json modules_apk.json` : reconstitue les modules et leurs questions.
- `build_web.py modules_apk.json <dossier EDUCR408WIN03> <dossier R408WEB>` : ajoute les modules Législation (réponses inscrites dans le script), écrit `js/data.js` et copie les images.

Ces scripts ne sont utiles que pour tout régénérer. Pour une simple correction, il suffit de modifier `data.js` directement.
