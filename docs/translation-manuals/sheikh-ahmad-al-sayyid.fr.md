# Profil de traduction et de translittération : cheikh Ahmad al-Sayyid (français)

Ce profil est la version française de `sheikh-ahmad-al-sayyid.md`, qui reprend le manuel de
l’utilisateur *Translation & Transliteration Manual: Sheikh Ahmad Al-Sayed’s Works*. Les règles
anglaises y sont remplacées par ce que font réellement les cinq traductions françaises publiées par
la Librairie Al Bayyinah :

| Sigle | Livre | Édition |
|---|---|---|
| HER | *Vivre l’héritage de la prophétie* (al-Minhâj min mîrâth al-nubuwwa) | 2026 — **référence prioritaire** |
| BOU | *La boussole du réformateur* | 2025 |
| GEN | *À la génération montante* | 2024 |
| LUT | *La lutte contre la futilité* | 2024 |
| VER | *Les vertus de l’Islam* | 2022 |

Quand les livres divergent, **HER l’emporte**. Un rendu suivi de « (proposé) » ne figure dans aucun
des cinq livres : c’est une proposition à valider. Le lexique complet est dans
`data/glossary.fr.json` ; ses preuves sont dans `data/glossary-seed-notes.fr.md`.

## Portée et priorité

Appliquer ce profil aux œuvres écrites, prononcées ou signées par le cheikh Ahmad Ibn Yûsuf
al-Sayyid (أحمد السيد) lorsque la langue cible est le français : livres, cours, publications et
contenus qui lui sont explicitement attribués. Confirmer l’auteur ou l’orateur d’après la source ou
les consignes de l’utilisateur ; en cas de doute, demander ou signaler plutôt que supposer.

Pour ses œuvres, ce profil l’emporte sur le style maison générique, les notes de série et le
glossaire partagé. Appliquer la terminologie propre à l’auteur dans le run, sans modifier le
glossaire partagé pour autant. Les exigences du pipeline (recherche, marqueurs, minutage,
vérification) restent obligatoires. Ne jamais modifier un texte sacré issu des jeux de données pour
le plier à une règle de style.

## Fixed terminology

Les rendus de ces tableaux sont imposés. L’article (le, la, les) se met selon la phrase ; il n’est
pas écrit dans le tableau pour que la vérification automatique reconnaisse aussi « des traditions
divines » ou « de la génération montante ».

| Arabe | Français imposé |
|---|---|
| أحمد السيد | Ahmad Ibn Yûsuf al-Sayyid (couverture de HER : Ahmad al-Sayyid) |
| مرجعية الوحي | Révélation comme référence (HER : « affermir la Révélation comme référence ») |
| الوحي | Révélation (toujours avec l’article et la majuscule : la Révélation) |
| مركزي | central ; question centrale (selon le contexte ; BOU : « principes centraux ») |
| مركزة المركزيات | centralité des axes centraux (titre cité dans BOU) |
| السنن الإلهية | traditions divines (BOU) |
| الجيل الصاعد | génération montante (titre de GEN) |
| صناعة المصلحين | formation des réformateurs (BOU) |
| البناء | construction (BOU : « exigences de l’étape actuelle en matière de construction ») |
| العطاء | contribution (proposé) |
| التدريب العطائي | entraînement à la contribution (proposé) |
| المحكمات | vérités formelles (muhkamât, GEN) ; textes clairs (muhkam, BOU) |
| المتشابهات | textes équivoques (mutashâbih, BOU) |
| الرباني | rabbânî (BOU) ; voué au Seigneur (HER, pluriel : hommes voués au Seigneur, rabbâniyyûn) |
| فقه الأولويات | jurisprudence des priorités (BOU) |
| التجارب الإصلاحية | expériences réformatrices (BOU) |
| التيارات | courants (BOU) |
| الثقافة المعيارية لدى المصلحين | culture normative des réformateurs (proposé) |
| المنهج الإصلاحي | méthode réformatrice (HER) ; méthodologie réformatrice (BOU) |
| التنزيل على الواقع | application à la réalité (proposé ; BOU : « mise en pratique concrète ») |
| مبدأ التدرج | principe de progressivité (proposé ; BOU : « la progression des étapes ») |
| الورع | scrupule religieux (proposé, wara‘) |
| المرحلة | étape actuelle (BOU : « les exigences de l’étape actuelle ») |

