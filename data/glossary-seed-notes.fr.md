# Notes de construction du glossaire français (`glossary.fr.json`)

Ce fichier explique comment `data/glossary.fr.json` a été construit à partir de `data/glossary.json` (anglais), et sur quelles preuves reposent les conventions. Il sert à la relecture : chaque rendu marqué « proposé » doit être validé ou corrigé par l’utilisateur.

## Sources

Référence principale : les 5 traductions françaises publiées par la Librairie Al Bayyinah (Argenteuil) des livres d’Ahmad Ibn Yûsuf al-Sayyid. **En cas de désaccord entre les livres, *Vivre l’héritage de la prophétie* (HER) l’emporte** : c’est la référence la plus importante désignée par l’utilisateur.

| Sigle | Livre | Édition |
|---|---|---|
| HER | *Vivre l’héritage de la prophétie* (المنهاج من ميراث النبوة) | novembre 2026 — **prioritaire** |
| BOU | *La boussole du réformateur* | juillet 2025 |
| GEN | *À la génération montante* | juin 2024 |
| LUT | *La lutte contre la futilité* | avril 2024 |
| VER | *Les vertus de l’Islam* | 2e éd., septembre 2022 |

Le texte a été extrait des PDF ; les symboles de la police arabe sont devenus des lettres isolées (voir plus bas).

## Méthode

1. Reprise exacte des clés arabes de `glossary.json` (663 termes, 420 noms, 19 entrées de structure, `works` vide). La clé `english` devient `french`, y compris dans `senses` (dont le champ `context` est aussi traduit).
2. La translittération (`translit`) est réécrite selon la convention des livres (â/î/û, ‘, ’, -a final).
3. Pour chaque terme, recherche dans le texte des 5 livres du rendu français ou de la translittération employés par le traducteur ; quand le livre fournit un rendu, il est repris tel quel.
4. Sinon, rendu proposé dans le même registre (vocabulaire des livres, termes techniques gardés en translittération entre parenthèses quand ils le sont dans les livres).
5. Vérification automatique : chaque rendu a été recherché dans le texte des livres (voir les listes en fin de fichier).

## Conventions et preuves

Les citations font moins de 15 mots ; le sigle indique le livre.

| Convention | Preuve |
|---|---|
| Voyelles longues â/î/û | BOU, page de titre : « Ahmad Ibn Yûsuf al-Sayyid » ; BOU : « Mûsâ u se consacra à éduquer les croyants » |
| ‘ pour le ‘ayn, ’ pour la hamza | BOU : « Ibn ‘Âshûr ? explique en commentaire de ce verset » ; HER : « Abû al-Dardâ’ t rapporte que le Prophète » |
| Pas de points diacritiques | BOU : « dans son Sahîh, d’après Abû Salama » |
| al- sans assimilation | BOU : « Tafsîr al-Sa‘dî, p. 564. » ; « Al-Tirmidhî n° 2685 » |
| tâ’ marbûta en -a | BOU : « hadith d’Abû Bakr al-Siddîq t » / « Abû Hurayra » ; GEN : « vis-à-vis de Fâtima z » |
| « Ibn » avec majuscule | BOU : « d’après ‘Abd Allah Ibn ‘Amr, qui rapporte » ; VER : « ‘Umar Ibn al- Khattâb, ‘Uthmân Ibn ‘Affân » |
| Prophètes sous leur nom arabe | BOU : « comme l’a dit ‘Îsâ fils de Maryam aux apôtres » |
| Titre translittéré + titre français | BOU : « Khâritat al-thughûr (La Carte des fronts) » ; LUT/GEN : « Muqâwamat al-tafâha (La Lutte contre la futilité) » |
| Terme technique entre parenthèses | BOU : « La purification (tazkiya) ne peut se parachever » ; GEN : « l’évocation d’Allah (dhikr) » |
| Citations entre « » | BOU : « Ô gens ! Vous récitez ce verset, mais vous… » |
| Versets entre ( ) + (sourate : verset) | BOU : « par Son secours et par les croyants ) (8 : 62) » |
| Référence de hadith (HER, prioritaire) | HER : « Al-Bukhârî n° 26 et Muslim n° 83. » juste après le hadith ; « Rapporté par al-Tirmidhî n° 2616, qui dit : « hadith fiable authentique ». » |
| Référence de hadith (autres livres) | BOU : « Rapporté par al-Bukhârî n° 3 et Muslim n° 160. » (en note) |
| Introduction du hadith | HER : « Abû Hurayra t rapporte que le Messager d’Allah r a dit » |
| Majuscules Islam / Révélation | HER : « fit triompher l’Islam » ; « affermir la Révélation comme référence » |
| Notes du traducteur | HER : « comme l’explique al-Nawawî ? (NDT) » |
| Grade de hadith | BOU : « C’est un hadith fiable authentique qui est gharîb. » ; LUT : « la chaîne de transmission est bonne » |
| Formules écrites en toutes lettres | BOU : « leur appellation, qu’Allah les agrée » ; VER : « al-Qaffâl — qu’Allah lui fasse miséricorde — » |
| Formules d’Allah | BOU : « Allah, gloire et louange à Lui, offrit une issue » ; « Allah le Très-Haut » |
| Lieux | BOU : « la voie du Prophète r à La Mecque puis à Médine » |

### Symboles de la police (lettres isolées dans le texte extrait)

| Lettre | Formule arabe | Équivalent à écrire | Exemple vérifié |
|---|---|---|---|
| `r` | صلى الله عليه وسلم | ﷺ | « le Prophète r » (≈ 270 fois) |
| `U` | عز وجل | « exalté soit-Il » ou rien | « la tradition d’Allah U veut » |
| `u` | عليه السلام | « que la paix soit sur lui » | « Mûsâ u », « Shu‘ayb u » |
| `t` | رضي الله عنه | « qu’Allah l’agrée » | « Abû Hurayra t », « ‘Alî t » |
| `z` | رضي الله عنها | « qu’Allah l’agrée » | « ‘Âisha z, la Mère des croyants » |
| `C` | رضي الله عنهما | « qu’Allah les agrée » | « d’Ibn ‘Umar C » |
| `y` | رضي الله عنهم | « qu’Allah les agrée » | « ‘Alî Ibn Abî Tâlib y » (les 4 califes) |
| `?` | رحمه الله | « qu’Allah lui fasse miséricorde » | « Ibn Kathîr ? », « L’imam Ibn ‘Atiyya ? » |

Attention : `a`, `y` et `?` sont aussi des mots ou ponctuations français ordinaires ; il faut regarder le contexte.

### Écarts entre les livres (choix faits)

- *Islam / islam* : HER (2026) et VER écrivent « l’Islam », BOU/GEN/LUT « l’islam » → **majuscule retenue** (HER l’emporte).
- *Révélation / révélation* : HER met la majuscule, BOU non → **« la Révélation »** (HER).
- *n° / no* : GEN a parfois « Muslim no 2408 » (extraction du symbole °) → « n° » retenu.
- Référence de hadith : HER place « Al-Bukhârî n° … et Muslim n° … » juste après le hadith et réserve « Rapporté par » aux autres recueils ; les autres livres mettent « Rapporté par … » en note → la forme de HER est retenue.
- *Madârij al-sâlikîn* : GEN « La voie des itinérants », VER « Le sentier des itinérants » → GEN (plus récent).
- *المنهاج من ميراث النبوة* : BOU « La Voie issue de l’héritage prophétique », titre publié « Vivre l’héritage de la prophétie » → titre publié.
- *المهاجرون / الأنصار* : les hadiths de HER gardent « les Ansâr » ; les versets (Hamidullah) et une citation d’al-Tabarî disent « les Émigrés et les Auxiliaires » → Muhâjirûn / Ansâr dans la prose, versets inchangés.

### Changements dus au 5e livre (HER)

- الوحي « la Révélation » ; مرجعية الوحي « la Révélation comme référence » ; مركزية الوحي « la centralité de la Révélation ».
- الرباني « les hommes voués au Seigneur (rabbâniyyûn) » — HER : « soyez des hommes voués au Seigneur (rabbâniyyûn) ».
- المقام المحمود « la station glorieuse » ; الوسيلة « la wasîla » — HER : « accorde-lui la wasîla et ressuscite-le à la station glorieuse ».
- حسن الظن / سوء الظن « la bonne / mauvaise opinion d’Allah » — HER : « sans avoir une bonne opinion d’Allah ».
- الشيطان « le Diable (Satan) » — HER : « ne suivez pas les pas du Diable ».
- التدافع « la tradition divine du conflit entre la vérité et le faux » — BOU : « la tradition divine qui décrète la perpétuité du conflit ».
- Toutes les valeurs : « islam » → « Islam », « révélation » → « Révélation ».

### Manuel anglais (Google Doc) et manuel du dépôt

Le texte du Google Doc *Translation & Transliteration Manual: Sheikh Ahmad Al-Sayed’s Works* recouvre `docs/translation-manuals/sheikh-ahmad-al-sayyid.md` : mêmes tableaux de terminologie et de titres, mêmes règles de translittération (IJMES), d’honorifiques et de citations coraniques (Saheeh International). Le fichier du dépôt ajoute seulement les consignes du pipeline (marques `{.mark}`, `fixed_terms`, `quran_adjective`). Sa version française est `docs/translation-manuals/sheikh-ahmad-al-sayyid.fr.md`.
- *Sunna* (jamais « Sunnah »), *hadith* / *hadiths* (sans accent circonflexe en français courant ; « hadîth » seulement dans les titres translittérés), *charia* (minuscule).

## Rendus repris des livres (vérifiés à la main)

