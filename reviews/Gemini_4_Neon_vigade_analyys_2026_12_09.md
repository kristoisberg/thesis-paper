**Teise vooru akadeemiline retsensioon ja paranduste verifitseerimine (EMSE)**

**Analüüsitud uus käsikiri:** LLM_Based_SQL_Antipattern_Detection_in_jOOQ_Code_\_An_Occurrence_Level_Evaluation_and_Repository_Study.PDF (34 lk, PDF koostatud 09.12.2026, ajaline ankur: 2026)  
**Võrdlusalused:** emse_parandusjuhised.md, Astra_ylevaadatud_Gemini_4_Neon_vigade_analyys_2026_11_30.docx ja emse_parandusjuhised_astra.md.

**Lühihinnang Astra metakriitikale:** Astra kontroll külmutatud GitHubi arhiivide vastu oli väga väärtuslik ja parandas mitmes punktis meie esimese vooru oletusi, kus meil puudus ligipääs toorandmetele (eelkõige p 1.1, 1.4, 1.5, 1.7, 2.1, 2.5 ja neli uut leidu 4.1–4.4). Nõustun ka Astra otsusega jätta kõrvale punktid 2.6 ja 3.6. Samas näitab uue PDF-i kontroll, et **osa Astra enda heaks kiidetud parandustest jäi uues versioonis rakendamata** ning uued täiendused tõid esile **neli uut ebakõla**, mis vajavad enne EMSE-le esitamist korda tegemist.

**1\. Hinnang kõigi 26 parandussoovituse lahendatusele**

