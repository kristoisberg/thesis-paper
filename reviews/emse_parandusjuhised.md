# Parandusjuhised käsikirja esitamiseks ajakirja *Empirical Software Engineering* (EMSE)

**Käsikiri:** *LLM-Based SQL Antipattern Detection in jOOQ Code: An Occurrence-Level Evaluation and Repository Study* (K. Isberg, E. Eessaar)  
**Sihtajakiri:** *Empirical Software Engineering* (Springer, `10664`)  
**Keel ja stiil:** Kõik alltoodud ingliskeelsed asenduslõigud järgivad käsikirja olemasolevat briti inglise keele stiili (*analysing, operationalised, characterised, minimised, normalised, artefacts, behaviour*). Nurksulgudes tähised (nt `[N]`, `[X %]`) näitavad väärtusi, mis tuleb arvutada külmutatud replikatsiooniarhiivist (`9913a76`, `bb3bf60`, `80a9898`).

> [!IMPORTANT]
> **EMSE retsensentide vaatenurk:** *Empirical Software Engineering* (ning ACM SIGSOFT Empirical Standards) on eriti range viies valdkonnas: (1) väidete ja tegeliku tõendusbaasi range vastavus, (2) võrdlusbaas (*baseline*), (3) katseandmete leke ja valikukriteeriumide täielik läbipaistvus, (4) nimetajate ja puuduvate/ebaõnnestunud mõõtmiste aus arvestamine ning (5) verifitseeritavus ja reprodutseeritavus. Allolevates juhistes on iga probleem tähistatud prioriteediga (**Kriitiline**, **Oluline**, **Vormistuslik**).

---

## 1. Faktivigade ja sisemiste vastuolude parandamine

### 1.1 *Rounding Errors* operatsionaalne definitsioon vs. `DOUBLE`-tüüpi valenegatiivid (**Oluline**)

* **a) Sõnastuse parandus:**
  * **Kustuta / Asenda:** Tabelis 1 (lk 4), rea `Rounding Errors` lahter `Annotation criterion`:
    > `A schema stores an exact fractional quantity in FLOAT or REAL rather than DECIMAL or NUMERIC (Karwin 2023, Ch. 10).`
  * **Asenda järgmise tekstiga:**
    > `A schema stores an exact fractional quantity in an approximate binary floating-point type (FLOAT, REAL, or DOUBLE PRECISION / DOUBLE) rather than DECIMAL or NUMERIC (Karwin 2023, Ch. 10).`
  * **Kuhu lisada täiendav selgitus:** Jaotise 3.6 (lk 14) lõigu *"The validation set lacked Keyless Entry cases..."* lõppu (pärast lauset *"...exclusion of range comparisons in the prompts."*). Kui detektori promptis oli `DOUBLE` välja jäetud (või kui `DOUBLE` oli promptis olemas, kuid mudel eiras koefitsiente), lisage täpselt üks kahest variandist:
    > *Variant 1 (kui promptis puudus DOUBLE):* `Similarly, the Rounding Errors prompt explicitly named FLOAT and REAL but omitted DOUBLE, leaving DOUBLE columns representing exact monetary coefficients unflagged in the held-out run.`
    > *Variant 2 (kui prompt sisaldas DOUBLE-t):* `Although the Rounding Errors prompt covered binary floating-point types including DOUBLE, the detector still missed DOUBLE columns whose exact monetary use was only apparent from downstream calculation context.`
* **b) Lisatavad või eemaldatavad tõendid:**
  * Kontrollige külmutatud promptifailist (`9913a76/prompts`) täpselt üle, kas `DOUBLE` / `DOUBLE PRECISION` oli `Rounding Errors` promptis loetletud, ja valige selle põhjal ülalolev Variant 1 või Variant 2. Lisage replikatsioonijuhendisse viide vastavale promptireale.

---

### 1.2 „Asjakohaste failide“ definitsioon vs. alamsõnefilter `org.jooq` / `Tables` / `tables` (**Kriitiline**)

* **a) Sõnastuse parandus:**
  * **Kustuta / Asenda:** Jaotises 3.3 (lk 10), esimese lõigu kaks viimast lauset (*"This definition excluded Java files with no observable connection to the analysed database-access representation."*) ja teise lõigu lause (*"A target file had to contain at least one of org.jooq, Tables, or tables, and could not match an excluded path fragment or generated-artifact signature."*).
  * **Asenda jaotise 3.3 (lk 10) teise lõigu vastav osa järgmisega:**
    > `File selection operationalised this scope through case-sensitive path and substring tests: a target file had to contain at least one of org.jooq, Tables, or tables and could not match an excluded path fragment or generated-artefact signature. Because Tables and tables are literal substring matches rather than resolved Java imports, the filter is a high-recall lexical heuristic that can admit non-jOOQ Java files containing those tokens in unrelated identifiers, comments, or string literals.`
  * **Kuhu lisada:** Jaotise 6.1 (*Construct validity*, lk 27) neljanda lõigu (*"The corpus measures use role-eligible files as denominators..."*) esimese ja teise lause vahele:
    > `Moreover, because target-file discovery relied on case-sensitive substring matching for org.jooq, Tables, or tables, non-jOOQ Java files containing the word tables or Tables can enter the application/query denominator. In a random audit of [N_audit] application/query files lacking org.jooq imports, [K_non_jooq] ([P_non_jooq] %) had no observable connection to jOOQ, which means pooled application/query breadth and density can be slightly underestimated.`