| Terme arabe | Rendu retenu | Preuve |
|---|---|---|
| السنن الإلهية | les traditions divines | BOU : « construire une vision correcte des traditions divines » |
| الشبهات (dogme) | les équivoques | BOU : « La propagation massive des équivoques et des idées contraires » |
| التزكية | la purification de l’âme (tazkiya) | BOU : « La purification (tazkiya) ne peut se parachever » |
| المحكمات | les vérités formelles (muhkamât) | GEN : « se baser sur les vérités formelles (muhkamât) » |
| المحكم / المتشابه | le texte clair (muhkam) / le texte équivoque (mutashâbih) | BOU : « les textes équivoques (mutashâbih) doivent être référés aux textes clairs (muhkam) » |
| الثوابت | les principes établis | GEN : « ne pas contredire les principes établis de la charia » |
| أصول الفقه | la principologie (usûl al-fiqh) | GEN : « la principologie (usûl al-fiqh) » |
| الأمر بالمعروف والنهي عن المنكر | l’ordre du convenable et l’interdiction du blâmable | BOU : « l’ordre du convenable et l’interdiction du blâmable » |
| المقاصد | les finalités (de la charia) | BOU : « les finalités de la charia ne sont établies que » |
| الخشية | la crainte révérencielle | BOU : « l’attachement à Allah, la crainte révérencielle, l’effort sur l’ego » |
| مجاهدة النفس | l’effort sur l’ego | même citation |
| الاذكار | les évocations d’Allah (dhikr) | GEN : « l’évocation d’Allah (dhikr) » |
| البصيرة | la clairvoyance | BOU : « Les Prophètes ont emprunté ce chemin avec clairvoyance » |
| الثغور / الثغر | les fronts / le front | BOU : « Khâritat al-thughûr (La Carte des fronts) » |
| التفاهة | la futilité | titre de LUT |
| الجيل الصاعد | la génération montante | titre de GEN |
| الرِّبانية | la rabbâniyya | BOU : « la qualité de rabbâniyya, une des qualités du réformateur » |
| التمكين | l’établissement sur terre (tamkîn) | BOU : « ses porteurs et leur établissement sur terre » |
| الجهاد | le djihad | BOU : « désigne le djihad et l’expédition militaire » |
| الخوارج | les kharijites | BOU : « l’a dit au sujet des kharijites » |
| الجاهليه | la jâhiliyya | LUT : « fréquentait les marchés de la jâhiliyya » |
| الخلفاء الراشدون | les califes bien-guidés | VER : « référence aux quatre califes bien-guidés » |
| السلف الصالح | les pieux prédécesseurs | VER : « ce qu’avaient écrit les pieux prédécesseurs » |
| الشريعة | la charia | BOU : « les finalités de la charia » |
| الدعوة / فقه الدعوة | l’appel à Allah (la prédication) / la jurisprudence de la prédication | BOU : « “la jurisprudence de la prédication” de manière générale » |
| حسن صحيح | fiable authentique | BOU : « un hadith fiable authentique qui est gharîb » |
| إسناد | la chaîne de transmission | LUT : « la chaîne de transmission est bonne » |
| العبودية | la servitude (envers Allah) | GEN : « compréhension du principe de servitude et du but de l’existence » |
| الفطرة | la nature originelle (fitra) | BOU : « les fondements mêmes de la nature originelle » |
| اجتهاد | l’ijtihâd | BOU : « le fruit de l’ijtihâd prophétique » |
| المركزيات | les centralités | BOU : « la centralité de la tazkiya ne réside pas » |
| الفوضى المعرفية | le chaos cognitif | GEN : « Le chaos cognitif et la réorganisation des idées » |
| المغالطات | les sophismes | GEN : « un monde rempli de sophismes à tous les niveaux » |
| التفكير الناقد | la pensée critique | GEN : « al-Tafkîr al-nâqid lil-jîl al-sâ‘id (La pensée critique pour la génération montante) » |
| التقوى | la piété | GEN : « je Te demande la guidance, la piété, la chasteté » |
| التوكل | la confiance en Allah | BOU : « Ils ont placé leur confiance en Allah » |
| الثبات | la constance | GEN : « Le défi de la foi et de la constance » |
| الرياء | l’ostentation | BOU : « les maladies du cœur comme l’ostentation » |
| أم المؤمنين | la Mère des croyants | BOU : « ‘Âisha z, la Mère des croyants » |
| السيرة النبوية للمصلحين | La Biographie prophétique pour les réformateurs | BOU (titre cité) |
| مدارج السالكين | La Voie des itinérants | GEN : « Madârij al-sâlikîn (La voie des itinérants) » |
| خير القرون | Les Meilleures générations | BOU : « Khayr al-qurûn (Les Meilleures générations) » |
| بيان القرآن سبيل المجرمين | L’Exposé du Coran de la voie des criminels | BOU (titre cité) |
| مركزة المركزيات | La Centralité des axes centraux | BOU (titre cité) |
| بنو إسرائيل / أهل الكتاب | les fils d’Israël / les gens du Livre | BOU : « la direction des fils d’Israël » ; « un peuple des gens du Livre » |
| الأنصار / المهاجرون | les Ansâr / les Muhâjirûn | BOU : « parmi les Muhâjirûn et les Ansâr » |
| غزوة بدر / أحد | la bataille de Badr / le jour d’Uhud | VER : « la bataille de Badr » ; BOU : « du jour d’Uhud » |

## Rendus proposés à relire en priorité

Ces choix ne viennent pas des livres et engagent le style ; ils méritent un œil humain :

- **التابعون** « les Successeurs (tâbi‘ûn) » — absent des 5 livres.
- **الطائفة المنصورة** « le groupe secouru, qui demeure sur la vérité » — BOU ne cite que « Un groupe de ma communauté ».
- **الرويبضة** « l’insignifiant qui se mêle des affaires publiques (ruwaybida) ».
- **الغثائية** « l’état d’écume », **الوهن** « le wahn ».
- **الملك العاض / الجبري** « la royauté mordante / tyrannique ».
- **السنن** (sens général) « les pratiques recommandées (sunan) ».
- **حسن** « fiable (hasan) » : déduit de « fiable authentique » = hasan sahîh ; à confirmer.
- **التدافع** « la tradition divine de la confrontation entre la vérité et le faux ».
- **المرجعية** « la référence », **الهيمنة** « la prépondérance ».
- Les titres d’ouvrages sans titre français dans les livres ont été laissés translittérés ou traduits librement entre parenthèses.
- **Noms** : 245 noms n’apparaissent pas dans les livres ; ils suivent la convention (â/î/û, ‘, Ibn, bint). Les indications anglaises « a student present » / « a narrator in the hadith’s chain » sont rendues par « un étudiant présent » / « transmetteur de la chaîne du hadith ».
- **Structure** : *المظلة* « Ombrelle » et *المعلم* « Repère » sont des traductions littérales de termes propres aux plans de l’auteur ; à confirmer.

## Listes automatiques

La recherche automatique a cherché chaque rendu (sans article ni parenthèses) dans le texte des 5 livres. « Présent dans les livres » veut dire que la forme française y apparaît, pas forcément comme traduction exacte de ce terme arabe : la vérification à la main ne porte que sur le tableau ci-dessus.

### Termes dont le rendu français apparaît dans les livres (291)