| **Punkt** | **Teema**                                                                     | **Staatus uues PDF-is**                      | **Lühihinnang**                                                                                                                                                                                                                                                                                                                                                      |
| --------- | ----------------------------------------------------------------------------- | -------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **1.1**   | _Rounding Errors_ ja DOUBLE                                                   | **Lahendatud**                               | Tabel 1 (lk 4) sisaldab FLOAT, DOUBLE, or REAL ning erandit; Tabel 6 (lk 20) täpsustab prompti näited (FLOAT ja REAL).                                                                                                                                                                                                                                               |
| **1.2**   | Failivaliku filter (org.jooq / Tables / tables)                               | **Lahendatud** _(väike selguspuudus U3)_     | Jaotis 3.3 (lk 10) ja 6.1 (lk 27) on täpsed; jaotises 4.3 (lk 22) lisatud org.jooq tundlikkusanalüüs on tugev. Vaja vaid 1 fraasiga selgitada, kust 25.7 % ja 73.3 tulevad (vt **U3**).                                                                                                                                                                              |
| **1.3**   | Suuruskihtide arvud (473 / 93 / 36)                                           | **Lahendatud**                               | Jaotis 3.4 (lk 10–11) tunnistab esialgse puuduliku välistusloendi; jaotis 3.8 (lk 17) esitab täpsed arvud 473 + 93 + 36 = 602.                                                                                                                                                                                                                                       |
| **1.4**   | Kaks valimivälist _ID Required_ viidet                                        | **Osaliselt lahendatud**                     | Jaotis 4.2 (lk 19) ja 6.2 (lk 28) on parandatud, kuid **Tabeli 6 ID Required rida (lk 20) jäi ilma ristviiteta** jaotisele 4.2/6.2 (vastuolus Astra juhisega 1.4) ning murdudele 89/103 ja 920/1057 tasub lisada kümnendväärtused (0.86) ja (0.87).                                                                                                                  |
| **1.5**   | Tabelite 6 ja 7 seos, verifitseeritavus ja 9 vaieldavat _Keyless Entry_ juhtu | **Osaliselt lahendatud**                     | ID Required (5 + 4 + 7) on selgitatud. Kuid lk 20 tunnistab nüüd otse, et 9 _Keyless Entry_ juhtu loeti TP-ks **hoolimata PRIMARY KEY/UNIQUE puudumisest** (otsene vastuolu Tabeliga 1!), ilma näitamata F1-i ilma nendeta (0.76 vs. 0.86); lisaks jääb 5 ülejäänud FP→TP muutust ja 1 kadunud FN selgitamata ning individuaalsed otsused on endiselt arhiveerimata. |
| **1.6**   | _Fear of the Unknown_ reegel ja veeru NULL-lubavus                            | **Osaliselt lahendatud**                     | Tabel 1 (lk 4) ja jaotis 3.6 (lk 13) on korras, kuid **jaotisest 6.1 (lk 27) jäi välja** Astra juhendi nõutud päringutaseme (A) ühe-faili piirangu ja 16 lipu / 1 testiviite seos.                                                                                                                                                                                   |
| **1.7**   | _Fear of the Unknown_ rollipõhine testitugi (G vs A)                          | **Lahendatud** _(paljastas uue vastuolu U1)_ | Rollijaotus 35 G (19 TP, 23 FP, 16 FN) ja 1 A (0 TP, 1 FP, 1 FN) on lisatud lk 19. Kuid see lõi uue vastuolu Tabeliga 6 ja jaotisega 5.1 (vt **U1**).                                                                                                                                                                                                                |
| **2.1**   | Logimata API-tõrked ja kärpimine korpuses                                     | **Lahendatud**                               | Kogu jaotis 3.8, 4.3 ja Tabel 9 kasutavad ausalt väljendit _recorded flags_; suurte repositooriumide võrdlus (lk 23) ja 3/8 null-lipuga dublikaatgruppi (lk 23) on täpselt ja ettevaatlikult piiritletud.                                                                                                                                                            |
| **2.2**   | Testprojektide sõltumatus ja andmeleke                                        | **Osaliselt lahendatud**                     | Jaotise 3.5 algus (lk 12) on palju selgem. Kuid jaotises 6.2 (lk 28) puudub endiselt otsene viide sellele, et **sama autor**, kes uuris koodiraamatu jaoks kõiki 61 projekti, koostas ka detektori promptid; samuti on jaotises 3.5 (lk 12) lause _„distribute meaningfully across three project-disjoint partitions"_ kerges pinges 1-projekti kihtidega Tabelis 3. |
| **2.3**   | Valideerimise mõõdik, 16 konfiguratsiooni ja kiirusvõrdlus                    | **Osaliselt lahendatud**                     | Üks-ühele ümberarvutus kõigil 16 konfiguratsioonil (lk 18, d3cca39) ja Tabeli 4 pealkiri on suurepärane samm edasi. Siiski puuduvad käsikirjast (ka lisast) endiselt ülejäänud **9 konfiguratsiooni** tulemused ning jaotis 4.1 ei märgi kiirusvõrdluse juures (367 s), et Claude Opus 4.5 oli ainus väljalülitatud arutlusrežiimiga mudel.                          |
| **2.4**   | Klasside tugi abstraktis, kokkuvõttes ja Tabelis 5                            | **Lahendatud**                               | Abstrakt (lk 1), Tabel 5 (Reference projects veerg, lk 19) ja Kokkuvõte (lk 29–30) on täpsed ja tasakaalustatud.                                                                                                                                                                                                                                                     |
| **2.5**   | Kordusmärgendamine (0.94) vs. puuduvad viited                                 | **Lahendamata**                              | Astra juhendi p 2.5 pakutud lõik (kordusmärgendamise sidumine 23 puuduva _Fear of the Unknown_ viite, 9 vaieldava _Keyless Entry_ juhu ning valideerimise pingerivi määramatusega) jäi jaotistest 6.2 ja 6.5 välja.                                                                                                                                                  |
| **2.6**   | Annoteeritud (61) vs. ülejäänud korpus (541)                                  | **Õigustatult kõrvale jäetud**               | Nõustun Astraga: jaotises 4.3 (lk 22–23) ja 6.3 (lk 28) on erinevused ja ülekantavuse piirid ausalt esitatud.                                                                                                                                                                                                                                                        |
| **2.7**   | _ID Required_ nimereegli osakaal ja deterministlik võrdlus                    | **Osaliselt lahendatud**                     | Jaotises 5.2 (lk 25) jäeti lisamata isegi Astra p 2.7 lühike lause, et ainult id-nimereeglist tingitud lippude osakaalu ei mõõdetud; deterministlik baasvõrdlus puudub endiselt (strateegiline EMSE risk).                                                                                                                                                           |
| **3.1**   | Valideerimise F1 komakohad (4 → 2)                                            | **Lahendatud**                               | Jaotis 4.1 (lk 18) eemaldas 0.8839 / 0.8801 / 0.8768 ja ühtlustas 0.88-le.                                                                                                                                                                                                                                                                                           |
| **3.2**   | Testinäitajate komakohad (3 → 2)                                              | **Lahendatud**                               | Kogu artikkel (Tabelid 5, 7, 8, bootstrap, kordusmärgendamine, Abstrakt, Kokkuvõte) on ühtlaselt ja õigesti 2 komakohaga.                                                                                                                                                                                                                                            |
| **3.3**   | Tabeli 9 korduvus, tihedus ja nimetaja (601)                                  | **Lahendatud**                               | 1 komakoht, _Fear of the Unknown (A)_ selgitus ja 601 sobiva repositooriumi nimetaja mõlemas rollis on Tabelis 9 (lk 22) olemas.                                                                                                                                                                                                                                     |
| **3.4**   | Tabeli 11 protsendid (6.2 %, 6.8 %)                                           | **Lahendatud**                               | Ühtlustatud 1 komakohale (lk 23).                                                                                                                                                                                                                                                                                                                                    |
| **3.5**   | Tabeli 10 ja jaotise 4.3 tihedused/kvartiilid                                 | **Peaaegu lahendatud**                       | Kõik tihedused, korduvused ja kvartiilid on 1 komakohaga; ainsa 3-komakohalise empiirilise näitajana jäi alles Spearman ρ = 0.778 (lk 23).                                                                                                                                                                                                                           |
| **3.6**   | Tabeli 12 ümardatud protsentide summad                                        | **Õigustatult kõrvale jäetud**               | Nõustun Astraga: täisarvud ja ümardamismärkus tabelis on piisavad.                                                                                                                                                                                                                                                                                                   |
| **4.1**   | IoU F1-muutus (0.010 → < 0.01)                                                | **Lahendatud**                               | Lk 21: _„reduced the number of matched pairs from 462 to 457. Micro F1 decreased by less than 0.01 (Table 8)."_                                                                                                                                                                                                                                                      |
| **4.2**   | _Keyless Entry_ eneseviited ja auditilogid                                    | **Lahendatud** _(väike nüanss U4)_           | Tabel 1 (lk 4) ja Tabel 6 (lk 20) on parandatud; jaotises 3.6 (lk 13) jäi siiski fraas _„another table"_ lahtikirjutamata (vt **U4**).                                                                                                                                                                                                                               |
| **4.3**   | Katseetappide sisendi ja kodeeringu erinevused                                | **Lahendatud**                               | Jaotises 3.6 (lk 14–15) selgelt dokumenteeritud; jaotises 6.5 (lk 29) tasub lisada 1-lauseline ristviide.                                                                                                                                                                                                                                                            |
| **4.4**   | Katke ja reavahemiku vastavus (170 / 17)                                      | **Lahendatud**                               | Jaotise 4.3.1 alguses (lk 24) täpselt raporteeritud.                                                                                                                                                                                                                                                                                                                 |
| **L1**    | Korduv lause jaotises 6.4                                                     | **Lahendatud**                               | Eemaldatud (automaatkontroll: 0 korduvat lauset terves käsikirjas).                                                                                                                                                                                                                                                                                                  |
| **L2**    | Nähtavad andme- ja koodiviited (lk 31)                                        | **Osaliselt lahendatud** _(+ uus viga U2)_   | Lisati tekstiline viide ajaloolisele Java lähtekoodile, kuid **nähtavad URL-id ja püsitunnus (DOI) puuduvad lk 31 tekstist endiselt täielikult** (ainult peidetud PDF-hüperlingid), ning lk 29 sisaldab aegunud commit-linki (vt **U2**).                                                                                                                            |