| Titre arabe | Titre français imposé |
|---|---|
| بوصلة المصلح | *La Boussole du réformateur* |
| خارطة الثغور | *La Carte des fronts* |
| سبيل المصلحات | *La Voie des réformatrices* (proposé) |
| المنهاج من ميراث النبوة | *Vivre l’héritage de la prophétie* (titre publié ; BOU disait « La Voie issue de l’héritage prophétique ») |
| القبس الوهاج في تلخيص شرح المنهاج | *Al-Qabas al-wahhâj : résumé de l’explication d’al-Minhâj* (proposé) |
| سوية المؤمن | *L’Équilibre du croyant* (BOU) |
| السنن الإلهية وأثرها في فهم الواقع والعمل الإصلاحي | *Les Traditions divines et leur impact sur la compréhension de la réalité et l’action réformatrice* (proposé, sur le modèle du titre suivant) |
| السنن الإلهية وأثرها في الإصلاح | *Les Traditions divines et leur impact sur la réforme* (BOU) |
| أنوار الأنبياء | *Lumières des Prophètes* (BOU) |
| معالجة القرآن لنفوس المصلحين | *Le Remède du Coran pour les âmes des réformateurs* (BOU) |
| السيرة النبوية للمصلحين | *La Biographie prophétique pour les réformateurs* (BOU) |
| مركزيات الإصلاح | *Les Axes de la réforme* (BOU) |

Dans les livres uniquement, entourer chaque occurrence de ces rendus et titres de
`[génération montante]{.mark}` (règles dans `templates/book-translator.md`) : ils apparaissent en
jaune dans la copie Word/Google Docs pour que les relecteurs n’y touchent pas, et la même formulation
sert dans tous les livres. Pour un livre, indiquer
`"fixed_terms": "docs/translation-manuals/sheikh-ahmad-al-sayyid.fr.md"` dans les métadonnées
`book` du glossaire du run. Une ligne ajoutée à ces tableaux s’impose à tous les livres suivants. Ne
rien marquer dans les cours, publications ou scripts vidéo.

Dans un livre, à la première occurrence de **مرجعية الوحي**, ajouter une courte note :
« C’est-à-dire le Coran et la Sunna comme référence ultime (NDT). » (proposé). Ne pas la répéter
ensuite. Dans un format qui ne peut pas porter de notes, signaler la note demandée à l’utilisateur
au lieu d’ajouter un appareil savant.

Quand un rendu propre à l’auteur contredit une valeur du glossaire partagé, utiliser le rendu
ci-dessus pour ses œuvres et noter ce choix dans le `DISPATCH.md` du run ou son glossaire local.

## Translittération

Convention des livres Al Bayyinah (à la française, plus légère que l’IJMES du manuel anglais) :

- Voyelles longues avec accent circonflexe : â, î, û (Mûsâ, Yûsuf, al-Bukhârî, Ramadân). Voyelles
  brèves sans signe.
- ‘ pour le ‘ayn (Mas‘ûd, ‘Alî, ‘Âisha) et ’ pour la hamza (Abû al-Dardâ’, al-anbiyâ’) ; pas de
  hamza initiale.
- Pas de points souscrits : h, s, t, d, z simples (Sahîh, Hudhayfa, al-Tabarî).
- Article `al-` jamais assimilé (al-Tirmidhî, al-Sa‘dî) ; `Al-` en début de phrase ou de note
  (« Al-Bukhârî n° 26 »). Contractions wal-, bil-, lil-, fil- (al-Tahrîr wal-tanwîr,
  lil-jîl al-sâ‘id).