- أبجديات الثقافة → Les Bases de la culture
- أصول الفقه → la principologie (usûl al-fiqh)
- أعمال القلوب → les œuvres du cœur
- أم المؤمنين → la Mère des croyants
- أنوار الأنبياء → Les Lumières des Prophètes
- أهل السنة → les gens de la Sunna
- أهل الكتاب → les gens du Livre
- أهواء → les passions (ahwâ’)
- أولياء → Ses alliés (awliyâ’)
- إسناد → la chaîne de transmission
- إن شاء الله → si Allah veut
- اجتهاد → l’ijtihâd (effort d’interprétation)
- ازار → le pagne (izâr)
- استنباط → la déduction
- الآداب → les bienséances
- الأثر → une tradition (athar)
- الأحزاب → les Coalisés
- الأسانيد → les chaînes de transmission
- الأسباب → les causes
- الأسماء والصفات → les Noms et Attributs
- الأعرابي → le Bédouin
- الألوهية → la divinité — le droit exclusif d’Allah à être adoré (ulûhiyya)
- الأمانة → l’honnêteté
- الأمة → la communauté
- الأمر بالمعروف → l’ordre du convenable
- الأمر بالمعروف والنهي عن المنكر → l’ordre du convenable et l’interdiction du blâmable
- الإجماع → le consensus
- الإحسان → l’excellence (ihsân)
- الإحياء → la revivification
- الإخلاص → la sincérité
- الإسلام → l’Islam
- الإصلاح → la réforme
- الإصلاحي → réformateur
- الإلحاد → l’athéisme
- الإله → la divinité
- الإمام → le dirigeant (imâm)
- الإمامة → l’imamat
- الإنابة → le retour vers Allah
- الابتلاء → l’épreuve
- الادعاء → la prétention ; la simple affirmation
- الاذان → l’appel à la prière (adhân)
- الاستخلاف → la succession sur terre — l’autorité qu’Allah confie à un peuple
- الاستدلال → le raisonnement ; l’inférence à partir de la preuve
- الاستشراق → l’orientalisme
- الاستغفار → la demande de pardon
- الاستقامة → la droiture
- الاستهداء → la quête de la guidance
- الاعراب → les Bédouins (al-a‘râb)
- البداية والنهاية → al-Bidâya wal-nihâya
- البر → la bonté
- البصيرة → la clairvoyance
- البعثة → la mission prophétique
- البلاء → l’épreuve
- البناء الفكري → al-Binâ’ al-fikrî (programme éducatif)
- البناء المنهجي → al-Binâ’ al-manhajî (programme éducatif)
- البيعة → le serment d’allégeance
- التبرج → l’exhibition (des atours)
- التجديد → le renouveau
- التزكية → la purification de l’âme (tazkiya)
- التسبيح → la glorification (dire « Subhân Allah »)
- التسليم → la soumission (au commandement révélé)
- التصديق → l’adhésion
- التصور → la conception (islamique)
- التعبد → l’acte d’adoration
- التعظيم → la vénération
- التفاهة → la futilité
- التفسير → l’exégèse du Coran
- التفكير الناقد → la pensée critique
- التفكيك → la déconstruction (d’une idée en ses éléments)
- التقوى → la piété
- التكبير → le takbîr (dire « Allâhu akbar »)
- التلبية → la talbiya (formule de réponse du pèlerin)
- التلقي → la réception (de la religion)
- التمكين → l’établissement sur terre (tamkîn)
- التوبة → le repentir
- التوحيد → le tawhîd (l’unicité d’Allah)
- التوكل → la confiance en Allah
- الثبات → la constance
- الثغر → le front
- الثغور → les fronts
- الثوابت → les principes établis
- الجاهليه → la jâhiliyya (l’ère préislamique)
- الجحود → le reniement (des bienfaits d’Allah)
- الجهاد → le djihad
- الجيل الصاعد → la génération montante
- الحج → le pèlerinage
- الحدود → les peines légales (hudûd)
- الحكمة → la sagesse (dans le Coran, comprise comme la Sunna)
- الحمد → la louange
- الحوض → le Bassin (al-Hawd)
- الحياء → la pudeur
- الخارجي → le kharijite
- الخاص → le particulier
- الخشية → la crainte révérencielle
- الخوارج → les kharijites
- الدائرة → le cercle (l’un des trois regroupements des repères)
- الدعوة → l’appel à Allah (la prédication)
- الدليل → la preuve (dans la triade preuve – inférence – conclusion)
- الربا → l’usure (ribâ)
- الرباني → les hommes voués au Seigneur (rabbâniyyûn)
- الربوبية → la seigneurie
- الرسالة → al-Risâla
- الرواة → les transmetteurs
- الرويبضات → les insignifiants (pluriel de ruwaybida)
- الرياء → l’ostentation
- الرِّبانية → la rabbâniyya (l’étroite relation au Seigneur)
- الزكاة → la zakât
- الزنا → la fornication (zinâ)
- الزهد → l’ascétisme (zuhd)
- الساحر → le sorcier
- الساعة → l’Heure
- السبعين الفا → les soixante-dix mille
- السجود → la prosternation
- السداد → la justesse (dans la voie suivie)
- السفسطة → la sophistique
- السكينة → la sérénité
- السلف الصالح → les pieux prédécesseurs
- السمع والطاعة → l’écoute et l’obéissance
- السنة → la Sunna
- السنة النبوية → la Sunna prophétique
- السنن الإلهية → les traditions divines
- السياقات الإسلامية → les contextes islamiques
- السيرة → la biographie prophétique (sîra)
- السيرة النبوية → la biographie prophétique
- السيرة النبوية للمصلحين → La Biographie prophétique pour les réformateurs
- الشراح → les commentateurs
- الشرك → l’association (shirk)
- الشريعة → la charia (Loi islamique)
- الشعارات → les slogans
- الشفاعة → l’intercession
- الشكر → la gratitude
- الشهادة → le martyre (shahâda)
- الشهوات → les passions (appétits charnels)
- الشيطان → le Diable (Satan)
- الصبر → la patience
- الصحيحين → les deux Sahîh
- الصدق → la véracité
- الصفة → le trait
- الضبط → la précision (dabt)
- الظلم → l’injustice
- العافية → la préservation (‘âfiya)
- العام → le général
- العبودية → la servitude (envers Allah)
- العجب → l’étonnement
- العزة → la fierté (‘izza)
- العصبية → l’esprit de clan (‘asabiyya)
- العفاف → la chasteté
- العقيدة → le dogme (‘aqîda)
- العلم → le savoir
- العلم الشرعي → le savoir religieux
- العمل → l’action
- الغاية من الوجود → le but de l’existence
- الغلو → l’extrémisme
- الغنائم → le butin
- الغيب → l’invisible (ghayb)
- الفتح → la Conquête (de La Mecque)
- الفتن → les troubles (fitan)
- الفتوحات → les conquêtes (futûhât)
- الفردوس → le Paradis (al-Firdaws)
- الفسق → la perversité
- الفطرة → la nature originelle (fitra)
- الفقه → le fiqh
- الفوضى المعرفية → le chaos cognitif
- القبلة → la qibla
- القدر → le décret divin (qadar)
- القدوة → le modèle à suivre
- القراء → les récitateurs du Coran (qurrâ’)
- القرن → la génération
- القوة → la force
- الكتاب → le Livre (le Coran)
- الكفر → la mécréance
- الكهنة → les devins
- المحكم → le texte clair (muhkam)
- المحكمات → les vérités formelles (muhkamât)
- المدلول → la conclusion (ce que la preuve indique)
- المرجعية → la référence (cadre de référence faisant autorité)
- المرجعية الأساسية → la référence fondamentale
- المركزيات → les centralités
- المشركون → les polythéistes
- المشككون → les sceptiques
- المصلح → le réformateur
- المصلحون → les réformateurs
- المصلحين → les réformateurs
- المعالجة → le traitement (de l’âme)
- المعراج → l’Ascension (al-Mi‘râj)
- المغازي → les expéditions militaires (maghâzî)
- المغالطات → les sophismes
- المفسدون → les corrupteurs
- المفسرون → les exégètes
- المقاصد → les finalités (de la charia)
- المقام المحمود → la station glorieuse
- المقطع → le passage (de versets)
- الملحدون → les athées
- الملك الجبري → la royauté tyrannique
- المنافقون → les hypocrites
- المنهاج → al-Minhâj (commentaire de l’imam al-Nawawî sur Sahîh Muslim)
- المنهجية العلمية → la méthodologie scientifique
- الموافقات → al-Muwâfaqât
- الموالاة → l’allégeance
- الموجة التشكيكية → la vague de scepticisme
- الموطأ → al-Muwatta’
- النبوة → la prophétie
- النتيجة → la conclusion
- النخبة → l’élite
- النظر → la réflexion (nazar)
- النفاق → l’hypocrisie
- النهي عن المنكر → l’interdiction du blâmable
- النية → l’intention
- الهبوط → le déclin (des efforts réformateurs)
- الهجرة → l’émigration (hijra)
- الهداية → la guidance
- الهدي النبوي → la guidance prophétique
- الهوى → la passion
- الهوية → l’identité
- الهيمنة → la prépondérance (du Livre sur la vie)
- الوجهة → l’orientation
- الوحي → la Révélation
- الوسيلة → la wasîla (la plus haute station au Paradis)
- الوضوء → les ablutions (wudû’)
- الوعي → la conscience
- الوقاية → la protection
- الوهن → le wahn — l’amour de ce bas monde et la répulsion de la mort
- اليأس والإحباط → le désespoir et la frustration
- اليقين → la certitude
- انكار المنكر → la réprobation du blâmable
- بدر → Badr
- بوصلة → la boussole
- تربية → l’éducation (tarbiya)
- تساهل → le laxisme (tasâhul)
- تفسير الطبري → le Tafsîr d’al-Tabarî
- ثقة → digne de confiance (thiqa)
- ثوب → le vêtement
- جامع الحكم → Jâmi‘ al-‘ulûm wal-hikam (Le Recueil des sciences et des sagesses)
- جامع العلوم والحكم → Jâmi‘ al-‘ulûm wal-hikam (Le Recueil des sciences et des sagesses)
- حجة الوداع → le pèlerinage d’adieu
- حديث حسن → hadith fiable (hasan)
- حديث قدسي → hadith qudsî
- حسن → fiable (hasan)
- حسن الظن → la bonne opinion d’Allah
- حسن صحيح → fiable authentique (hasan sahîh)
- خشوع → le recueillement (khushû‘)
- خطبة → le sermon (khutba)
- خير القرون → Khayr al-qurûn (Les Meilleures générations, série antérieure de l’auteur)
- داعية → un prédicateur
- دعاء → l’invocation
- رداء → le manteau (ridâ’)
- رهبة → la crainte
- رياض الصالحين → Riyâd al-sâlihîn (Les Jardins des vertueux)
- سبيل المجرمين → la voie des criminels
- سورة الحشر → la sourate al-Hashr
- شبهة → une équivoque
- شذوذ → l’anomalie (shudhûdh)
- شرعي → religieux (shar‘î)
- صحيح → authentique (sahîh)
- صحيح البخاري → Sahîh al-Bukhârî
- صحيح مسلم → Sahîh Muslim
- صدوق → véridique (sadûq)
- صناعة المحاور → Sinâ‘at al-mahâwir (La Construction des axes)
- صناعة المصلحين → la formation des réformateurs
- ضعيف → faible (da‘îf)
- طبقة → la couche (de transmetteurs)
- علم الحديث → la science du hadith
- غار ثور → la grotte de Thawr
- غزوة → l’expédition (ghazwa)
- غزوة بدر → la bataille de Badr
- فتنة → la discorde (fitna)
- فقه الدعوة → la jurisprudence de la prédication
- قطعي → catégorique
- قميص → la chemise
- قيام الليل → la prière nocturne (qiyâm al-layl)
- كرامات → les prodiges (karâmât)
- لذة الايمان → la douceur de la foi
- متفق عليه → unanimement reconnu (rapporté par al-Bukhârî et Muslim)
- مجاهدة → l’effort (contre soi)
- مجاهدة النفس → l’effort sur l’ego (mujâhadat al-nafs)
- محاسن الإسلام → les vertus de l’Islam
- محبة → l’amour
- مدارج السالكين → Madârij al-sâlikîn (La Voie des itinérants)
- مرجعية الوحي → la Révélation comme référence
- مرسل → un hadith mursal (chaîne rompue au niveau du Compagnon)
- مركزة المركزيات → La Centralité des axes centraux
- مركزية الوحي → la centralité de la Révélation
- مقام → une station
- منكر → réprouvé (munkar, grade de hadith)
- منكرو السنة → les négateurs de la Sunna
- منهاج النبوة → la voie de la prophétie
- منهج → la méthodologie (manhaj)
- مهاجر → émigré (muhâjir)
- واجب الوقت → le devoir du moment
- وصية → la recommandation
- وعك → la fièvre (wa‘k)