* **b) Lisatavad või eemaldatavad tõendid:**
  * **Kohustuslik tõend EMSE jaoks (kiire skript olemasoleval manifestil `corpus_source_manifest.csv`):** Arvutage korpuse `10 762` rakendus-/päringufaili lõikes täpselt välja:
    1. Mitu faili sisaldas `org.jooq` (tõeline jOOQ viide)?
    2. Mitu faili valiti **ainult** alamsõne `Tables` või `tables` alusel (ilma `org.jooq`-ta)?
    3. Kontrollige väikest juhuslikku valimit (nt 50–100 faili ainult `tables`/`Tables`-grupist), kui suur osa neist on tõelised mitte-jOOQ failid, **või** (veel tugevam lahendus) lisage jaotisesse 4.3 tundlikkusanalüüsi rida (*„Restricting the application/query denominator to the [N_strict] files containing org.jooq yields Implicit Columns breadth of [X] % and density of [Y]“*).

---

### 1.3 Suuruskihistuste (31 / 94) arvutusaluse vastuolu ja puuduvad 602-korpuse kihisuurused (**Oluline**)

* **a) Sõnastuse parandus:**
  * **Kustuta / Asenda:** Jaotises 3.4 (lk 11), esimese lõigu teine lause (*"Repository size was the number of relevant files under the definition above."*) ja teise lõigu viimane lause (*"These fixed groups describe the preliminary corpus used when the sample was drawn."*).
  * **Asenda jaotise 3.4 (lk 11) alguses:**
    > `Repository size at sampling time was measured as the count of relevant files under an initial exclusion list for irrelevant generated artefacts (Section 6.2).`
  * **Asenda jaotise 3.4 (lk 11) teise lõigu lõpus:**
    > `The resulting breakpoints of 31 and 94 files classified 467 repositories as small, 100 as medium, and 36 as large in that preliminary 603-repository frame. After refining the generated-file exclusion list and removing one late-stage duplicate, the final 602-repository analysis corpus contained 17,988 relevant files (mean 29.9 files per repository), yielding [N_small] small (<= 31 files), [N_medium] medium (32--94 files), and [N_large] large (> 94 files) repositories under the same cutoffs.`
  * **Kuhu lisada:** Jaotises 3.8 (lk 17), lause *"small repositories contain at most 31 files, medium repositories contain 32 to 94, and large repositories contain more than 94."* järele:
    > `We retained these pre-established numeric cutoffs for comparability with the sampling strata; applying them to the corrected 602-repository counts yields [N_small] small, [N_medium] medium, and [N_large] large repositories.`
* **b) Lisatavad või eemaldatavad tõendid:**
  * Arvutage tabelist `bb3bf60` (normaliseeritud korpuse tabelid) täpsed repositooriumide arvud `[N_small]`, `[N_medium]` ja `[N_large]` lõpliku 602 repositooriumi ja 17 988 korrigeeritud faili pealt (ning kontrollige, kas suurte repositooriumide tihedus `80.5` jääb madalamaks ka siis, kui lävendid `29.9` ja vastav teine keskmine arvutatakse uuesti lõpliku 602 korpuse pealt — selle 1-lauseline kinnitus sulgeb iga retsensendi kahtluse).

---

### 1.4 Kaks *ID Required* viidet testfailidest, mida detektorile kunagi ei saadetud (**Oluline**)

* **a) Sõnastuse parandus:**
  * **Kuhu lisada:** Jaotises 4.2 (lk 18), kohe esimese lõigu lõppu (pärast lauset *"...were 0.86, 0.88, and 0.87."*):
    > `Two of the 105 ID Required reference spans belonged to files excluded by the detector's file filter (Section 6.2) and were therefore never submitted to the LLM. Keeping them in the denominator evaluates the end-to-end pipeline (file selection plus LLM); excluding those two out-of-scope references increases ID Required recall from 0.85 to 0.86 (89/103) and leaves pooled micro F1 unchanged at 0.87.`
  * **Kustuta / Asenda:** Tabelis 6 (lk 20), rea `ID Required` lahter:
    > `Six false negatives involved primary-key columns named id. One false positive proposed an unsuitable natural key. Residual disagreements comprise 12 false positives and 10 false negatives.`
  * **Asenda järgmisega:**
    > `Six false negatives involved primary-key columns named id, and two further false negatives belonged to files excluded by the path/module filter before LLM submission (Section 6.2). One false positive proposed an unsuitable natural key. The remaining 12 false positives and 8 false negatives reflected annotation omissions, disputed synthetic-key decisions, or span errors.`
* **b) Lisatavad või eemaldatavad tõendid:**
  * Eraldage selgelt **tervikkonveieri (*end-to-end*) hindamine** (523 viidet, sh 2 filtri viga) ja **puhta LLM-i hindamine** (521 esitatud failide viidet) — arvud saab arvutada otse Tabelist 5 ilma uute katseteta (`ID Required` recall `89/103 = 0.86`, F1 `0.87`; koond-FN `61`, recall `460/521 = 0.88`, micro F1 `0.87`).

---

### 1.5 Tabeli 6 ja Tabeli 7 vastuolu ning verifitseerimatud revideeritud loendused (**Kriitiline**)