- Tâ’ marbûta : `-a` (Abû Hurayra, Fâtima, rabbâniyya) ; `-at` à l’état construit
  (Khâritat al-thughûr, Sawiyyat al-mu’min).
- Consonnes doublées écrites deux fois (Muhammad, al-Shâfi‘î) ; nisba en `-î`, abstraits en
  `-iyya`.
- Noms : « Ibn » toujours en toutes lettres et avec majuscule (‘Abd Allah Ibn ‘Amr, ‘Umar Ibn
  al-Khattâb) ; « bint » pour « fille de » (Fâtima bint Qays) ; composés : Abû Bakr, Umm Kulthûm,
  ‘Abd al-Rahmân, ‘Abd Allah (pas « Abdullah »).
- Prophètes sous leur nom arabe : Mûsâ, ‘Îsâ (« ‘Îsâ fils de Maryam »), Ibrâhîm, Nûh, Yûsuf,
  Jibrîl ; mais Pharaon. Lieux avec forme française établie : La Mecque, Médine, Jérusalem, Damas,
  la Syrie, l’Abyssinie.
- Mots entrés dans l’usage français, sans italique ni signes : Allah, Coran, hadith(s), Sunna,
  charia, djihad, imam, cheikh, islam/Islam, zakât et Ramadân (avec circonflexe dans les livres).
- Termes techniques translittérés en italique et en minuscules : *tazkiya*, *muhkamât*, *ijtihâd*,
  *rabbâniyya*, *jâhiliyya*, *tâghût*. Au premier emploi : rendu français puis translittération
  entre parenthèses — « la purification de l’âme (*tazkiya*) », « l’évocation d’Allah (*dhikr*) ».
- Titres arabes translittérés : majuscule au premier mot et aux noms propres seulement
  (*Markaziyyât al-islâh*, *Riyâd al-sâlihîn*). Au premier emploi, titre français entre
  parenthèses, en romain : *Khâritat al-thughûr* (La Carte des fronts).
- Majuscules propres aux livres (HER) : l’Islam, la Révélation, la Sunna, le Livre d’Allah, les
  Compagnons, les Prophètes, les Messagers ; « islamique » reste en minuscule.
- En cas de doute sur un terme ou un nom, le signaler plutôt que choisir en silence.

## Mise en forme et nombres

- Orthographe et typographie françaises : guillemets « » avec espaces insécables, “ ” pour une
  citation à l’intérieur d’une citation ; espace avant : ; ? ! ; points de suspension « … ».
- Titres d’ouvrages, revues et journaux en italique ; titres de chapitres, d’articles et travaux
  inédits en romain entre guillemets « ».
- Nombres : en lettres jusqu’à cent dans le texte courant, en chiffres pour les dates, pourcentages,
  pages et références. Conserver les chiffres exigés dans les références coraniques et de hadith,
  les métadonnées, le minutage des sous-titres et les champs vérifiés automatiquement.
- Dates : ère commune par défaut ; date hégirienne sous la forme « 546 H » ou « m. 365 H. »
  (VER : « Mort en 546 de l’Hégire », « (m. 365 H.) »).
- Références coraniques : (sourate : verset) avec espaces autour du deux-points, trait d’union pour
  un passage : (8 : 62), (42 : 52-53) ; plusieurs versets : (54 : 17, 22, 32, 40).
- Références de hadith (HER) : juste après le hadith, « Al-Bukhârî n° 26 et Muslim n° 83. » ; pour
  un autre recueil ou avec un jugement : « Rapporté par al-Tirmidhî n° 2616, qui dit : « hadith
  fiable authentique ». » Dans les autres livres, en note : « Rapporté par al-Bukhârî n° 3 et Muslim
  n° 160. » Toujours « n° », jamais « no ».
- Grades de hadith : *sahîh* « authentique », *hasan* « fiable », *hasan sahîh* « fiable
  authentique », *da‘îf* « faible » ; « la chaîne de transmission est bonne » (LUT).