### Termes dont seule la translittération apparaît dans les livres (20)

- اشراط الساعة → *ashrât al-sâ‘a* → les signes de l’Heure
- الآحاد → *al-âhâd* → les hadiths âhâd (rapportés par un nombre restreint)
- الإسراء → *al-Isrâ’* → le Voyage nocturne (al-Isrâ’)
- البراهين → *al-barâhîn* → les preuves démonstratives
- الحشر → *al-hashr* → le Rassemblement
- الرابضة → *al-râbida* → celui qui reste oisif
- الرقوب → *al-raqûb* → celui qui n’a pas vu partir avant lui d’enfant (raqûb)
- الرويبضة → *al-ruwaybida* → l’insignifiant qui se mêle des affaires publiques (ruwaybida)
- الطبقات → *al-Tabaqât* → al-Tabaqât (d’Ibn Sa‘d)
- العدالة → *al-‘adâla* → la probité (d’un transmetteur)
- العلل → *al-‘ilal* → les défauts cachés (‘ilal)
- المتشابه → *al-mutashâbih* → le texte équivoque (mutashâbih)
- الملاحم → *al-malâhim* → les grandes batailles (malâhim)
- بيان القرآن سبيل المجرمين → *Bayân al-qur’ân lisabîl al-mujrimîn* → L’Exposé du Coran de la voie des criminels
- سنن → *sunan* → les pratiques recommandées (sunan)
- صالح → *sâlih* → recevable (sâlih)
- صديق → *siddîq* → le véridique par excellence (siddîq)
- غريب → *gharîb* → un terme rare et obscur (gharîb)
- لكع → *luka‘* → un homme vil
- مسند → *musnad* → avec chaînes complètes (musnad)

### Termes proposés (absents des livres, à relire) (352)