* **a) Sõnastuse parandus:**
  * **Kustuta / Asenda:** Jaotises 4.2.1 (lk 20) lõik *"After the detector-informed review, the revised counts were 512 true positives..."* ning Tabeli 7 pealkiri (*"Only aggregate revised counts are available, which limits verification of individual annotation changes."*) — kui üksikuid muudatusi **ei ole võimalik** uuesti rekonstrueerida.
  * **Kui üksikuid muudatusi EI saa taastada, eemaldage Tabel 7 põhitekstist (vt punkt b) ja asendage lõik järgmisega:**
    > `Qualitative review of detector disagreements also indicated that a substantial share of apparent false positives—particularly in Fear of the Unknown (23 of 24), Keyless Entry (up to 14 of 30 missing or disputed cases), and ID Required (up to 12 of 13)—reflected omissions or borderline decisions in the single-annotator reference rather than unambiguous detector errors. Because individual adjudication records were not preserved at the occurrence level, we do not report revised precision or F1 scores as secondary metrics and retain the original reference counts (Table 5) as the sole quantitative benchmark.`
  * **Kui üksikud muudatused ON võimalik testihulga 76 FP ja 63 FN uuesti läbivaatamisega (139 juhtu — väike, ~2–3 tunni töö!) dokumenteerida CSV-failina:** säilitage Tabel 7, lisage replikatsiooniarhiivi fail `test_disagreement_adjudication.csv` (koos iga juhu ID, faili, rea, vana/uue otsuse ja põhjendusega), ning parandage Tabelis 6 *Keyless Entry* ja *ID Required* read nii, et *missing*, *disputed*, *out-of-scope* ja *span-boundary* arvud summeeruksid täpselt Tabeli 7 muutustega (`+12 FP→TP`, `-9 FN`, `+14 FP→TP`, `-1 FN`). Samuti ärge liigitage *vaieldavaid* (*disputed*) juhtumeid ühepoolselt TP-ks, vaid esitage need eraldi vahemikuna (*conservative vs. lenient adjudication*).
* **b) Lisatavad või eemaldatavad tõendid:**
  * **EMSE kuldreegel:** Verifitseerimatu tabel (*„Only aggregate revised counts are available, which limits verification“*) on EMSE-s peaaegu kindel *major revision* põhjus. Valige üks kahest puhtast teest:
    1. **Eelistatud tee (tugevdab artiklit märgatavalt):** vaadake 76 FP ja 63 FN (või 4 muutunud klassi lahkarvamused) uuesti läbi, salvestage juhtumipõhine audititabel (`adjudication.csv`) arhiivi ja eristage seal rangelt *selged viitevead* (*clear reference omissions*), *vaieldavad juhud* (*disputed*) ja *filtri väljajätud*.
    2. **Kiire tee (eemaldab haavatavuse):** eemaldage Tabel 7 ja revideeritud mikro-F1 (`0.932`) artiklist täielikult ning jätke alles ainult kvalitatiivne veamehhanismide ülevaade (Tabel 6).

---

### 1.6 *Fear of the Unknown* operatsionaalne definitsioon vs. Karwin ja ühe-faili arhitektuur (**Kriitiline**)

* **a) Sõnastuse parandus:**
  * **Kustuta / Asenda:** Tabelis 1 (lk 4), rea `Fear of the Unknown` lahter `Annotation criterion`:
    > `A schema uses a semantically meaningless sentinel for missing data, or a nullable column has a non-NULL default or business logic that treats it as non-null. Query occurrences involve null-unsafe logic applied to a nullable database column. Java-only null handling and query values supplied from Java are excluded (Karwin 2023, Ch. 14).`
  * **Asenda järgmisega:**
    > `A schema uses a semantically meaningless sentinel for missing data, or—as a broader study-specific screening rule beyond Karwin (2023, Ch. 14)—a nullable column declares a non-NULL default or is treated as non-null in business logic. Query occurrences involve null-unsafe logic applied to a nullable database column. Java-only null handling and query values supplied from Java are excluded.`
  * **Kuhu lisada arhitektuurilise piirangu selgitus:** Jaotise 3.6 (lk 13) kolmanda lõigu (*"Schema prompts also included key definitions selected by path proximity..."*) lõppu:
    > `Query prompts received only the target application/query file without generated table definitions or key context. Consequently, the detector could not directly observe column nullability in application/query files or cross-file business logic in generated-schema files—information that was accessible to the human annotator for Fear of the Unknown.`
  * **Kuhu lisada:** Jaotise 6.1 (*Construct validity*, lk 27) teise lõigu lõppu:
    > `Conversely, query prompts lacked generated table definitions, preventing the detector from verifying whether columns referenced in query predicates were nullable. The very small number of application/query Fear of the Unknown flags (16 across 10,762 files) must therefore be interpreted as reflecting this single-file observability boundary rather than the absence of null-unsafe queries.`
* **b) Lisatavad või eemaldatavad tõendid:**
  * Lisage jaotisesse 4.2 (või Tabeli 5 joonealusesse märkusesse) lahutus, mitu 36-st *Fear of the Unknown* testiviitest olid skeemitasemel `(G)` (ja neist mitu olid pelgalt `nullable + non-NULL DEFAULT` vs. tõelised *sentinel*-väärtused) ning mitu olid päringutasemel `(A)`. See näitab lugejale kohe, kui suurt rolli mängis laiendatud `DEFAULT`-reegel võrreldes Karwini klassikalise definitsiooniga.

---

### 1.7 *Fear of the Unknown* rollide `(G)` ja `(A)` lahknevus RQ1 (Tabel 5) ja RQ2 (Tabel 9) vahel (**Oluline**)

* **a) Sõnastuse parandus:**
  * **Kuhu lisada:** Tabeli 5 (lk 19) pealkirja lõppu (või eraldi alaridadena Tabelis 5) ja jaotise 4.2 (lk 19) teksti:
    > `In the held-out test set, [N_G] of the 36 Fear of the Unknown references ([TP_G] TP, [FP_G] FP, [FN_G] FN) occurred in generated-schema files (G) and [N_A] ([TP_A] TP, [FP_A] FP, [FN_A] FN) in application/query files (A).`
  * *(Kui `[N_A] = 0`, lisage kohe järgmine täpsustav lause):*
    > `Because the held-out test set contained no application/query Fear of the Unknown references, the 16 corpus flags reported for Fear of the Unknown (A) in Table 9 have no held-out agreement estimate.`