**2\. Uued ja endiselt lahendamata probleemid + uued parandusjuhised**

**Uued probleemid (tekkinud või paljastunud uues versioonis)**

**U1. Uus sisemine vastuolu: _Fear of the Unknown_ 16 G + 1 A valenegatiivi (lk 19) vs. _"All 17 false negatives involved defaults or sentinel values"_ (Tabel 6, lk 20; jaotis 5.1, lk 25)**

- **Probleem:** Lk 19 lisatud rollijaotus näitab, et _Fear of the Unknown_ 17 valenegatiivist **16** paiknes genereeritud skeemifailides (G) ja **1** rakendus-/päringufailis (A). Tabel 1 (lk 4) seob vaikeväärtused ja _sentinel_\-väärtused aga skeemiga, samas kui päringujuhtudeks defineerib _„null-unsafe logic applied to a nullable database column"_. Väide _"All 17 false negatives involved defaults or sentinel values"_ (lk 20 ja lk 25) on seetõttu uue rollijaotusega näivas või otseses vastuolus.
- **b) Tõendite kontroll:** Kontrollige failist test-set.csv, mida täpselt kujutas endast see 1 rakendus-/päringufaili (A) _Fear of the Unknown_ valenegatiiv (kas Java-koodis olev _sentinel_\-väärtus või NULL-ebaturvaline päringutingimus).
- **a) Sõnastuse parandus (Tabel 6, lk 20 ja jaotis 5.1, lk 25):**
  - **Kui see 1 A-juht oli NULL-ebaturvaline päring (mitte vaikeväärtus/sentinel):** asendage Tabelis 6 (lk 20) ja jaotises 5.1 (lk 25) lause _"All 17 false negatives involved defaults or sentinel values."_ järgmisega:

All 16 generated-schema false negatives involved defaults or sentinel values, and one false negative was an application/query null-handling occurrence.

- **Kui ka see 1 A-juht oli rakenduskoodis kasutatud _sentinel_\-väärtus:** täpsustage Tabelis 6 (lk 20):

All 17 false negatives involved defaults or sentinel values (16 in generated-schema files and one in an application/query file).

**U2. Katkine/ebaühtlane commit-räsi link lk 29 vs. lk 31 + puuduvad nähtavad URL-id (seotud ka punktiga L2)**