- أدعية الأنبياء → les Invocations des Prophètes
- أدعية النبي → les Invocations du Prophète
- أذكار الصباح → les évocations du matin
- أذكار النوم → les évocations avant de dormir
- أركان الإسلام → les piliers de l’Islam
- أسلوب نبوي → une méthode prophétique
- أصول التفسير → les fondements de l’exégèse
- أعلام النبوة → les signes de la prophétie
- أنوار السنة المحمدية → Les Lumières de la Sunna muhammadienne
- أهل الذمة → les non-musulmans vivant sous la protection de l’État musulman (ahl al-dhimma)
- أوراد → les litanies quotidiennes (awrâd)
- إحسان الظن → le fait de penser du bien d’autrui
- إفحام → le fait de réduire au silence
- اتفاق الكلمة → l’accord de la parole
- احاديث الانبياء → Hadiths des Prophètes
- احرام → la tenue de sacralisation (ihrâm)
- احقاق الحق وإبطال الباطل → le fait d’établir la vérité et d’anéantir le faux
- استتابة المرتدين والمعاندين وقتالهم → L’Appel au repentir des apostats et des obstinés, et leur combat
- استدراج → l’entraînement progressif vers la perte, sous l’apparence d’une faveur (istidrâj)
- استقراء → l’induction
- اعتكاف → la retraite spirituelle à la mosquée (i‘tikâf)
- الأبدال → les abdâl (les substituts vertueux)
- الأثرة → l’égoïsme
- الأحاديث القدسية → les hadiths qudsî
- الأحرف السبعة → les sept modes de récitation (al-ahruf al-sab‘a)
- الأدب → la bienséance
- الأدلة العقلية والنقلية → les preuves rationnelles et scripturaires
- الأربعين النووية → Les Quarante hadiths d’al-Nawawî
- الأسئلة النقدية → les questions critiques
- الأنساب → les généalogies
- الأيام البيضاء → les jours blancs
- الإبراهيمية → l’abrahamisme (l’idée de « religion abrahamique »)
- الإتقان → la perfection dans l’ouvrage
- الإجرام → la criminalité
- الإرهاصات → les signes annonciateurs de la prophétie
- الإسراء والمعراج → le Voyage nocturne et l’Ascension (al-Isrâ’ wal-Mi‘râj)
- الإسلاميين → les islamistes
- الإشكال → la difficulté soulevée
- الإعجاز → l’inimitabilité (du Coran)
- الإفساد → la propagation de la corruption sur terre
- الإملاء → le sursis accordé par Allah aux injustes
- الإمهال → le délai accordé par Allah aux injustes
- الإهلاك → l’anéantissement divin d’un peuple injuste
- الإيمان → la foi
- الاحتساب → l’espérance de la récompense (ihtisâb)
- الاختلاف → la divergence entre savants
- الاذكار → les évocations d’Allah (dhikr)
- الاستئذان → la demande de permission (pour entrer)
- الاستبدال → le remplacement d’un peuple par un autre par Allah
- الاستشفاء → la recherche de la guérison
- الاستضعاف → l’état d’oppression et de faiblesse
- الاستغاثة → l’appel au secours
- الاستغناء → le fait de se suffire (sans dépendre d’autrui)
- الاستهداء بالسنة → Se guider par la Sunna
- الاضطراب المعرفي → le trouble cognitif
- الاعتبار → la recherche de corroborations (i‘tibâr)
- الافتقار → le besoin absolu (d’Allah)
- الاقتداء → le fait de suivre l’exemple
- الانتكاس → la rechute après la droiture
- الباطنية → les ésotéristes (bâtiniyya)
- البراء → le désaveu pour Allah
- البرزخ → l’isthme (barzakh) entre la mort et la résurrection
- البطش → la violence oppressive (al-batsh)
- البلاغات → les récits introduits par « il nous est parvenu », sans chaîne
- التأصيل → l’enracinement (d’une question) dans ses fondements
- التألّه → l’attachement du cœur à Allah en tant que Divinité adorée
- التابعون → les Successeurs (tâbi‘ûn)
- التابعين → les Successeurs (tâbi‘ûn)
- التجويد → les règles de la récitation coranique (tajwîd)
- التحري → la rigueur dans la vérification
- التحلية → l’embellissement de l’âme par les vertus
- التحميد → la louange d’Allah
- التحنيك → le fait de mâcher une datte et d’en frotter le palais du nouveau-né (tahnîk)
- التخلية → l’épuration de l’âme de ses vices
- التدافع → la tradition divine du conflit entre la vérité et le faux (tadâfu‘)
- التداوي → le fait de se soigner
- التدوين → la consignation par écrit (de la Sunna)
- الترف → le luxe corrupteur
- التشريق → les jours de tashrîq (les trois jours suivant le jour du Sacrifice)
- التصوف → le soufisme
- التعارض → la contradiction apparente (entre les textes)
- التعطيل → le fait de détourner (de l’action)
- التفويض → le fait de s’en remettre à Allah
- التقييد → la restriction (d’une formulation absolue)
- التكلف → l’affectation
- التكليف → la responsabilité religieuse
- التلازم → le lien nécessaire entre la preuve et la conclusion
- التمائم → les amulettes
- التنزيه → le fait d’exalter Allah au-dessus de toute imperfection
- التواتر → la transmission massive (tawâtur)
- التوبة النصوح → le repentir sincère
- التورية → l’allusion équivoque (tawriya)
- الجرح والتعديل → la critique et la validation des transmetteurs (al-jarh wal-ta‘dîl)
- الجمع بين الصحيحين → La Réunion des deux Sahîh
- الجواب الصحيح لمن بدل دين المسيح → al-Jawâb al-sahîh li-man baddala dîn al-Masîh
- الجود بالنفس → le don de sa propre vie
- الحد → l’infraction passible d’une peine légale (hadd)
- الحرم → l’Enceinte sacrée
- الحفاظ → les grands maîtres du hadith (huffâz)
- الحلم → la longanimité
- الحمية → le zèle tribal
- الحنفاء → les monothéistes purs (hunafâ’)
- الحور العين → les houris aux grands yeux (al-hûr al-‘în)
- الخسف → l’engloutissement
- الخلافة → le califat selon la voie de la prophétie
- الخلافة الراشدة → le califat bien-guidé
- الخلافة على منهاج النبوة → un califat selon la voie de la prophétie
- الخمر → les boissons enivrantes ; le vin
- الخيار → le droit d’annuler la vente (khiyâr)
- الدجال → l’Antéchrist (al-Dajjâl)
- الدعوى → la simple prétention
- الدليل الحسي → la preuve sensible
- الدليل الخبري → la preuve rapportée
- الدليل العقلي → la preuve rationnelle
- الديوان → le registre (dîwân)
- الرافضة → les râfidites (chiites)
- الراهب → le moine
- الرباط → la garde des frontières dans le sentier d’Allah (ribât)
- الرفع → le rattachement au Prophète (marfû‘)
- الرقائق → les récits qui attendrissent les cœurs (raqâ’iq)
- الرقية → la ruqya (guérison par le Coran et les invocations)
- الركوع → l’inclinaison
- الروض الأنف → al-Rawd al-unuf
- الروض الأنف والمشرع الروى في تفسير ما اشتمل عليه حديث السيرة واحتوى → al-Rawd al-unuf (Le Jardin vierge et l’abreuvoir désaltérant : explication du contenu du récit de la Sîra)
- الريح → le mal (possession par un djinn)
- الزندقة → l’hérésie (zandaqa)
- السبع الموبقات → les sept péchés destructeurs
- السرايا → les détachements
- السلوك → le cheminement spirituel
- السواك → le siwâk (bâtonnet pour les dents)
- السياقات الحركية → les contextes militants
- السياقات الوطنية → les contextes nationaux
- السيرة الشامية → al-Sîra al-shâmiyya
- السيرة النبوية من خلال الكتب الستة دراسة معاصرة → La Biographie prophétique à travers les Six Livres : étude contemporaine
- الشاهد → le passage probant (shâhid)
- الشبهات → les choses douteuses
- الشرع → la Loi (révélée)
- الشمائل → les nobles qualités (shamâ’il)
- الشيخين → les deux Cheikhs (al-Bukhârî et Muslim)
- الصاخة → le Fracas assourdissant (un nom de la Résurrection)
- الصادق المصدوق → le Véridique, l’Avéré
- الصراط → le Pont (al-Sirât) au-dessus de l’Enfer
- الصعود → l’essor (des efforts réformateurs)
- الصفات → les Attributs divins
- الصنعة الإسنادية → la critique des chaînes de transmission
- الضحى → le milieu de la matinée (duhâ)
- الضروريات → les vérités évidentes et nécessaires
- الطائفة المنصورة → le groupe secouru, qui demeure sur la vérité
- الطاعون → la peste
- الطبقات الكبرى → al-Tabaqât al-kubrâ
- الطغاة → les tyrans
- العاملون للإسلام → les acteurs de l’action islamique
- العباقرة → les génies (les grands critiques du hadith)
- العريف → le responsable du groupe
- العشرة المبشرون بالجنة → les dix à qui le Paradis a été annoncé
- العشره المشهود لهم بالجنه → les dix à qui le Paradis a été annoncé
- العلاقة بين أعمال القلوب → La Relation entre les œuvres du cœur
- العلمنة → la laïcisation
- العلوم الشرعية والإسلامية → les sciences religieuses et islamiques
- الغاسق اذا وقب → l’obscurité quand elle s’approfondit
- الغثائية → l’état d’écume — la faiblesse de la communauté annoncée dans le hadith
- الغرور → le Trompeur
- الغلول → le détournement (du butin)
- الغيرة → la jalousie protectrice (ghîra)
- الفرقان → le discernement entre la vérité et le faux (furqân)
- الفقه السلوكي → le fiqh du comportement
- الفكرة المنتقدة → l’idée critiquée
- الفواطم والعواتك → les Fâtima et les ‘Âtika
- القدوة الحسنة → le bon exemple
- القذف → l’accusation calomnieuse de fornication (qadhf)
- القرآنيون → les coranistes (qui rejettent la Sunna comme source)
- القواعد النقدية → les règles critiques
- الكتب الستة → les Six Livres
- الكشافات → les projecteurs (kashshâfât)
- الكفارة → l’expiation
- الكليات الشرعية → les facultés de sciences religieuses
- الكي → la cautérisation
- الكيان المحتل → l’entité occupante
- اللادينيون → les sans-religion
- الله اكبر → Allâhu akbar (Allah est le plus grand)
- الله المستعان → c’est Allah dont on implore l’aide
- المآلات → les conséquences finales
- المؤلفة قلوبهم → ceux dont les cœurs sont à gagner
- المباهلة → l’exécration mutuelle (mubâhala)
- المتأخرين → les savants tardifs du hadith
- المترفون → les opulents corrompus par le luxe
- المتن → le texte (matn) du hadith, distinct de sa chaîne
- المتواتر → le hadith de transmission massive (mutawâtir)
- المتوكل → al-Mutawakkil (celui qui place toute sa confiance en Allah) — nom donné au Prophète ﷺ dans les Écritures antérieures
- المجاهدين → ceux qui luttent dans le sentier d’Allah
- المداولة → l’alternance des jours entre les hommes
- المذهب → l’école juridique (madhhab)
- المسانيد → les recueils classés par Compagnon (masânîd)
- المستهزئون → les railleurs
- المشهور → le hadith célèbre (mashhûr)
- المصحف → le mushaf (exemplaire écrit du Coran)
- المصطفى → l’Élu
- المعاهد الشرعية → les instituts de sciences religieuses
- المعطلة → ceux qui nient les Attributs divins (mu‘attila)
- المعلول → le hadith entaché d’un défaut caché (ma‘lûl)
- المغالطات المنطقية → les sophismes logiques
- المغالطة → un sophisme
- المقاربة → la juste mesure — sans excès ni manquement
- الملحمة الكبرى → la grande bataille
- الملك العاض → la royauté mordante
- المناظرة → la controverse savante (munâzara)
- المنع → la privation
- المواهب اللدنية → al-Mawâhib (avec le commentaire d’al-Zurqânî)
- الموقوف → attribué au Compagnon (mawqûf)
- النبيذ → le nabîdh (macération non enivrante de dattes ou de raisins secs)
- النحو والصرف → la grammaire et la morphologie
- النموذج الإسلامي → le modèle islamique
- الهجرة إلى الحبشة → l’émigration en Abyssinie
- الهدي → la guidance pratique (hady)
- الهدي الفعلي → la guidance en actes
- الواجب الشرعي → l’obligation religieuse
- الواقع الخاص → la réalité particulière (par opposition à la réalité générale, al-wâqi‘ al-‘âmm)
- الوجوه والنظائر → les termes polysémiques et les termes parallèles (al-wujûh wal-nazâ’ir)
- الورع → le scrupule religieux (wara‘)
- الوسواس → les suggestions obsédantes (waswâs)
- الوصيه الصغرى → La Petite Recommandation
- الولاء → l’alliance et l’amour pour Allah
- الولاء والبراء → l’alliance et le désaveu (al-walâ’ wal-barâ’)
- انقطاع → une rupture dans la chaîne (inqitâ‘)
- باب الإخلاص → le chapitre de la sincérité
- باب الإخلاص والنية → le chapitre de la sincérité et de l’intention
- باب التقوى → le chapitre de la piété
- باب التوبة → le chapitre du repentir
- باب الريان → la porte d’al-Rayyân
- باب الصبر → le chapitre de la patience
- باب الصدق → le chapitre de la véracité
- باب المراقبة → le chapitre de la vigilance envers Allah
- باب اليقين والتوكل → le chapitre de la certitude et de la confiance en Allah
- بذل القوة في حوادث سني النبوة → Badhl al-quwwa fî hawâdith sinî al-nubuwwa
- برنس → le burnous
- بيعة الرضوان → le serment d’al-Ridwân
- بيعة العقبة → le serment d’al-‘Aqaba
- تابعي → un Successeur (tâbi‘î)
- تاريخ الفكر الغربي → L’Histoire de la pensée occidentale
- تحسين → le fait de juger un hadith fiable (hasan)
- تصحيح → le fait de juger un hadith authentique (sahîh)
- تصحيح المعايير → la correction des critères
- تعليل → la détection des défauts cachés (‘ilal) dans la transmission d’un hadith
- تفريغ الحملة → le fait de libérer [des porteurs] à plein temps pour cette œuvre
- تقرير → l’approbation tacite
- تكفير السيئات → l’expiation des mauvaises actions
- تهذيب → l’affinement
- تهذيب سيرة ابن هشام → l’abrégé de la Sîra d’Ibn Hishâm
- توحيد الراية → l’unification de la bannière
- توفيق → la réussite accordée par Allah (tawfîq)
- جمع الكلمة → l’union de la parole
- جوامع الكلم → les paroles concises et riches de sens (jawâmi‘ al-kalim)
- جيد → jayyid (bon, recevable comme preuve)
- حادثة الفيل → l’événement de l’Éléphant
- حافظ → le mémorisateur (hâfiz)
- حجية السنة → l’autorité probante de la Sunna
- حدثنا → « il nous a rapporté » (formule de transmission)
- حسبنا الله ونعم الوكيل → Allah nous suffit, Il est notre meilleur garant
- حسن الإسلام → la beauté de l’Islam d’une personne
- حسن الخلق → le bon caractère
- حصر → la restriction stricte
- حق التقوى → la véritable piété
- حق التوكل → la véritable confiance en Allah
- حلقات الهم والحزن → les épisodes sur le souci et la tristesse (série antérieure de l’auteur)
- خائنة الأعين → la trahison des yeux
- خبر الآحاد → les hadiths âhâd
- خبر الواحد → le hadith rapporté par une seule voie (khabar al-wâhid)
- خليل الرحمن → l’ami intime du Tout Miséricordieux
- دائرة التلقي / التربية / الإصلاح → le cercle de la réception / de l’éducation / de la réforme
- دار الاسلام → la demeure de l’Islam
- دار الكفر → la demeure de la mécréance
- دلائل النبوة → les preuves de la prophétie
- دية → le prix du sang (diya)
- رباعية → l’incisive
- رجل القش → l’homme de paille (sophisme)
- رغبة → le désir ardent
- زاد المعاد → Zâd al-ma‘âd
- سجود الشكر → la prosternation de gratitude
- سلسلة إحياء منهاج النبوة → la série sur la revivification de la voie de la prophétie
- سوء الظن → la mauvaise opinion d’Allah
- سورة الأحقاف → la sourate al-Ahqâf
- سورة الأنبياء → la sourate al-Anbiyâ’
- سورة الأنفال → la sourate al-Anfâl
- سورة التحريم → la sourate al-Tahrîm
- سورة الحديد → la sourate al-Hadîd
- سورة الدخان → la sourate al-Dukhân
- سورة الضحى → la sourate al-Duhâ
- سورة القصص → la sourate al-Qasas
- سورة المزمل → la sourate al-Muzzammil
- سورة النازعات → la sourate al-Nâzi‘ât
- سورة محمد → la sourate Muhammad (aussi appelée sourate al-Qitâl)
- سورة يوسف → la sourate Yûsuf
- سيد الاستغفار → la meilleure formule de demande de pardon (Sayyid al-istighfâr)
- سيرة ابن إسحاق → la Sîra d’Ibn Ishâq
- سيرة ابن هشام → la Sîra d’Ibn Hishâm
- سيرة رسول الله → La Biographie du Messager d’Allah ﷺ
- شاذ → isolé et contraire (shâdhdh)
- شرح الترمذي → son commentaire d’al-Tirmidhî
- صاحب الشبهة → l’auteur de l’équivoque
- ضرورة دينية → une évidence de la religion (connue de tous par nécessité)
- طروق → le fait de rentrer chez soi de nuit sans prévenir
- طول الامل → les longs espoirs illusoires
- عالم الشهادة → le monde visible (‘âlam al-shahâda)
- عام الحزن → l’Année de la tristesse
- عدل → un transmetteur intègre (‘adl)
- عرض الأمم → la présentation des communautés (‘ard al-umam)
- عز الإسلام → la puissance de l’Islam
- علة → un défaut caché (‘illa)
- علم العلل → la science des défauts cachés (‘ilal)
- غزوة أحد → la bataille d’Uhud
- غيث الساري → Ghayth al-sârî
- فسطاط → le campement
- فضول الكلام → les paroles superflues
- قصة الغلام والساحر → l’histoire du garçon et du sorcier
- قصة الغلام والساحر والراهب → l’histoire du garçon, du sorcier et du moine
- قلة ذات اليد → le manque de moyens
- قهر الرجال → la domination des hommes (qahr al-rijâl)
- قيام → la station debout en prière
- كتاب الاستقامة → Le Livre de la droiture
- كتاب الدعوات → le Livre des invocations
- كتاب الفتن → le Livre des troubles
- كتاب بدء الوحي → le Livre du commencement de la Révélation
- كرامة → un prodige accordé à un vertueux (karâma)
- كظم الغيظ → la maîtrise de la colère (kazm al-ghayz)
- كيفية الاستهداء بالقرآن → Comment se guider par le Coran
- لا إفراط ولا تفريط → ni excès ni négligence
- متروك → matrûk (rejeté — degré de faiblesse plus grave que da‘îf)
- متصل → une chaîne continue (muttasil)
- متون → les textes des hadiths
- مجاهيل → les transmetteurs inconnus
- محارات العقول → ce qui déroute les esprits
- محاسبة النفس → l’examen de conscience (muhâsaba)
- محالات العقول → ce que les esprits jugent impossible
- مراسيل → les hadiths mursal (au maillon manquant)
- مراقبة → la vigilance envers Allah (murâqaba)
- مشهد → un épisode vécu
- مضاعفة الحسنات → la multiplication des bonnes actions
- معية → la proximité bienveillante d’Allah envers les croyants (ma‘iyya)
- مفاتح الغيب → les clés de l’invisible
- مقاصد الدين → les finalités de la religion
- منقطع → discontinu (munqati‘)
- موته صغرى → une petite mort
- موجبات الاستغفار → les motifs de la demande de pardon
- موضع الشاهد → le passage probant
- نجوى → l’entretien secret
- نسبة → une application proportionnelle (nisba)
- هيمنة الإسلام → la prépondérance de l’Islam
- وسيلة شرعية → un moyen licite
- يتطيرون → tirent de mauvais présages
- يرقون → pratiquent la ruqya (sur autrui)
- يسترقون → demandent la ruqya à autrui
- يكتوون → se font cautériser