* **b) Lisatavad või eemaldatavad tõendid:**
  * Arvutage külmutatud testitulemustest (`9913a76` / `80a9898`) *Fear of the Unknown* testitulemused rollide `(G)` ja `(A)` kaupa eraldi ning esitage need Tabelis 5 kahe alareana (samas struktuuris nagu Tabelis 9).

---

## 2. Loogikavigade ja argumentatsioonilünkade parandamine

### 2.1 Korpuse logimata API-tõrked ja sisendi kärpimine vs. järeldused tiheduse kohta (**Kriitiline**)

* **a) Sõnastuse parandus:**
  * **Kustuta / Asenda:** Jaotises 3.8 (lk 16), lause *"All 15,931 flags belonged to the 17,988 selected files. These files form the denominators for the file-normalised measures."*
  * **Asenda järgmisega:**
    > `All 15,931 flags belonged to the 17,988 selected files, which form the denominators for the file-normalised measures. Because the corpus execution did not retain per-file request-completion or truncation logs (Section 6.5), files whose requests failed after two retries cannot be distinguished from files with zero detections; all corpus breadth and density values therefore represent observed lower bounds over the selected file frame.`
  * **Kustuta / Asenda:** Jaotises 4.3 (lk 22), laused *"Large repositories contain 43.8 % of relevant files and 39.8 % of flags. Their broad density is 80.50, below the small- and medium-repository densities of 93.19 and 96.65."*
  * **Asenda järgmisega:**
    > `Large repositories contain 43.8 % of relevant files and 39.8 % of flags, yielding a lower observed broad density (80.5 flags per 100 files) than small (93.2) and medium (96.7) repositories. However, because corpus request failures and prompt truncations were not logged (Section 6.5), we cannot determine how much of this difference reflects genuine coding differences versus higher truncation or retry-failure rates in larger repositories.`
  * **Kuhu lisada:** Jaotise 4.3 (lk 23) lõigu *"Eight groups of byte-identical files have inconsistent sets of detector events..."* lause *"The requests could still differ in attached key context or other inputs."* järele:
    > `In addition, because per-file API failures were unlogged in the corpus run, an inconsistent group where one copy yielded zero events could reflect an unrecorded request failure rather than contextual variation.`
* **b) Lisatavad või eemaldatavad tõendid:**
  * **Oluline tugevdav tõend olemasolevatest failidest (ilma uue LLM-kuluta!):** Kuigi API-logid puuduvad, **on teil olemas kõik 17 988 sihtfaili ja nende `Keys.java` kontekstifailid**. Kirjutage lihtne staatiline skript, mis arvutab **deterministlikult**:
    1. Mitu 17 988-st korpuse päringust ületas vaikimisi `240 000` tähemärgi eelarve (täpne kärbitud sihtfailide ja kärbitud `Keys`-failide arv, sh eraldi väikeste, keskmiste ja suurte repositooriumide kaupa!). See asendab nõrga lause *"The number of requests affected by input truncation was not recorded"* täpse mõõdetud faktiga!
    2. Kas need 8 ebajärjekindlat dublikaatgruppi (Tabel 11) sisaldasid ühe koopia puhul täpselt `0` sündmust (viide API-tõrkele) või erinevaid mitte-null sündmuste hulki (viide mittedeterminismile / võtmekontekstile).

---

### 2.2 Andmeleke „held-out“ väites ja 1-projekti tugi seemneotsingu järel (**Kriitiline**)

* **a) Sõnastuse parandus:**
  * **Kustuta / Asenda:** Abstraktis (lk 1) fraas *"On a project-disjoint test set of 20 repositories"* → asenda: *"On a 20-repository project-disjoint evaluation split"*. Sama täpsustus sissejuhatuses (lk 2, RQ1) ja kokkuvõttes (lk 29): vältige terminit *„held-out“* ilma kvalifitseeriva viiteta sellele, et koodiraamat ja jaotus põhinesid 61-repositooriumilisel valimil.
  * **Kustuta / Asenda:** Jaotises 3.5 (lk 12), lause *"The threshold removed classes whose few events or projects could not be distributed meaningfully across three project-disjoint partitions."*
  * **Asenda järgmisega:**
    > `The threshold removed the sparsest classes, although optimising the split solely for per-class occurrence balance (rather than project count) still left three retained classes represented by only one or two repositories in validation or test (Table 3).`
  * **Kuhu lisada:** Jaotise 6.2 (*Internal validity*, lk 27) teise lõigu lõppu (pärast *"...remain adapted to the observed sample."*):
    > `Crucially, because the same author who refined the annotation flowcharts across all 61 repositories also authored the universal detector prompts, indirect knowledge of coding idioms from projects later assigned to the test split could have influenced prompt wording and synthetic examples even though quantitative prompt tuning used only the training and validation partitions. The test metrics should therefore be read as project-disjoint evaluation within the annotated sample rather than as a strictly blind external benchmark.`