- **Probleem:** Käsikirja PDF-hüperlinkide kontroll paljastas, et lk 29 (jaotis 6.5, fraas _"source-file manifest"_) viitab endiselt **vanale commit'ile bb3bf6056cc7bbda29bb0fb5f0b720e7f9d06028**, samas kui lk 31 (_Data availability_, sama fraas _"source-file manifest"_) ja kõik ülejäänud lingid lk 15, 18, 29, 31 viitavad uuele commit'ile **d3cca39938faccfeb04ec4ef48b901fb6d3323b1**. Lisaks puuduvad lk 31 tekstis endiselt **nähtavad URL-id** (trüki- ja HTML-versioonis jäävad alles vaid paljad räsid 9913a76, 80f3ff4, 245b50a, cf82fe5, d3cca39), kuigi nii algne juhend kui ka Astra (L2) soovitasid need nähtavaks teha.
- **a) Sõnastuse parandus:**
  - **Jaotis 6.5 (lk 29):** Uuendage \\href link fraasil source-file manifest commit'ilt bb3bf60... commit'ile d3cca39938faccfeb04ec4ef48b901fb6d3323b1.
  - **Data availability ja Code and materials availability (lk 31):** Asendage paljad commit-räsid nähtavate URL-idega (ja eelistatult arhiveeritud Zenodo DOI-ga). Minimaalne parandus ilma DOI-ta:

**Data availability**  
The annotated dataset, experimental outputs, prompts, and source-material references are available in the study archive (<https://github.com/kristoisberg/masters-thesis/tree/9913a76>). The replication guide (<https://github.com/kristoisberg/thesis-paper/blob/d3cca39/analysis/README.md>) indexes the preserved inputs and outputs, including the source-file manifest of paths and content hashes (corpus_source_manifest.csv). Rerunning file selection, fragment alignment, and the lexical-filter sensitivity analysis requires the historical Java source snapshot. **Code and materials availability**  
The detector source and embedded prompts are available at <https://github.com/kristoisberg/jooq-antipattern-detector> at revisions 80f3ff4 (held-out run), 245b50a (corpus run), and cf82fe5 (later release). The analysis scripts and tables for recomputing the reported results, including the one-to-one validation and lexical-filter sensitivity checks, are available at <https://github.com/kristoisberg/thesis-paper/tree/d3cca39/analysis>.

- **b) Lisatav tõend EMSE jaoks:** Enne lõplikku esitamist on tungivalt soovitatav luua kolmest külmutatud GitHubi seisust (9913a76, 80f3ff4/245b50a, d3cca39) üks püsiv **Zenodo arhiiv (DOI)** ja lisada see DOI lk 31 teksti ning kirjanduse loetellu (vastab täpselt EMSE _Research Data Policy_ soovitusele).

**U3. Ebaselge võrdlusalus uues org.jooq tundlikkusanalüüsis (jaotis 4.3, lk 22)**

- **Probleem:** Uus lõik lk 22 (read 1269–1273) järgneb vahetult _Implicit Columns (A)_ näitajale (24.2 %) ja ütleb: _"Flagged-file breadth rose from 25.7 % to 34.2 %, and density rose from 73.3 to 99.8 flags per 100 files."_ Kumbagi algväärtust (25.7 % ega 73.3) ega summat 7,888 ei ole Tabelis 9 eraldi reana olemas, mistõttu lugejal jääb arusaamatuks, miks võrdlus algab 25.7 %-st, mitte 24.2 %-st. Lisaks näitab tundlikkusanalüüs ise, et ligi kolmandik (3,541 / 10,762 = 32.9 %) rakendusfailidest ei sisalda org.jooq-d ning nende liputihedus on üle 5× madalam (19.2 vs. 99.8), mida tasub märkida ka tekstis.
- **a) Sõnastuse parandus (jaotis 4.3, lk 22, asenda laused _"Requiring the literal org.jooq marker..."_):**

Across all three application/query classes combined (7,888 recorded flags across 10,762 selected files), requiring the literal org.jooq substring retained 7,221 files and 7,208 flags. Within this stricter subset, combined application/query flagged-file breadth rose from 25.7 % to 34.2 %, and pooled density rose from 73.3 to 99.8 recorded flags per 100 files. Because queries invoked solely through generated classes can omit org.jooq while unrelated files can match Tables or tables (or org.jooq in comments), this comparison bounds sensitivity to the lexical filter.

**U4. _Keyless Entry_ eneseviidete lahknemine Tabeli 1 ja jaotise 3.6 vahel (lk 4 vs. lk 13)**

- **Probleem:** Tabel 1 (lk 4) laiendati nüüd ka eneseviidetele (_„referring to the same or another table"_), kuid jaotis 3.6 (lk 13) ütleb: _"For Keyless Entry, the schema prompt required a reference to another table with a suitable primary key in the supplied key definitions."_ Jääb ebaselgeks, kas prompt tõepoolest välistas eneseviited (lisalahknevus koodiraamatust!) ja kas eneseviiteid esines testihulgas.
- **a) Sõnastuse parandus (jaotis 3.6, lk 14, esimese lõigu lõppu):**
  - Kontrollige failist prompts.ts ja test-set.csv, kas prompt välistas eneseviited ja kas neid testihulgas esines, ning lisage 1 lause:

The schema prompt also phrased Keyless Entry in terms of references to another table rather than self-references \[; no self-referencing Keyless Entry occurrences appeared in the validation or test partitions / ; X self-referencing cases occurred in ...\].

**Endiselt lahendamata või osaliselt lahendatud probleemid varasemast voorust**

**J1 (punkt 1.4). Tabeli 6 ID Required reale puuduv ristviide ja murdude kümnendväärtused**

- **a) Sõnastuse parandus:**
  - **Jaotis 4.2 (lk 19):** Asendage _"gives ID Required recall of 89/103 and pooled micro F1 of 920/1057, compared with 920/1059 in the primary evaluation."_ järgmisega:

gives ID Required recall of 89/103 (0.86 vs. 0.85) and pooled micro F1 of 920/1057 (0.87, unchanged from 920/1059 at two decimal places).

- **Tabel 6 (lk 20), rida ID Required:** Lisage rea lõppu 1 lause (vältides tõendamata lahutamist 10-st):

Two of the 16 false negatives belonged to files outside the 502 selected test files (Section 4.2).

**J2 (punkt 1.5). _Keyless Entry_ 9 reeglivastase username-juhu mõju Tabelis 7**

- **Probleem:** Jaotises 4.2.1 (lk 20) tunnistatakse nüüd, et 9 _Keyless Entry_ vaieldavat username-juhtu loeti Tabelis 7 detektori kasuks, **kuigi sihtveerul puudus primaar- või unikaalvõti** — see rikub otseselt Tabeli 1 kriteeriumi ja SQL standardi välisvõtme nõuet. Ilma nende 9 juhuta on _Keyless Entry_ revideeritud F1 0.76 (TP=40, FP=25, FN=0), mitte 0.86, ning revideeritud mikro-F1 0.92 (TP=503, FP=33, FN=51), mitte 0.93.
- **a) Sõnastuse parandus (jaotis 4.2.1, lk 20, lause _"These decisions make the revised counts an optimistic sensitivity analysis."_ ette):**

Retaining those nine out-of-criterion username flags as false positives instead yields a Keyless Entry revised F1 of 0.76 (40 TP, 25 FP, 0 FN) and a pooled revised micro F1 of 0.92 (503 TP, 33 FP, 51 FN).

- **b) Lisatav tõend (valikuline, aga EMSE jaoks tugev):** Kui otsustate Tabeli 7 alles jätta, tasub ühe lausega täpsustada ka ülejäänud 5 _Keyless Entry_ FP→TP muutuse ja 1 eemaldatud FN-i liigitus magistritöö jaotisest 8.1.2 (samamoodi nagu tegite ID Required puhul 5 + 4 + 7).

**J3 (punkt 1.6). Päringutaseme _Fear of the Unknown_ piirang jäi jaotisest 6.1 (lk 27) välja**

- **a) Sõnastuse parandus (jaotis 6.1, lk 27, teise lõigu lõppu, pärast _"...independently of model capability."_):**

For application/query Fear of the Unknown, the query prompt received only the target file without generated table definitions and instructed the model to omit cases where column nullability was uncertain. This single-file boundary limits observability when nullability is defined only in generated schema classes; the test split contained only one application/query reference and the corpus yielded 16 flags in this role.

**J4 (punkt 2.2). Märgendaja ja prompti autori kattuvus (jaotis 6.2) + jaotise 3.5 täpsustus**

- **a) Sõnastuse parandus:**
  - **Jaotis 3.5 (lk 12):** Asendage _"The thresholds removed classes with too few occurrences or projects to distribute meaningfully across three project-disjoint partitions."_ järgmisega:

The thresholds removed the sparsest classes, although optimising the split solely for per-class occurrence balance still left three retained classes supported by only one or two projects in validation or test (Table 3).

- **Jaotis 6.2 (lk 28), teise lõigu lõppu (pärast _"...remain adapted to the observed sample."_):**

Because the same investigator who developed the annotation flowcharts across all 61 repositories also authored the universal detector prompts, familiarity with idioms from projects later assigned to the test split cannot be ruled out even though prompt iteration and configuration selection used only the training and validation partitions.

**J5 (punkt 2.3). Ülejäänud 9 valideerimiskonfiguratsiooni ja arutlusrežiimi mõju kiirusele**

- **a) Sõnastuse parandus (jaotis 4.1, lk 18):**
  - Asendage _"At 367 seconds, Claude Opus 4.5 was the fastest Zero-Shot configuration, although GLM-5 cost less."_ järgmisega:

At 367 seconds—under its reasoning-disabled configuration, whereas the other Zero-Shot models ran with reasoning enabled—Claude Opus 4.5 was the fastest Zero-Shot option, although GLM-5 cost less (\\\$11.76 vs. \\\$31.39).