### Noms présents dans les livres sous cette forme (175)

- آدم → Adam
- أبو أمامة → Abû Umâma
- أبو أيوب → Abû Ayyûb
- أبو الدرداء → Abû al-Dardâ’
- أبو الطاهر السلفي → Abû Tâhir al-Silafî
- أبو القاسم → Abû al-Qâsim
- أبو المنذر → Abû al-Mundhir
- أبو برزة الأسلمي → Abû Barza al-Aslamî
- أبو بكر → Abû Bakr
- أبو بكر الصديق → Abû Bakr al-Siddîq
- أبو جهل → Abû Jahl
- أبو داود → Abû Dâwud
- أبو ذر → Abû Dharr
- أبو سعيد الخدري → Abû Sa‘îd al-Khudrî
- أبو سفيان → Abû Sufyân
- أبو عبيدة بن الجراح → Abû ‘Ubayda Ibn al-Jarrâh
- أبو كبشة الأنماري → Abû Kabsha al-Anmârî
- أبو موسى الأشعري → Abû Mûsâ al-Ash‘arî
- أبو هريرة → Abû Hurayra
- أحد → Uhud
- أحمد → Ahmad (un étudiant présent)
- أحمد السيد → Ahmad Ibn Yûsuf al-Sayyid
- أسامة → Usâma (un étudiant présent)
- أسماء بنت أبي بكر → Asmâ’ bint Abî Bakr
- أنس بن مالك → Anas Ibn Mâlik
- أهل السنة → les gens de la Sunna
- إبراهيم → Ibrâhîm
- إدريس → Idrîs
- إسحاق → Ishâq
- إسطنبول → Istanbul
- إسماعيل → Ismâ‘îl
- ابن إسحاق → Ibn Ishâq
- ابن القيم → Ibn al-Qayyim
- ابن المبارك → Ibn al-Mubârak
- ابن تيمية → Ibn Taymiyya
- ابن جرير → Ibn Jarîr (c.-à-d. al-Tabarî)
- ابن حجر → Ibn Hajar
- ابن حزم → Ibn Hazm
- ابن رجب → l’imam Ibn Rajab
- ابن سعد → Ibn Sa‘d
- ابن عاشور → Ibn ‘Âshûr
- ابن عباس → Ibn ‘Abbâs
- ابن عبد البر → Ibn ‘Abd al-Barr
- ابن عدي → Ibn ‘Adî
- ابن عمر → Ibn ‘Umar
- ابن قدامة → Ibn Qudâma
- ابن كثير → Ibn Kathîr
- ابن مسعود → Ibn Mas‘ûd
- ابن هشام → Ibn Hishâm
- الأنصار → les Ansâr
- الإمام أحمد → l’imam Ahmad
- الإمام مالك → l’imam Mâlik
- الإمام مسلم → l’imam Muslim
- الامام البخاري → l’imam al-Bukhârî
- البخاري → al-Bukhârî
- البزار → al-Bazzâr
- البصرة → Bassora
- التحرير والتنوير → al-Tahrîr wal-tanwîr (le commentaire coranique d’Ibn ‘Âshûr)
- الترمذي → al-Tirmidhî
- الحاكم → l’imam al-Hâkim
- الحبشة → l’Abyssinie
- الحر بن قيس → al-Hurr Ibn Qays
- الخزرج → les Khazraj
- الخطابي → al-Khattâbî
- الخلفاء الراشدون → les califes bien-guidés
- الذهبي → al-Dhahabî
- الربيع بنت معوذ → al-Rubayyi‘ bint Mu‘awwidh
- الروم → les Byzantins (al-Rûm)
- الزركشي → al-Zarkashî
- السعدي → al-Sa‘dî
- السلفي → al-Silafî
- الشاطبي → al-Shâtibî
- الشافعي → al-Shâfi‘î
- الشام → le Shâm (Syrie, Levant)
- الصحابة → les Compagnons
- الطائف → Tâ’if
- الطبراني → al-Tabarânî
- الطبري → al-Tabarî
- العاص بن وائل → al-‘Âs Ibn Wâ’il
- العقبة → al-‘Aqaba
- الفاتحة → al-Fâtiha
- الفطرية → al-Fitriyya (ouvrage de Farîd al-Ansârî)
- القسطنطينية → Constantinople
- الكعبة → la Ka‘ba
- المدينة → Médine
- المسجد الحرام → la Mosquée sacrée (al-Masjid al-Harâm)
- النسائي → al-Nasâ’î
- النووي → l’imam al-Nawawî
- انس → Anas
- بدر → Badr
- بشير → Bashîr (un étudiant présent)
- بلال → Bilâl
- بنو أسد → les Banû Asad
- بنو إسرائيل → les fils d’Israël (Banû Isrâ’îl)
- تفسير السعدي → Tafsîr al-Sa‘dî
- ثابت → Thâbit (transmetteur de la chaîne du hadith)
- ثوبان → Thawbân
- جابر بن عبد الله → Jâbir Ibn ‘Abd Allah
- جبريل → Jibrîl
- حارثة → Hâritha
- حذيفة → Hudhayfa
- حضرموت → le Hadramaout
- حمزة → Hamza (un étudiant présent)
- حنين → Hunayn
- خالد → Khâlid (un étudiant présent)
- خالد بن الوليد → Khâlid Ibn al-Walîd
- خيبر → Khaybar
- دمشق → Damas
- زكريا → Zakariyyâ
- زيد → Zayd
- زيد بن ثابت → Zayd Ibn Thâbit
- زينب → Zaynab
- سعد → Sa‘d (un étudiant présent)
- سعد بن ابي وقاص → Sa‘d Ibn Abî Waqqâs
- سعيد بن المسيب → Sa‘îd Ibn al-Musayyib
- سفيان → Sufyân (transmetteur de la chaîne du hadith)
- سهل بن حنيف → Sahl Ibn Hunayf
- سورة آل عمران → la sourate Âl ‘Imrân
- سورة البقرة → la sourate al-Baqara
- سورة النساء → la sourate al-Nisâ’
- سوريا → la Syrie
- شعيب → Shu‘ayb
- صالح → Sâlih
- صنعاء → Sanaa
- صهيب → Suhayb
- طلال → Talâl
- عائشة → ‘Âisha
- عاد → les ‘Âd
- عاصم → ‘Âsim (transmetteur de la chaîne du hadith)
- عامر بن فهيرة → ‘Âmir Ibn Fuhayra
- عبد الرحمن → ‘Abd al-Rahmân (un étudiant présent)
- عبد الرحمن بن عوف → ‘Abd al-Rahmân Ibn ‘Awf
- عبد الله العجيري → ‘Abd Allah al-‘Ajîrî
- عبد الله بن عباس → ‘Abd Allah Ibn ‘Abbâs
- عبد الله بن عمر → ‘Abd Allah Ibn ‘Umar
- عبد الله بن عمرو بن العاص → ‘Abd Allah Ibn ‘Amr Ibn al-‘Âs
- عبد الله بن مسعود → ‘Abd Allah Ibn Mas‘ûd
- عبد المطلب → ‘Abd al-Muttalib (le grand-père du Prophète ﷺ)
- عثمان → ‘Uthmân
- عثمان بن عفان → ‘Uthmân Ibn ‘Affân
- عطاء → ‘Atâ’
- عكا → Acre
- علي → ‘Alî
- علي بن أبي طالب → ‘Alî Ibn Abî Tâlib
- عمار → ‘Ammâr Ibn Yâsir
- عمر → ‘Umar
- عمر بن الخطاب → ‘Umar Ibn al-Khattâb
- عمر بن عبد العزيز → ‘Umar Ibn ‘Abd al-‘Azîz
- عمرو → ‘Amr (un étudiant présent)
- عيسى → ‘Îsâ
- عيسى ابن مريم → ‘Îsâ fils de Maryam (Jésus, fils de Marie)
- عيينة بن حصن → ‘Uyayna Ibn Hisn
- فرعون → Pharaon
- فريد الأنصاري → Farîd al-Ansârî
- قريش → Quraysh
- قيصر → César
- كسرى → Chosroès
- كعب بن مالك → Ka‘b Ibn Mâlik
- لوط → Lût
- محمد → Muhammad
- مسلم → Muslim
- مصعب بن عمير → Mus‘ab Ibn ‘Umayr
- معاذ → Mu‘âdh
- معاذ بن جبل → Mu‘âdh Ibn Jabal
- مكة → La Mecque
- موسى → Mûsâ
- نوح → Nûh
- هارون → Hârûn
- هامان → Hâmân
- هرقل → Héraclius
- هود → Hûd
- ورقة بن نوفل → Waraqa Ibn Nawfal
- يأجوج ومأجوج → Ya’jûj et Ma’jûj (Gog et Magog)
- يعقوب → Ya‘qûb
- يوسف → Yûsuf