* **b) Lisatavad või eemaldatavad tõendid:**
  * Lisage Tabelisse 3 (või Tabelisse 5) selge visuaalne märgis (nt tärn `*` klassidel, mille testitugi on ≤ 3 projekti: *31 Flavors* [1], *Rounding Errors* [2], *Keyless Entry* [3], *Poor Man's Search Engine* [3]), et lugeja ei tõlgendaks neid võrdväärsetena 16–20 projekti toega klassidega (*Implicit Columns*, *ID Required*).

---

### 2.3 Valideerimise ja testi erinev sobitusmõõdik, 9 varjatud konfiguratsiooni ja segatud kiirusvõrdlus (**Kriitiline**)

* **a) Sõnastuse parandus:**
  * **Kuhu lisada (erinev sobitusmõõdik):** Jaotises 3.6 (lk 14), lõigu *"Validation precision counted predictions..."* lõppu:
    > `Because this non-exclusive validation rule can reward duplicate or merged overlapping predictions more generously than the strict one-to-one matching used in Section 3.7, we recomputed validation agreement for all configurations under the one-to-one matching procedure [ja kinnitage, kas pingerida muutus või jäi samaks].`
  * **Kustuta / Asenda (mudelivalik ja kiirus):** Jaotises 4.1 (lk 18), teine lõik:
    > `We selected Claude Opus 4.5 with Zero-Shot prompts, reasoning disabled, and temperature 0.0. Its weighted F1 was 0.8839, compared with 0.8801 for GPT-5.2 and 0.8768 for GLM-5 with Zero-Shot prompts. At 367 seconds it was the fastest Zero-Shot configuration, although GLM-5 cost less. ...`
  * **Asenda järgmisega:**
    > `Across all 16 evaluated configurations (Table 4), the three stronger Zero-Shot models achieved virtually identical reference-support-weighted F1 (0.88 for Claude Opus 4.5, GPT-5.2, and GLM-5), while Chain-of-Thought and Tree-of-Thought-inspired prompts with Claude Opus 4.5 reached 0.90 at higher cost and latency. We selected Claude Opus 4.5 with Zero-Shot prompts (reasoning disabled, temperature 0.0) as a pragmatic accuracy--throughput trade-off for scaling to 17,988 corpus files: under its non-reasoning configuration it completed the 1,159-file validation pass in 367 s, whereas the reasoning-enabled models required 2,423--5,774 s. Because runtime directly reflects differences in reasoning mode and provider routing rather than intrinsic model efficiency, and because GLM-5 Zero-Shot achieved comparable agreement at roughly one-third of the API cost (\$11.76 vs. \$31.39), the configuration comparison should be viewed as an engineering selection under fixed execution settings rather than a controlled model benchmark.`
* **b) Lisatavad või eemaldatavad tõendid:**
  * **Kohustuslik tõend EMSE jaoks (olemasolevatest arhiivimärkmikest `9913a76/scripts/backups`):**
    1. **Laiendage Tabel 4 kõigi 16 kombinatsioonini** (4 mudelit × 4 prompti) — 9 lisarida võtab vähem kui kolmandiku leheküljest ja eemaldab kohe kahtluse valikulisest raporteerimisest (*cherry-picking*)!
    2. **Arvutage Tabel 4 ümber sama üks-ühele sobitusalgoritmiga** (jaotis 3.7), mida kasutati testihulgal! Kuna kõigi 16 valideerimiskäivituse toorväljundid on arhiivis säilinud, on see puhtalt lokaalne Python-skript (0 \$ API-kulu) ja parandab korraga ühe kõige ilmsematest metoodilistest ebakõladest.

---

### 2.4 Üldistushüpe 1-projekti tulemusest ja makro-F1 puudumine abstraktis ning kokkuvõttes (**Oluline**)

* **a) Sõnastuse parandus:**
  * **Kustuta / Asenda:** Abstraktis (lk 1), laused:
    > `On a project-disjoint test set of 20 repositories, the detector achieved micro F1 0.869. Per-class F1 ranged from 0.481 to 0.974, showing substantial variation in agreement with the reference annotations across antipattern classes.`
  * **Asenda järgmisega:**
    > `On a 20-repository project-disjoint evaluation split, the detector achieved micro F1 0.87 (dominated by Implicit Columns, 52 % of reference spans) and macro F1 0.79. Per-class F1 ranged from 0.48 (Fear of the Unknown) to 0.97 (31 Flavors, supported by a single test repository), showing substantial variation in both agreement and project support across classes.`
  * **Kustuta / Asenda:** Kokkuvõttes (lk 29), teine lause:
    > `The detector achieved micro F1 0.869 on held-out projects, with per-class F1 ranging from 0.481 to 0.974.`
  * **Asenda järgmisega:**
    > `The detector achieved micro F1 0.87 and macro F1 0.79 on the 20-project evaluation split, with per-class F1 ranging from 0.48 to 0.97 (where the highest score reflects 39 occurrences from a single test repository).`
* **b) Lisatavad või eemaldatavad tõendid:**
  * Lisage Tabelisse 5 (lk 19) eraldi veerg `Test repos` (vastavad arvud Tabelist 3: `20, 16, 3, 5, 1, 3, 2`) ning lisage Tabeli 5 lõppu ka read `Macro average` (`0.80 / 0.81 / 0.79`) ja `Support-weighted average` (`0.88 / 0.88 / 0.88`), nii et iga klassi tugi ja koondkeskmised oleksid tabelis kohe kõrvuti nähtavad.

---

### 2.5 Ühemärgendajalise usaldusväärsuse (`0.938`) ja tegeliku väljajätmismäära (29–39%) pinge (**Kriitiline**)

* **a) Sõnastuse parandus:**
  * **Kuhu lisada:** Jaotises 3.4 (lk 12), viimase lõigu lause *"The exercise measures within-annotator stability across the original annotation scope. Independent annotation and adjudication were unavailable."* järele:
    > `Because high within-annotator repeatability can coexist with systematic omissions that the same annotator repeats across passes, Section 4.2.1 separately examines reference omissions uncovered during test-set disagreement review.`
  * **Kuhu lisada:** Jaotises 6.2 (*Internal validity*, lk 27) esimese lõigu lõppu (ning viitena jaotise 6.5 esimese lõigu lõppu, lk 29):
    > `In addition, the high omission rates exposed in Fear of the Unknown (23 omissions relative to 36 original test references) and Keyless Entry (up to 14 missing or disputed cases relative to 36) indicate that the unrevised single-annotator reference contained class-specific noise. Because validation model selection (Section 4.1) also relied on unrevised annotations from the same annotator, configuration rankings—especially among closely tied models—may be sensitive to reference completeness.`