- - Täpsustage lauset _"Rescoring all 16 configurations with one-to-one matching at IoU 0.50 preserved their weighted F1 ranking."_ lisades, kas ümardatud skoorid ise ka muutusid (nt _"and changed rounded weighted F1 by at most \[X\]"_).
- **b) Lisatav tõend (EMSE jaoks tugevalt soovitatav):** Lisage artikli lõppu lühike **Lisa (_Appendix A_, 16-realine tabel)** või laiendage Tabel 4 kõigi 16 mudeli-prompti kombinatsioonini (koos mõlema mõõdiku — algse kattuvuse ja üks-ühele sobituse — F1, kulu ja ajaga). See on 0 \$ lisakulu, võtab alla poole lehekülje ja välistab täielikult EMSE retsensendi kahtluse valikulise raporteerimise osas.

**J6 (punkt 2.5). Kordusmärgendamise ja viiteväljajättude mõju valideerimisele (jaotis 6.2 ja 6.5)**

- **a) Sõnastuse parandus (jaotis 6.2, lk 28, viimase lõigu lõppu, pärast _"...depend on that partition and execution."_):**

In addition, the test disagreement review exposed 23 Fear of the Unknown reference omissions and nine disputed Keyless Entry cases (Section 4.2.1); because validation also relied on the unrevised single-annotator reference, the effect of reference incompleteness on configuration rankings is unknown.

**J7 (punkt 2.7). ID Required nimereegli mõõtmata osakaal (jaotis 5.2) + strateegiline baasvõrdluse küsimus**

- **a) Sõnastuse parandus (jaotis 5.2, lk 25, teise lõigu lõppu):**

We did not quantify what share of the 3,597 ID Required corpus flags was triggered solely by the id column-naming condition rather than by a proposed natural or compound key.

- **b) Lisatav tõend (valikuline, kuid EMSE vastuvõtmise tõenäosust kõige enam tõstev täiendus):** Vt lõpphinnangu strateegilist soovitust deterministliku baasvõrdluse kohta.

**J8 (punkt 3.5 & 4.3). Pisiparandused ühtsuse tagamiseks**

- **Jaotis 4.3 (lk 23):** Asendage Spearman ρ = 0.778 → Spearman ρ = 0.78 (viimane 3-komakohaline empiiriline näitaja käsikirjas).
- **Jaotis 6.5 (lk 29):** Lisage 1 lause ristviitena jaotisesse 3.6 etappidevahelise sisendierinevuse kohta:

As detailed in Section 3.6, validation, held-out, and corpus runs also differed in key-context selection, character budgeting, and source-file decoding, whose effect on agreement or flag counts was not measured.

**3\. Lõpphinnang: kas käsikiri on sellisel kujul küps esitamiseks ajakirja _Empirical Software Engineering_?**

**Lühivastus: Peaaegu, kuid mitte päris ilma ühe lühikese lõppviimistlusringita.**

Käsikiri tegi esimesest versioonist teise versioonini **väga suure kvaliteedihüppe**. Uuring on sisuliselt aus, metoodiliselt läbipaistev, hästi struktureeritud, täpse aritmeetikaga ning vaba varasematest suurematest näivtäpsuse ja sisemise loogika probleemidest. Sellisel tasemel käsikiri **ei saaks EMSE-st tõenäoliselt kohest _desk reject_'i**, vaid läheks retsenseerimisele.

Küll aga soovitan enne esitamist teha **kaks tasandit otsuseid**:

1. **Kohustuslik lühike viimistlusring (~1 päev, 0 \$ API-kulu) — ilma selleta ei soovita esitada:**
   - Kõrvaldage punktid **U1–U4** ja **J1–J8** (eriti **U1** _Fear of the Unknown_ 16 + 1 vs. _"All 17"_, **U2/L2** nähtavad URL-id + lk 29 aegunud bb3bf60 link + soovituslik Zenodo DOI, **J2** _Keyless Entry_ konservatiivne 0.76 ilma 9 reeglivastase juhuta, **J1** Tabeli 6 ristviide, **J3/J4/J6** puuduvad kehtivusohu laused ja **J5** 16-realine valideerimistabel lisas).
   - Pärast neid parandusi on käsikiri **tehniliselt, vormiliselt ja sisemise loogika poolest puhas ning esitamiskõlblik**.
2. **Kaks sisulist EMSE retsensiooniriski (autorite strateegiline valik enne esitamist):** EMSE retsensendid küsivad _major revision_'i ringis kõige suurema tõenäosusega kahte asja, mida pelgalt kehtivusohtude peatükk ei kõrvalda:
   - **Deterministliku baasvõrdluse (_baseline_) puudumine:** Kuna 68,3% korpuse lippudest tuleb kahest suuresti süntaktilisest klassist (_Implicit Columns_ ja _ID Required_), võib EMSE retsensent küsida: _„Miks maksta LLM-ile ja taluda mittedeterminismi, kui lihtne JavaParser/AST-skript võiks samad mustrid leida?"_ Kerge AST-/regex-baasvõrdluse lisamine 502 testfailile (0 \$ kulu) muudaks käsikirja EMSE-s oluliselt tugevamaks ja kinnitaks selge hübriidjärelduse (reeglid süntaktilistele, LLM semantilistele klassidele).
   - **Ühe märgendaja piirang:** 23 puuduvat _Fear of the Unknown_ viidet näitavad, et ühe märgendaja kordusmärgendamine (0.94) ei asenda teist sõltumatut hindajat. Kui kaasautoril on võimalik enne esitamist pimesi märgendada kas või 40–50 kihistatud testfaili (ja raporteerida _inter-rater agreement_), väheneb kõige tõenäolisem EMSE metoodiline vastuväide järsult.