- Introduction d’un hadith (HER) : « Abû Hurayra (qu’Allah l’agrée) rapporte que le Messager
  d’Allah ﷺ a dit : « … » ».
- Notes du traducteur terminées par « (NDT) » (HER).
- Pour les livres, l’adjectif « coranique » s’écrit en minuscule (« les versets coraniques »).

## Honorifiques

Les livres imprimés utilisent des glyphes de police ; dans nos fichiers, on écrit :

- ﷺ après « le Prophète », « le Messager d’Allah » ou « Muhammad » (glyphe `r` des livres).
- Formules attachées au nom d’Allah (سبحانه وتعالى, عز وجل, جل جلاله) : « Allah le Très-Haut »,
  « Allah, gloire et louange à Lui », « Allah, exalté soit-Il », « Allah Tout-Puissant » (formules
  attestées dans BOU, GEN et VER).
- Autres formules, traduites entre parenthèses ou entre tirets (VER : « al-Qaffâl — qu’Allah lui
  fasse miséricorde — ») :
  - Mûsâ (que la paix soit sur lui) — glyphe `u` ;
  - ‘Uthmân (qu’Allah l’agrée) — glyphes `t` (lui) et `z` (elle) ;
  - Ibn ‘Umar (qu’Allah les agrée) — glyphes `C` (eux deux) et `y` (eux) ;
  - Ibn Kathîr (qu’Allah lui fasse miséricorde) — glyphe `?`.
- Si le nom est déjà entre les parenthèses de l’auteur, ne pas imbriquer : joindre la formule par
  une virgule (« le Prophète, que la paix et le salut d’Allah soient sur lui »).
- Ces règles valent pour la prose traduite, pas pour le texte coranique ou les hadiths issus des
  jeux de données, qui restent mot pour mot.

## Citations coraniques et notes du traducteur

- Source : la traduction de Muhammad Hamidullah (édition `fra-muhammadhamidul` du jeu de données),
  telle que les livres Al Bayyinah la reprennent, légèrement retouchée. La récupérer dans le jeu de
  données ; ne jamais la remplacer, la mélanger, la paraphraser ou l’« améliorer ». Les retouches
  propres aux livres (ponctuation, majuscules, apostrophes typographiques) sont signalées, pas
  inventées.
- Forme : verset entre parenthèses avec espaces intérieures, puis la référence :
  ( Cherchez secours dans la patience et la prière. ) (2 : 45). Un mot arabe utile à l’argument peut
  être glosé entre parenthèses dans le verset, comme le font les livres : ( …afin que tu sois élevé
  (*tusna‘*) sous Mon regard ) (20 : 39).
- Verset complet en arabe et en français ; si l’auteur ne cite qu’un fragment, donner le verset
  entier et signaler que les mots manquants ont été ajoutés pour respecter le manuel. Dans les
  sous-titres de cours, garder les segments et le minutage prononcés et signaler tout problème de
  longueur ou de minutage au lieu de couper le verset.
- Si le texte exact ne peut pas être confirmé, ne pas deviner : écrire
  `[VERIFY: 2:255, texte Hamidullah requis]` et l’ajouter aux questions du traducteur. Le run reste
  soumis à la vérification normale.
- Si l’argument de l’auteur repose sur un mot, une racine, une forme grammaticale ou une formulation
  arabe que la traduction de Hamidullah ne fait pas voir, laisser le verset tel quel et ajouter une
  courte note commençant par « [Note du traducteur] » : le mot arabe translittéré et son sens, ce
  que la traduction française en masque, et le lien que fait l’auteur, sans exégèse personnelle ni
  avis. Les livres le font en fin de note par « (NDT) ».
- Ne pas ajouter de notes savantes dans un format qui ne peut pas les porter (sous-titres,
  publication sur les réseaux) ; signaler l’explication nécessaire à l’utilisateur.