* **b) Lisatavad või eemaldatavad tõendid:**
  * **Tugev valikuline tõend (kui soovite EMSE-s *minor revision*-it ühe märgendaja kriitika vältimiseks):** Paluge teisel sõltumatul hindajal (nt kaasautoril E. Eessaarel või jOOQ-kogemusega kolleegil) anoteerida pimesi juhuslik alamvalim testihulga failidest (nt 50–60 faili, kihistatuna 7 klassi vahel, sh *Fear of the Unknown* ja *Keyless Entry*) ning raporteerige tegelik *inter-rater agreement* (nt Cohen's kappa faili-klassi tasemel ja vahemiku F1). Kui seda enne esitamist teha ei saa, lisage Tabelisse 3.4/6.5 ka **klassipõhine** kordusmärgendamise F1 (olemasolevast 128 faili kordusmärgendamise andmestikust!) — näidates ausalt, kas kordusmärgendamise saagis oli `Fear of the Unknown` ja `Keyless Entry` klassides madalam kui `Implicit Columns` klassis.

---

### 2.6 Anoteeritud valimi (61 repo) ja ülejäänud korpuse (541 repo) struktuurne nihe (**Oluline**)

* **a) Sõnastuse parandus:**
  * **Kustuta / Asenda:** Jaotises 4.3 (lk 22), lause *"The same breadth and repetition pattern holds outside the annotated sample (Table 10)."* ning järgneva lõigu lõpp (*"Both the file mix and the higher density within application/query files contribute to the pooled difference."*).
  * **Asenda jaotise 4.3 (lk 22) vastav lõik järgmisega:**
    > `Although the qualitative breadth-versus-repetition contrast between ID Required and Implicit Columns persists outside the annotated sample (Table 10), the file composition and flag density differ markedly between the 61 sampled repositories and the remaining 541 repositories. Generated-schema files account for 42.5 % of eligible files outside the sample versus 22.9 % inside it, and pooled Implicit Columns density is 62 % higher outside the sample (72.0 vs. 44.5 flags per 100 files). Because repository-level stratification by total file count does not balance the ratio of generated-schema to application files—and a few large application-heavy repositories in the validation partition (1,159 of the 2,170 sampled files) heavily weight the pooled annotated share—corpus-wide flag totals contain a larger proportion of schema-role flags (50.5 %) than the test split. Since held-out precision was lowest for schema classes such as Keyless Entry (0.54) and Fear of the Unknown (0.44), the test-set micro F1 (0.87) cannot be extrapolated as an estimate of expected corpus-wide precision.`
* **b) Lisatavad või eemaldatavad tõendid:**
  * Lisage Tabelisse 10 (või 1 lausena selle alla) **repositooriumide-võrdse (*repository-equal*) keskmise ja mediaani** võrdlus 61 anoteeritud vs. 541 ülejäänud repositooriumi vahel (lisaks koondatud *pooled* väärtustele). See näitab kohe ära, kas 22,9% vs. 42,5% erinevus tulenes 1–2 ülisuurest rakenduse-raskest repositooriumist 61 valimis (valimi juhuslik klastermõju) või süstemaatilisest erinevusest repositooriumide vahel!

---

### 2.7 Mõisteline nihe *ID Required* klassis ja deterministliku baasvõrdluse puudumine (**Kriitiline**)

* **a) Sõnastuse parandus:**
  * **Kuhu lisada (*ID Required* tõlgendus):** Jaotise 5.2 (lk 25) teises lõigus, asendage lause *"File coverage therefore partly reflects how widely this naming choice occurs."* järgmisega:
    > `Because naming a surrogate primary key id is a widespread convention in Java and ORM ecosystems regardless of whether a viable natural key exists, ID Required file coverage (49.7 %) primarily measures adherence to this operational naming rule rather than confirmed schema-design defects. Separating flags triggered solely by the id naming convention from those proposing a natural or compound key is therefore essential before interpreting this figure as antipattern prevalence.`
  * **Kuhu lisada (baasvõrdluse puudumine):** Jaotise 6.1 (*Construct validity*, lk 27) või jaotise 6.4 (*Conclusion validity*, lk 28) lõppu:
    > `Finally, because we evaluated only LLM configurations without a deterministic AST or rule-based baseline, our results establish occurrence-level agreement for the LLM detector but do not demonstrate that an LLM outperforms or justifies its cost relative to static rules—particularly for syntactically regular classes such as Implicit Columns and the naming-rule subset of ID Required, which together account for 68.3 % of all corpus flags.`
* **b) Lisatavad või eemaldatavad tõendid:**
  * **Kaks väikese töömahuga, kuid EMSE-s tohutu kaaluga tõendit (0 \$ API-kulu):**
    1. **Lahutage *ID Required* testihulga (102 ennustust) ja korpuse (3 597 lippu) tulemused kaheks:** (i) primaarvõti nimega `id` vs. (ii) muu nimega surrogaatvõti koos soovitatud loomuliku/liitvõtmega. Seda saab teha lihtsa regulaaravaldise/skriptiga juba salvestatud koodifragmentide ja selgituste peal!
    2. **Lisage kerge deterministlik baaslahendus (*baseline*) testihulgal (502 faili)** kahele domineerivale klassile (`ID Required` `id`-nimereegel + `Implicit Columns` jOOQ API mustrid `selectFrom`, `select()`, `fields()`, `asterisk()`, `returning()`, `returningResult()` — nt JavaParseri või regulaaravaldiste skriptiga). Kui selgub, et deterministlik baas saavutab `ID Required` (`id`-reeglil) ja `Implicit Columns` klassides nt F1 ≥ 0.95 nullkuluga ja < 1 sekundiga, samas kui LLM on vajalik semantiliste klasside (*Keyless Entry*, *Rounding Errors*, *Fear of the Unknown*) jaoks, muutub teie artikli **teaduslik panus ja soovitus (hübriidarhitektuur: AST/reeglid süntaktilistele klassidele + LLM semantilistele klassidele)** EMSE jaoks kordades tugevamaks!