**Kokkuvõte:** Kui parandate ülalolevad kohustuslikud punktid **U1–U4** ja **J1–J8** (koos nähtavate URL-ide / Zenodo DOI ja 16-realise valideerimise lisatabeliga), on käsikiri **küps EMSE-le esitamiseks** (arvestades realistlikult võimalusega, et retsensendid küsivad esimeses voorus siiski deterministlikku baasvõrdlust või teise märgendaja pistelist kontrolli). Kui soovite _first-round_ riski minimeerida, lisage enne esitamist ka kerge AST-baasvõrdlus kahele domineerivale klassile.

## \>Ühe märgendaja piirang

Mida teha, kui kaasautoril puudub selleks tehniline kompetents.

See on empiirilises tarkvaratehnikas (eriti magistritöö põhjal kirjutatud artiklites) väga levinud ja täiesti mõistetav olukord. Ajakirja _Empirical Software Engineering_ (EMSE) retsensendid ei eelda, et juhendaja/kaasautor peab oskama iga uuritavat Java-raamistikku peast — nad hindavad **metoodilist ausust** ja seda, kas olemasolevat pädevust on kasutatud nutikalt riskide maandamiseks.

Allpool on **neli realistlikku ja EMSE-le sobivat lahendusteed**, reastatuna teie meeskonna (jOOQ-pädevusega esimene autor + andmebaasipädevusega kaasautor) jaoks kõige praktilisemast ja mõjukamast alates.

**1\. Kõige nutikam ja teostatavam lahendus: kaasautor hindab pimesi skeemiklasse SQL-vaate põhjal (ilma Java/jOOQ-ta)**

Vaadake, kus ühe märgendaja piirang tegelikult valus on: **mitte** päringuklassides (_Implicit Columns_ F1 = 0.96, reeglid on üheselt süntaktilised), vaid **skeemidisaini klassides** — eelkõige _Fear of the Unknown (G)_ (35/36 testiviitest, 23 puuduvat viidet) ja _Keyless Entry (G)_ (15 auditilogi, 9 vaieldavat username-juhtu). Need on **puhtalt andmebaasidisaini (SQL) otsused**, kus kaasautoril on tugevaim erialane kompetents.

- **Kuidas tehniliselt teha (Java-oskust pole kaasautoril vaja):**
  1. Esimene autor kirjutab lihtsa skripti, mis teisendab nt **30–40 juhuslikult valitud testihulga genereeritud tabeliklassi** (TableImpl) koos nende Keys.java kitsendustega inimesele loetavaks **SQL CREATE TABLE või struktureeritud tabelikirjelduse kujuks** (tabeli nimi, veerud, SQL-tüübid, NULL/NOT NULL, DEFAULT, CHECK, PRIMARY KEY, UNIQUE, FOREIGN KEY).
  2. Kaasautor märgendab selle SQL-vaate ja koodiraamatu otsustuspuude põhjal **pimesi** (nägemata ei esimese autori ega detektori tulemusi) viit skeemiklassi (_ID Required_, _Keyless Entry_, _Rounding Errors_, _31 Flavors_, _Fear of the Unknown (G)_).
  3. Esimene autor võrdleb kahe inimese otsuseid ja arvutab skeemiklassidele sõltumatu **hindajatevahelise kokkulangevuse (_inter-rater agreement_, nt Coheni** $\kappa$**tabeli-klassi tasemel või vahemiku/veeru F1)** ning arutab lahkarvamused läbi (_adjudication_).
- **Miks see EMSE-s hästi töötab:** See katab täpselt need klassid, kus inimhinnang on kõige subjektiivsem ja kus vead ilmnesid, ning kasutab kaasautori andmebaasiekspertiisi ilma jOOQ-süntaksi tundmiseta. Päringuklasside puhul jääb aus piirang, kuid kõige kriitilisem retsensendiküsimus on sisuliselt vastatud.

**2\. Väiksema töömahuga alternatiiv: pimestatud vaidlusjuhtude ja pistelise valimi ekspertiis (_Blinded Adjudication_)**

Kui isegi 30–40 skeemifaili täielik läbivaatus on liiga mahukas, saab kaasautor teha **pimestatud kinnitava hindamise (_blinded audit_)**:

- Esimene autor valmistab ette **50–60 üksikjuhtu** (segamini: testihulga lahkarvamused + kokkulangenud juhud + mõned negatiivsed kontrolljuhud), esitades iga juhu kohta lühikese SQL-ekvivalendi või skeemitabeli **ilma ütlemata, kas selle märkis inimene, detektor või kumbki**.
- Kaasautor hindab iga juhtu koodiraamatu põhjal (jah / ei / vaieldav + lühike põhjendus).
- **Kasu on kahekordne:**
  1. See annab sõltumatu kinnituse koodiraamatu tõlgendatavusele ja vähendab kinnituskalduvust (_confirmation bias_).
  2. See **lahendab ühtlasi Tabeli 7 verifitseeritavuse probleemi (punkt 1.5)** — pimeda hindamise otsused salvestatakse CSV-failina replikatsiooniarhiivi ja asendavad nõrga lause _„Only aggregate revised counts are available"_.
- **Oluline aususe reegel EMSE jaoks:** Artiklis tuleb selgelt öelda, et tegemist on _blinded audit / adjudication_'iga (mis hindab otsuste paikapidavust ja täpsust), mitte täieliku failitaseme topeltmärgendamisega (mis mõõdaks kahe inimese ühiseid väljajätmisi).

**3\. Välise Java/jOOQ-taustaga hindaja kaasamine väikesele valimile**

Kui osakonnas (doktorandid, kolleegid, lõpetanud magistrandid) või esimese autori töökohas leidub **üks Java + SQL kogemusega arendaja**, kes on nõus kulutama **3–5 tundi**:

- Piisab, kui see väline hindaja märgendab koodiraamatu otsustuspuude abil pimesi **30–40 kihistatud testfaili** (nt ~20 skeemi- ja ~20 päringufaili) ning arvutatakse _inter-rater agreement_ (Coheni $\kappa$+ esinemistaseme F1).
- Selline piiratud verifitseerimine ei eelda kaasautorlust — tavapärane EMSE praktika on tänada hindajat jaotises _Acknowledgements_ (CRediT-i järgi _Validation_ võib soovi korral olla ka kaasautorlus, kuid väike pisteline kontroll läheb enamasti tänusõnadesse).

**4\. Kui täiendavat inimhindamist enne esitamist EI tehta (kaitsetaktika EMSE jaoks)**

Ühe märgendajaga empiirilised uuringud **on EMSE-s avaldatavad**, kui piirangut ei peideta ja väited hoitakse rangelt proportsioonis. Sel juhul tehke kindlasti järgmised **kolm asja (0 tundi uut Java-märgendamist, 0 \$ kulu)**:

1. **Lisage olemasoleva 128 faili kordusmärgendamise klassipõhine jaotus:** Andmed on teil arhiivis juba olemas. Lisage lühike tabel või lause, mis näitab 30-päevase kordusmärgendamise F1-i iga seitsme säilitatud klassi lõikes eraldi (mitte ainult 19-klassi koondskoor 0.94). See näitab ausalt, millistes klassides oli märgendaja enda otsustuspuu stabiilne ja millistes kõikuv.
2. **Avaldage esimese autori lahkarvamuste ülevaatuse otsused juhtumipõhiselt (adjudication.csv):** EMSE retsensendid aktsepteerivad ühte märgendajat kordades kergemini siis, kui kõik otsused ja koodiraamatu piirjuhud on **läbipaistvalt auditeeritavad**.
3. **Säilitage range „kokkulangevuse" (_agreement_) sõnastus:** Jääge kogu artiklis järjekindlalt raamile, et mõõdate _agreement with a single-annotator, decision-tree-operationalised reference_ (mitte universaalset _ground-truth accuracy_'t), ning lisage eelmise vastuse punktis **J6** toodud lause jaotisesse 6.2 (et viiteandmestiku mittetäielikkuse mõju valideerimise pingerivile on teadmata).

**Mida kindlasti MITTE teha:** Ärge kasutage teise inimhindaja asendajana teist keelemudelit (_LLM-as-a-judge_). EMSE-s peetakse LLM-i abil loodud „teist hinnangut" LLM-detektori hindamisel metoodiliselt tsirkulaarseks ja see tekitab rohkem kriitikat kui aus ühe-märgendaja piirangu tunnistamine.

**Minu konkreetne soovitus teile**

Kui kaasautoril on tugev SQL-i ja andmebaasidisaini pädevus, on **variant 1** (esimene autor genereerib 30–40 testihulga TableImpl + Keys failist SQL DDL vaate, kaasautor hindab pimesi 5 skeemiklassi) ülekaalukalt parima kulu-kasu suhtega. See nõuab vähe aega, rakendab täpselt kaasautori tugevust ja sulgeb EMSE retsensentide kõige teravama rünnakupunkti (_Fear of the Unknown_ ja _Keyless Entry_ subjektiivsus). Kui selleks enne esitamist aega ei jää, piisab esitamiseks **variandist 4** — ning kui EMSE retsensendid _major revision_'i käigus sõltumatut kontrolli nõuavad, on teil **variant 1** kohe tagataskust võtta.