### Noms proposés (absents des livres sous cette forme) (245)

- آمنة بنت وهب → Âmina bint Wahb
- أبو أمامة صدي بن عجلان الباهلي → Abû Umâma Sudayy Ibn ‘Ajlân al-Bâhilî
- أبو القاسم السهيلي → Abû al-Qâsim al-Suhaylî
- أبو بكر الإسماعيلي → Abû Bakr al-Ismâ‘îlî
- أبو بكر بن أبي مريم → Abû Bakr Ibn Abî Maryam (transmetteur de la chaîne du hadith, à distinguer d’Abû Bakr al-Siddîq)
- أبو بكر بن حزم → Abû Bakr Ibn Hazm
- أبو بكرة نفيع بن الحارث الثقفي → Abû Bakra Nufay‘ Ibn al-Hârith al-Thaqafî
- أبو تميم الجيشاني → Abû Tamîm al-Jayshânî
- أبو حاتم الرازي → Abû Hâtim al-Râzî
- أبو حذيفة بن عتبة → Abû Hudhayfa Ibn ‘Utba
- أبو حمزة → Abû Hamza
- أبو خالد → Abû Khâlid (un étudiant présent)
- أبو خالد حكيم بن حزام → Abû Khâlid Hakîm Ibn Hizâm
- أبو خيثمة الأنصاري → Abû Khaythama al-Ansârî
- أبو ذر جندب بن جنادة → Abû Dharr Jundab Ibn Junâda
- أبو ريّة → Abû Rayya
- أبو سفيان صخر بن حرب → Abû Sufyân Sakhr Ibn Harb
- أبو سلمة بن عبد الأسد → Abû Salama Ibn ‘Abd al-Asad
- أبو طريف عدي بن حاتم الطائي → Abû Tarîf ‘Adî Ibn Hâtim al-Tâ’î
- أبو طلحة → Abû Talha
- أبو عامر الأشعري → Abû ‘Âmir al-Ash‘arî
- أبو عمر → Abû ‘Umar (un étudiant présent)
- أبو قتادة → Abû Qatâda
- أبو مالك الحارث بن عاصم الأشعري → Abû Mâlik al-Hârith Ibn ‘Âsim al-Ash‘arî
- أبو محمد الحسن بن علي → Abû Muhammad al-Hasan Ibn ‘Alî
- أبو يحيى صهيب بن سنان → Abû Yahyâ Suhayb Ibn Sinân
- أبي بن كعب → Ubayy Ibn Ka‘b
- أسامة بن زيد بن حارثة → Usâma Ibn Zayd Ibn Hâritha
- أسماء بنت عميس → Asmâ’ bint ‘Umays
- أسماء بنت يزيد بن السكن → Asmâ’ bint Yazîd Ibn al-Sakan
- أسيد → Usayd (un étudiant présent)
- أفغانستان → l’Afghanistan
- أم الدرداء → Umm al-Dardâ’
- أم حبيبة → Umm Habîba
- أم حرام → Umm Harâm
- أم حكيم بنت الحارث → Umm Hakîm bint al-Hârith
- أم سلمة → Umm Salama
- أم سليط → Umm Salît
- أم سليم → Umm Sulaym
- أم عطية → Umm ‘Atiyya
- أم عمارة → Umm ‘Umâra
- أم كلثوم → Umm Kulthûm
- أم كلثوم بنت عقبة → Umm Kulthûm bint ‘Uqba
- أم منيع → Umm Manî‘
- أمية بن أبي الصلت → Umayya Ibn Abî al-Salt
- أوطاس → Awtâs
- إبراهيم النخعي → Ibrâhîm al-Nakha‘î
- إسماعيل بن عياش → Ismâ‘îl Ibn ‘Ayyâsh
- ابن الجوزي → Ibn al-Jawzî
- ابن القطان → Ibn al-Qattân
- ابن جريج → Ibn Jurayj
- ابن جزي → Ibn Juzayy
- ابن حبان → Ibn Hibbân
- ابن عساكر → Ibn ‘Asâkir
- ابن عيينة → Ibn ‘Uyayna
- ابن منظور → Ibn Manzûr
- ابو داود الطيالسي → Abû Dâwud al-Tayâlisî (transmetteur de la chaîne du hadith, à distinguer d’Abû Dâwud, auteur des Sunan)
- اسحاق بن راهويه → Ishâq Ibn Râhawayh
- اسحاق بن عبد الله بن ابي طلحه → Ishâq Ibn ‘Abd Allah Ibn Abî Talha
- الأعماق → al-A‘mâq
- الأقرع بن حابس → al-Aqra‘ Ibn Hâbis
- الاشعث بن قيس → al-Ash‘ath Ibn Qays (transmetteur de la chaîne du hadith)
- الاغر ابن يسار المزني → al-Agharr Ibn Yasâr al-Muzanî
- الباجي → al-Bâjî
- البراء بن عازب → al-Barâ’ Ibn ‘Âzib (kunya : Abû ‘Umâra)
- الحجاج → al-Hajjâj
- الحديبية → al-Hudaybiyya
- الخضر → al-Khadir
- الخطيب البغدادي → al-Khatîb al-Baghdâdî
- الخندق → la Tranchée (al-Khandaq)
- الدارقطني → al-Dâraqutnî
- الدجال → l’Antéchrist (al-Dajjâl)
- الزبير بن العوام → al-Zubayr Ibn al-‘Awwâm
- الزرقاني → al-Zurqânî
- الزهري → l’imam al-Zuhrî
- السمعاني → al-Sam‘ânî
- السهيلي → al-Suhaylî
- الشعبي → al-Sha‘bî
- الشفاء بنت عبد الله → al-Shifâ’ bint ‘Abd Allah
- الشيخ الطريفي → cheikh al-Turayfî
- الشيخ طارق عوض الله → cheikh Târiq ‘Awad Allah
- الشيخ كشك → cheikh Kishk
- الصفا → al-Safâ
- الطيالسي → al-Tayâlisî
- العجلوني → al-‘Ajlûnî
- العرنيون → les ‘Uraniyyûn (les hommes de ‘Urayna)
- العقيلي → al-‘Uqaylî
- العماد → al-‘Imâd
- الغوطة → la Ghûta
- القرآنيون → les coranistes
- القرطبي → al-Qurtubî
- المخزومية → la femme makhzûmite
- المزي → al-Mizzî
- المسجد الاقصى → la mosquée al-Aqsâ
- المسيح الدجال → al-Masîh al-Dajjâl (le faux Messie)
- المعلمي → al-Mu‘allimî
- المهدي → al-Mahdî
- النبي → le Prophète ﷺ
- النجاشي → le Négus
- النعمان بن مقرن → al-Nu‘mân Ibn Muqarrin
- النهروان → Nahrawân
- الواقدي → al-Wâqidî
- الوليد بن المغيرة → al-Walîd Ibn al-Mughîra
- اليرموك → le Yarmûk
- بحيرا → Bahîrâ (le moine)
- براء → Barâ’ (un étudiant présent)
- برتراند رسل → Bertrand Russell
- بشر → Bishr (un étudiant présent)
- بشر بن البراء بن معرور → Bishr Ibn al-Barâ’ Ibn Ma‘rûr
- بلاد الشام → les terres du Shâm
- بنو أمية → les Banû Umayya
- بني سلمة → les Banû Salima
- بورما → la Birmanie
- بيت المقدس → Jérusalem (Bayt al-Maqdis)
- بيرحاء → Bayruhâ’ (le jardin d’Abû Talha à Médine)
- تركستان الشرقية → le Turkestan oriental
- ثابت بن اقرم → Thâbit Ibn Aqram
- ثمود → les Thamûd
- جبير بن مطعم → Jubayr Ibn Mut‘im
- جرير بن عبد الله البجلي → Jarîr Ibn ‘Abd Allah al-Bajalî
- جليبيب → Julaybîb
- جهينة → Juhayna
- جويرية → Juwayriya
- حسام عبد الله حمشو → Husâm ‘Abd Allah Hamshû
- حسان → Hassân
- حسين شواط → Husayn Shawwât
- حصار خيبر → le siège de Khaybar
- حفصة → Hafsa
- حفصة بنت سيرين → Hafsa bint Sîrîn
- حماد بن سلمة → Hammâd Ibn Salama (transmetteur de la chaîne du hadith)
- حنش الصنعاني → Hanash al-San‘ânî
- حواء → Hawwâ’ (Ève)
- خباب → Khabbâb Ibn al-Aratt
- خديجة → Khadîja
- خليل → Khalîl (un étudiant présent)
- دابق → Dâbiq
- دار الأرقم → Dâr al-Arqam
- داوود الاودي → Dâwud al-Awdî (transmetteur de la chaîne du hadith)
- ذات الرقاع → Dhât al-Riqâ‘
- رسول الله → le Messager d’Allah ﷺ
- رضوان → Ridwân (un étudiant présent)
- رقية → Ruqayya
- رقية بنت رسول الله → Ruqayya, fille du Messager d’Allah ﷺ
- ريطة بنت الحارث → Rayta bint al-Hârith
- زر بن حبيش → Zirr Ibn Hubaysh
- زياد بن عبد الله البكائي → Ziyâd Ibn ‘Abd Allah al-Bakkâ’î
- زيد بن الحباب → Zayd Ibn al-Hubâb
- سعد بن خولة → Sa‘d Ibn Khawla
- سعد بن عبادة → Sa‘d Ibn ‘Ubâda
- سعيد بن أبي عروبة → Sa‘îd Ibn Abî ‘Arûba
- سفيان بن عبد الله → Sufyân Ibn ‘Abd Allah (Abû ‘Amr / Abû ‘Amra) al-Thaqafî
- سفيان بن عبد الله الثقفي → Sufyân Ibn ‘Abd Allah al-Thaqafî (qu’Allah l’agrée)
- سلع → Sal‘
- سليم بن عامر → Sulaym Ibn ‘Âmir
- سليمان بن صرد → Sulaymân Ibn Surad
- سمية → Sumayya
- سهلة بنت سهيل → Sahla bint Suhayl
- سورة الأحزاب → la sourate al-Ahzâb
- سورة الأعراف → la sourate al-A‘râf
- سورة الأنعام → la sourate al-An‘âm
- سورة التوبة → la sourate al-Tawba
- سورة المؤمنون → la sourate al-Mu’minûn
- سورة سبأ → la sourate Saba’
- سورة غافر → la sourate Ghâfir
- سورة يونس → la sourate Yûnus
- شداد بن اوس → Shaddâd Ibn Aws (kunya : Abû Ya‘lâ)
- شعبة بن الحجاج → Shu‘ba Ibn al-Hajjâj
- شهدة الكاتبة → Shuhda al-Kâtiba
- صفوان بن عسال → Safwân Ibn ‘Assâl
- صفين → Siffîn
- صلاح الدين → Salâh al-Dîn (Saladin)
- ضماد → Dimâd
- ضمرة → Damra (transmetteur de la chaîne du hadith)
- طلحة بن عبيد الله → Talha Ibn ‘Ubayd Allah
- طليحه الاسدي → Tulayha al-Asadî
- عاصم بن عمر بن قتادة → ‘Âsim Ibn ‘Umar Ibn Qatâda
- عامر بن شراحيل → ‘Âmir Ibn Sharâhîl (al-Sha‘bî)
- عبادة بن الصامت → ‘Ubâda Ibn al-Sâmit
- عباس بن مرداس → ‘Abbâs Ibn Mirdâs
- عبد الرحمن المسلي → ‘Abd al-Rahmân al-Muslî (transmetteur de la chaîne du hadith ; nisba incertaine à la transcription)
- عبد الرحمن بن صخر → ‘Abd al-Rahmân Ibn Sakhr
- عبد السلام هارون → ‘Abd al-Salâm Hârûn
- عبد الكريم الدخين → ‘Abd al-Karîm al-Dakhîl
- عبد الله ابن بسر → ‘Abd Allah Ibn Busr
- عبد الله بن أبي أوفى → ‘Abd Allah Ibn Abî Awfâ
- عبد الله بن أم مكتوم → ‘Abd Allah Ibn Umm Maktûm
- عبد الله بن الزبير → ‘Abd Allah Ibn al-Zubayr
- عبد الله بن عثمان بن عامر بن عمرو بن كعب بن سعد بن تيم بن مرة بن كعب بن لؤي بن غالب القرشي التيمي → nom complet et généalogie d’Abû Bakr al-Siddîq
- عبد الله بن قيس → ‘Abd Allah Ibn Qays (c.-à-d. Abû Mûsâ al-Ash‘arî)
- عبد الله بن كعب بن مالك → ‘Abd Allah Ibn Ka‘b Ibn Mâlik
- عبد الله بن هبيرة → ‘Abd Allah Ibn Hubayra
- عبد الملك بن هشام المعافري → ‘Abd al-Malik Ibn Hishâm al-Ma‘âfirî
- عبد بن حميد → ‘Abd Ibn Humayd
- عبيد الله بن جحش → ‘Ubayd Allah Ibn Jahsh
- عتبة بن عبد → ‘Utba Ibn ‘Abd
- عروة بن الزبير → ‘Urwa Ibn al-Zubayr
- عطاء بن أبي رباح → ‘Atâ’ Ibn Abî Rabâh
- عقبة بن أبي معيط → ‘Uqba Ibn Abî Mu‘ayt
- عكاش ابن محصن → ‘Ukkâsha Ibn Mihsan
- عكاشة بن محصن → ‘Ukkâsha Ibn Mihsan
- عكرمة بن أبي جهل → ‘Ikrima Ibn Abî Jahl
- علي بن المديني → ‘Alî Ibn al-Madînî
- علي زين العابدين → ‘Alî Zayn al-‘Âbidîn Ibn al-Husayn Ibn ‘Alî Ibn Abî Tâlib
- عمران بن الحصين الخزاعي → ‘Imrân Ibn al-Husayn al-Khuzâ‘î (Abû Nujayd)
- عمرة بنت عبد الرحمن → ‘Amra bint ‘Abd al-Rahmân
- عمواس → ‘Amwâs
- غزة → Gaza
- غزوة تبوك → l’expédition de Tabûk
- غسان → les Ghassân
- فاطمة → Fâtima, fille du Prophète ﷺ (à distinguer de Fâtima bint al-Khattâb)
- فاطمة بنت الخطاب → Fâtima bint al-Khattâb
- فاطمة بنت قيس → Fâtima bint Qays
- قارون → Qârûn
- قصي → Qusayy
- قيس بن أبي حازم → Qays Ibn Abî Hâzim
- كريمة المروزية → Karîma al-Marwaziyya
- مؤيد → Mu’ayyad (un étudiant présent)
- محمد أكرم الندوي → Muhammad Akram al-Nadwî
- محمد بن إسحاق → Muhammad Ibn Ishâq
- محمد بن إسحاق المطلبي → Muhammad Ibn Ishâq al-Muttalibî
- محمد بن بشار → Muhammad Ibn Bashshâr (transmetteur de la chaîne du hadith)
- محمد بن زياد الألهاني → Muhammad Ibn Ziyâd al-Alhânî
- محمد بن سيرين → Muhammad Ibn Sîrîn
- محمد بن عمرو بن علقمة → Muhammad Ibn ‘Amr Ibn ‘Alqama (transmetteur de la chaîne du hadith)
- محمد هاشم بن عبد الغفور السندي الحنفي → Muhammad Hâshim Ibn ‘Abd al-Ghafûr al-Sindî al-Hanafî
- محمود بن غيلان → Mahmûd Ibn Ghaylân
- مرارة بن الربيع العمري → Murâra Ibn al-Rabî‘ al-‘Amrî
- مسلم بن الحجاج → Muslim Ibn al-Hajjâj
- مصطفى السباعي → Mustafâ al-Sibâ‘î
- مصعب بن سعد → Mus‘ab Ibn Sa‘d (transmetteur de la chaîne du hadith)
- معاذ بن أنس → Mu‘âdh Ibn Anas
- معاذة العدوية → Mu‘âdha al-‘Adawiyya
- معاوية بن صالح → Mu‘âwiya Ibn Sâlih
- معن بن يزيد بن الأخنس → Ma‘n Ibn Yazîd Ibn al-Akhnas
- ميمون بن أبي شبيب → Maymûn Ibn Abî Shabîb
- ميمون بن مهران → Maymûn Ibn Mihrân
- ميمونة → Maymûna
- نجد → le Najd
- نسيبة بنت كعب → Nusayba bint Ka‘b
- نيتشه → Nietzsche
- هلال بن أمية الواقفي → Hilâl Ibn Umayya al-Wâqifî
- هلال بن اميه → Hilâl Ibn Umayya
- يحيى بن زكريا → Yahyâ fils de Zakariyyâ
- يحيى بن معين → Yahyâ Ibn Ma‘în
- يزيد بن رومان → Yazîd Ibn Rûmân