---

## 3. Arvandmete täpsuse ja komakohtade (näivtäpsuse) parandamine

> [!TIP]
> **Ühtne vormistusreegel kogu käsikirjale (EMSE standard):**
> * **Klassifitseerimismõõdikud (P, R, F1, bootstrap-vahemikud, kordusmärgendamine):** läbivalt **2 komakohta** (nt `0.87`, `0.48`, `0.97`). (Erandiks jääb ainult seemneotsingu deterministlik optimeerimisfunktsioon `0.5168`, kus 4 komakohta eristavad miljoni seemne seast miinimumi.)
> * **Protsendid ja liputihedused (lippe 100 faili kohta) ning korduvused (lippe faili kohta):** läbivalt **1 komakoht** (nt `42.5 %`, `6.2 %`, `67.7`, `2.8`).

### 3.1 Valideerimise F1 (4 komakohta tekstis vs. 2 komakohta Tabelis 4 vs. 3 komakohta Tabelites 5–8) (**Oluline**)

* **a) Sõnastuse parandus:**
  * **Kustuta / Asenda:** Jaotises 4.1 (lk 18), lause:
    > `Its weighted F1 was 0.8839, compared with 0.8801 for GPT-5.2 and 0.8768 for GLM-5 with Zero-Shot prompts.`
  * **Asenda järgmisega:**
    > `All three leading Zero-Shot models achieved a weighted F1 of 0.88 (differing by less than 0.01 on the 581-occurrence validation split).`
* **b) Lisatavad või eemaldatavad tõendid:**
  * Eemaldage nelja komakohaga arvud (`0.8839`, `0.8801`, `0.8768`) tekstist; täpsed ümardamata väärtused jäävad vajadusel kättesaadavaks replikatsiooniskriptis (`80a9898`).

---

### 3.2 Kolm komakohta väikese valimiga klassipõhistes P/R/F1 mõõdikutes ($N = 13\text{–}65$) (**Oluline**)

* **a) Sõnastuse parandus:**
  * **Asenda arvud Tabelis 5 (lk 19) kahe komakohaga:**
    * `Implicit Columns`: `0.98`, `0.94`, `0.96`
    * `ID Required`: `0.87`, `0.85`, `0.86`
    * `Keyless Entry`: `0.54`, `0.97`, `0.69`
    * `Fear of the Unknown`: `0.44`, `0.53`, `0.48`
    * `31 Flavors`: `0.97`, `0.97`, `0.97`
    * `Poor Man's Search Engine`: `0.76`, `0.62`, `0.68`
    * `Rounding Errors`: `1.00`, `0.81`, `0.90`
    * `Micro total`: `0.86`, `0.88`, `0.87`
    * *(Lisatavad read)* `Macro average`: `0.80`, `0.81`, `0.79`; `Support-weighted average`: `0.88`, `0.88`, `0.88`.
  * **Ühtlusta ka seotud kohad 2 komakohale:**
    * Jaotis 3.4 (lk 12, kordusmärgendamine): `precision 0.97, recall 0.91, and F1 0.94` (ja jaotis 6.5, lk 29: `0.94`).
    * Jaotis 4.2 (lk 18–19), Tabel 7 (kui säilib: `0.97`, `0.96`, `0.86`, `0.82`; micro `0.96`, `0.91`, `0.93`), Tabel 8 (`0.86 / 0.88 / 0.87` lävenditel 0.25 ja 0.50; `0.85 / 0.87 / 0.86` lävenditel 0.75 ja 1.00; tekst lk 21: *"Micro F1 varied by 0.01 (0.86 to 0.87)"*), bootstrap lk 21 (`precision 0.80 to 0.93`, `recall 0.82 to 0.91`, `F1 0.82 to 0.91`), jaotis 5.1 (lk 24: `0.98` ja `0.54`), Abstrakt (lk 1) ja Kokkuvõte (lk 29).
* **b) Lisatavad või eemaldatavad tõendid:**
  * Lisage Tabeli 5 pealkirja lühike märkus: `Metrics are reported to two decimal places because per-class support ranges down to 16 references across 1--2 repositories; exact TP, FP, and FN counts allow full recalculation.`

---

### 3.3 *Fear of the Unknown (A)* korduvus (`1.45`, $N = 11$) ja Tabeli 9 veergude täpsuse ühtlustamine (**Vormistuslik / Oluline**)

* **a) Sõnastuse parandus:**
  * **Asenda Tabelis 9 (lk 21)** `Repetition` ja `Density pooled / repo.` veerud 1 komakohaga:
    * `Implicit Columns (A)`: `2.8` | `67.7 / 92.6`
    * `ID Required (G)`: `1.0` | `49.8 / 59.9`
    * `Keyless Entry (G)`: `1.7` | `29.8 / 17.8`
    * `Fear of the Unknown (G)`: `1.8` | `17.2 / 20.6`
    * `Fear of the Unknown (A)`: `1.5†` | `0.1 / 0.2` (koos tabeli joonealuse märkusega `†Based on only 11 flagged files across 10 repositories.`)
    * `31 Flavors (G)`: `1.3` | `5.4 / 4.7`
    * `Poor Man's Search Engine (A)`: `1.8` | `5.4 / 4.3`
    * `Rounding Errors (G)`: `1.9` | `9.2 / 7.6`
    * `Any retained class (All)`: `2.1` | `88.6 / 93.6`
  * **Ühtlusta ka tekstis:** Abstrakt (lk 1), jaotis 4.3 (lk 22) ja Kokkuvõte (lk 29): `2.80` → `2.8`, `1.00` → `1.0`, `2.83` → `2.8`.
* **b) Lisatavad või eemaldatavad tõendid:**
  * Lisage Tabeli 9 pealkirja, mitmel 602-st repositooriumist oli $F_{rc} > 0$ (st vähemalt üks sobiv fail) rollis `G` ja rollis `A`, et `repo.` (repositooriumide-võrdse tiheduse) nimetaja oleks lugejale täielikult läbipaistev.

---

### 3.4 Protsentide ebaühtlane komakohtade arv Tabelis 11 (`6.17 %`, `6.78 %`) (**Vormistuslik**)

* **a) Sõnastuse parandus:**
  * **Kustuta / Asenda:** Tabelis 11 (lk 23):
    * `1,109 (6.17 %)` → `1,109 (6.2 %)`
    * `1,080 (6.78 %)` → `1,080 (6.8 %)`
* **b) Lisatavad või eemaldatavad tõendid:**
  * Lisatõendeid pole vaja; parandus ühtlustab Tabeli 11 täpsuse Tabelitega 9, 10 ja 12 (kõik korpuse osakaalud 1 komakohaga).

---

### 3.5 Kaks komakohta tihedustel ja kvartiilidel Tabelis 10 ning jaotises 4.3 (**Vormistuslik / Oluline**)

* **a) Sõnastuse parandus:**
  * **Asenda Tabelis 10 (lk 22)** veergudes `Repetition` ja `Density` kõik väärtused 1 komakohaga:
    * `ID Required (G)`: `1.0 / 52.5`, `1.0 / 49.6`, `1.0 / 49.8`
    * `Implicit Columns (A)`: `2.6 / 44.5`, `2.8 / 72.0`, `2.8 / 67.7`
    * `Any retained class`: `2.2 / 63.8`, `2.1 / 92.0`, `2.1 / 88.6`
  * **Asenda jaotises 4.3 (lk 22) tekstis:**
    * `(110.79 versus 118.31 flags per 100 files)` → `(110.8 versus 118.3 flags per 100 files)`
    * `(78.03 versus 47.58)` → `(78.0 versus 47.6)`
    * `pooled density is 88.56 ... mean is 93.63, and the median is 83.46, with an interquartile interval of 51.28 to 120.00` → `pooled density is 88.6 ... mean is 93.6, and the median is 83.5, with an interquartile interval of 51.3 to 120.0`
    * `Spearman ρ = 0.778` → `Spearman ρ = 0.78`
    * `80.50, below the small- and medium-repository densities of 93.19 and 96.65` → `80.5, below the small- and medium-repository densities of 93.2 and 96.7`
    * `1.47 to 1.56 times` ja lk 23 `1.44 to 1.46 times` → `1.5 to 1.6 times` ja `1.4 to 1.5 times` (või säilitada 2 komakohta ainult suhtarvudel, kuna vahemik `1.44–1.46` vajab 2 komakohta ülemise ja alumise piiri eristamiseks).
* **b) Lisatavad või eemaldatavad tõendid:**
  * Lisatõendeid pole vaja; arvutused põhinevad olemasolevatel toorloendustel.

---

### 3.6 Ümardamisest tingitud näiv ebakõla jaotise 4.3.1 teksti ja Tabeli 12 ridade vahel (**Vormistuslik**)

* **a) Sõnastuse parandus:**
  * **Kustuta / Asenda:** Jaotises 4.3.1 (lk 23), esimese lõigu kaks viimast lauset ja teise lõigu viimane lause:
    > `Explicit field-array and asterisk patterns contributed a further 945 flags, or 13.0 %. Named recurring categories accounted for 94.1 % of the class flags.`
    > `Named recurring categories accounted for 93.7 %.`
  * **Asenda järgmisega:**
    > `Explicit field-array and asterisk patterns contributed a further 945 flags, or 13.0 % (computed from raw counts; 12.9 % when summing the rounded shares in Table 12). Named recurring categories accounted for 6,860 of 7,289 flags, or 94.1 % (94.0 % from rounded table rows).`
    > `Named recurring categories accounted for 546 of 583 flags, or 93.7 %.`
* **b) Lisatavad või eemaldatavad tõendid:**
  * Toorloenduste (`6,860 of 7,289` ja `546 of 583`) lisamine teksti võimaldab lugejal vahesummasid otse Tabeli 12 veeru `Flags` põhjal kontrollida.

---

## Lisa: Kaks EMSE esitamiseks kriitilist vormistus- ja avatud teaduse parandust

1. **Dubleeritud lause eemaldamine (jaotis 6.4, lk 28):** Kustutage teine koopia korduvast lausest *"They also do not measure variation between repeated detector runs. They also do not measure variation between repeated detector runs."*
2. **Nähtavad püsiviited (*Data / Code Availability*, lk 30):** Praegu on jaotistes *Data availability* ja *Code and materials availability* näha ainult 7-kohalised Giti commit-räsid (`9913a76`, `bb3bf60`, `80f3ff4`, `245b50a`, `cf82fe5`, `80a9898`), mille GitHubi URL-id on peidetud ainult PDF-i hüperlinkidesse. *Empirical Software Engineering* (ja Springer Nature *Open Science* poliitika) nõuab **nähtavaid püsiviiteid (eelistatult Zenodo/Figshare DOI arhiveeritud hetktõmmisele)**, mis töötavad ka trükiversioonis ja sõltumatult GitHubi konto elueast. Arhiveerige külmutatud repositooriumid Zenodosse ja lisage lk 30 teksti nähtav DOI-link.
