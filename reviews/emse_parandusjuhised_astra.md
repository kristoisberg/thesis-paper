# Parandusjuhised EMSE käsikirja autoritele

*LLM-Based SQL Antipattern Detection in jOOQ Code: An Occurrence-Level Evaluation and Repository Study*

Numbrid 1.1–3.6 vastavad algse parandusjuhendi punktidele. Roheline märge Wordi failis tähistab põhjendatud probleemi, mille parandust tuleb täpsustada. Punane tähistab soovitust vealeid kõrvale jätta. Värvita punktide senised soovitused sobivad. Kollasega on analüüsi lõppu lisatud neli uut leidu ja kaks juba algse parandusjuhendi lisas märgitud asjaolu. Ingliskeelsed lõigud on mõeldud käsikirja jaoks.

## 1. Definitsioonid, failivalik ja testiviited

### 1.1 Rounding Errors ja DOUBLE

**Täpsustada parandust.** Tabelis 1 (lk 4) lisage `DOUBLE` ligikaudsete ujukomatüüpide hulka. Jaotises 3.6 (lk 14) asendage varasema juhendi mõlemad tingimuslikud variandid ühe kontrollitud lausega.

> The Rounding Errors annotation tree included FLOAT, DOUBLE and REAL. The detector prompt gave FLOAT and REAL as examples of floating-point types. All three missed references involved DOUBLE coefficients used to calculate monetary winnings.

Puu nimetab kolme tüüpi sõnaselgelt. Viiba sõnad *such as* tähistavad näiteid. Nende kahe allika ja väljundite põhjal ei saa otsustada, kas põhjuseks oli näidete valik või rahalise kasutuse konteksti puudumine. [Märgendamispuu][round] · [Testis kasutatud viibad][prompts]

### 1.2 Failide valiku mõju nimetajale

**Täpsustada parandust.** Asendage jaotises 3.3 (lk 10) väide, et filter välistas kõik jOOQ-ga seostamata failid. Jaotises 6.1 piisab lausest selle mõju kohta. Auditit kirjeldage minevikuvormis alles pärast selle tegemist.

> We selected target files by case-sensitive path and substring tests. A file could pass the content filter if it contained org.jooq, Tables or tables, including in a comment or an unrelated identifier. The application/query denominator may therefore include files outside the intended scope.

Manifest sisaldab failiteid, rolle ja räsisid. Sõnede või importide kontrolliks on tarvis ka lähtekoodi. Kui hinnatakse kitsama filtri mõju, arvutage nii lugeja kui ka nimetaja samal failihulgal. [Manifest ja lähtefailide kättesaadavus][repl]

### 1.3 Suuruskihtide arvud

**Rakendada senist juhist.** Rakendage senist juhist jaotistes 3.4 ja 3.8 (lk 11 ja 17). Lünkadesse lähevad kontrollitud väärtused 473, 93 ja 36. Piirid tuletati esialgse failifiltriga 603 projektist. Nende säilitamine lõppkorpuses on põhjendatud. Kahe eri raami keskmiste erinevus ei tõenda iseenesest arvutusviga.

> Applying the original cutoffs to the corrected file counts placed 473 of the 602 repositories in the small stratum, 93 in the medium stratum and 36 in the large stratum.

[Repositooriumide arvud suuruskihtides][strata]

### 1.4 Kaks viidet väljaspool valitud testfaile

**Täpsustada parandust.** Lisage jaotise 4.2 avalõigu järele (lk 18) alltoodud laused. Tabeli 6 ID Required reale lisage ristviide jaotisele 6.2. Senise juhendi sõnastus “two further false negatives” ja jääk „8” eeldavad tõendamata kattumatust.

> Two ID Required references fell outside the 502 selected test files. The path filter excluded one file, and the other reference pointed to a module path absent from the source snapshot. Both count as false negatives in the primary evaluation. Restricting the comparison to references in selected files gives ID Required recall of 89/103 (0.86) and pooled micro F1 of 920/1,057 (0.87).

Esmane mikro-F1 on 920/1 059. Mõlemad murdudena erinevad tulemused ümarduvad 0,87-ni. Valitud failide näitaja hõlmab ka eel- ja järeltöötlust. [Kaks failierandit][exceptions] · [Algviidete märkused][test]

### 1.5 Tabelite 6 ja 7 vaheline seos

**Täpsustada parandust.** Lisage jaotises 4.2.1 (lk 20) tabeli 7 tõlgenduse juurde alltoodud tekst. Tabel 6 kirjeldab valitud mehhanisme. Koondarvud üksi ei näita, millised failierandid jäid revideeritud loendusse. Olemasolevad allikad lubavad osa muutustest selgitada ka tabelit eemaldamata.

> For ID Required, the original review attributed the revisions to five span corrections, four invalid reference events and seven missing events. For Keyless Entry, nine disputed username references were resolved in the detector’s favour even though the referenced username lacked a primary or unique constraint. Table 7 includes these decisions and reports an optimistic sensitivity analysis. Individual adjudication records were not retained.

Üks vahemiku parandus võib korraga muuta nii FP kui ka FN staatust. ID Required puhul selgitavad 5 + 7 muutust 12 lisandunud TP-d ning 5 + 4 muutust 9 võrra vähenenud FN-arvu. Kui autorid hindavad juhud uuesti, säilitage uued juhtumipõhised otsused ja raporteerige tegelik tulemus ka siis, kui see ajaloolistest koondarvudest erineb. [Algse ülevaatuse kirjeldus][thesis]

### 1.6 Fear of the Unknowni sõelumisreegel ja veeru NULL-lubavus

**Täpsustada parandust.** Kasutage tabelis 1 (lk 4) senise juhendi täpsustust uuringupõhise vaikeväärtuse reegli kohta. Jaotises 3.6 öelge täpselt, milline teave päringuviibale saadeti. Jaotises 6.1 siduge piirang punktis 1.7 toodud rollipõhise testitoega.

> The query prompt received the target file without the generated schema and instructed the model to omit cases where column nullability was uncertain. This limits detection when nullability cannot be established from the target file. The corpus yielded 16 application/query flags, and the test set contained only one reference in this role.

Jaotis 6.1 juba ütleb, et vaikeväärtus ei takista eksplitsiitset NULL-i. Skeemilipu alatüüpide osakaale tohib esitada pärast viidete liigitamist, arvestades, et reeglid võivad kattuda. [Testis kasutatud viibad][prompts] · [Otsustuspuu][fear]

### 1.7 Fear of the Unknowni rollipõhine testitugi

**Rakendada senist juhist.** Täitke senise juhendi tabeli 5 alaread. Skeemifailid (G) annavad 35 viidet, 19 TP, 23 FP ja 16 FN. Rakendus-/päringufailid (A) annavad 1 viite, 0 TP, 1 FP ja 1 FN. Üksik ennustus ja üksik viide paiknevad eri projektides. Juhendi tingimus „kui A = 0” ei rakendu.

> The only application/query prediction and the only application/query reference occurred in different repositories. Of the 19 matched Fear of the Unknown occurrences, all were in generated-schema files.

Roll pärineb valitud faili manifestist. Liites rollid, taastuvad tabeli 5 arvud 19, 24 ja 17. [Testiviited][test] · [536 ennustuse väljund][pred] · [Failirollid][roles]

## 2. Uuringu ülesehitus ja tulemuste tõlgendamine

### 2.1 Logimata tõrked ja kärpimine

**Täpsustada parandust.** Jaotistes 3.8 ja 4.3 kirjeldage tulemusi valitud failides salvestatud lippudena. Jätke suuruskihtide arvud alles. Lisage pärast võrdlust üks tõlgendust piirav lause. Tabeli 11 juurde saab anda tegeliku arvu, mitmes vastuolulises rühmas leidus nulltulemusega koopia.

> Large repositories yielded 80.5 recorded flags per 100 selected files, compared with 93.2 in small and 96.7 in medium repositories. The corpus run did not retain per-file completion or truncation records, so we cannot quantify their contribution to these differences. In three of the eight duplicate groups with differing event sets, at least one copy had no recorded flags.

Testi koondkirje näitab 502 päringut 502 failile. Korpuse 18 051 päringut ei anna üksikute failide lõppstaatust. Kolme rühma nulltulemus sobib nii eduka tühja vastuse kui ka tõrkega. Vaikeseadistusega kärbete arv oleks rekonstruktsioon, sest tegelik eelarve oli muudetav. [Käivituskirjed][repl] · [Failid][manifest] · [Lipud][align]

### 2.2 Testprojektide sõltumatuse ulatus

**Täpsustada parandust.** Lisage jaotise 3.5 (lk 12–13) või 6.2 vastavasse lõiku alltoodud kokkuvõte. Abstraktis ja lõppjärelduses rakendage koos punkti 2.4 parandusega. Haruldaste klasside projektiarvude esiletõstmine sobib.

> The codebook, class selection and split were informed by annotations from all 61 repositories. We subsequently developed prompts on the training projects, selected the configuration on the validation projects and evaluated it on the 20 test projects.

See piiritleb, millise otsuse tegemisel milliseid andmeid kasutati. Kontroll tuvastas ka null baitidentset faili eri jaotiste vahel. [Jaotise kontroll][inventory] · [Uuringu tööjärjestus][repl]

### 2.3 Valideerimise mõõdik ja konfiguratsiooni valik

**Täpsustada parandust.** Täiendage tabeli 4 pealkirja ja jaotist 4.1 (lk 18). Kõik 16 rida võib esitada lisatabelis. Võrdluse alus peab olema märgitud ka juhul, kui autorid arvutavad lisaks üksühele tulemused. Teatage ümberarvutuse tulemus alles pärast selle tegemist.

> Table 4 reports the non-exclusive overlap scores used for configuration selection. Results for all 16 configurations are available in the archived validation notebooks. Among the Zero-Shot runs, Claude Opus 4.5 took 367 s and cost US$31.39, whereas GLM-5 took 5,774 s and cost US$11.76. Each configuration was run once under its recorded reasoning and provider settings.

Säilitage autori algne valikupõhjendus. Üksühele lisaanalüüsis kasutage samu viiteid, 0,50 IoU-lävendit ja tugiarvuga kaalumist. Võrrelge järjestust algsega. [Kõigi konfiguratsioonide arhiiv][valid]

### 2.4 Klasside tugi abstraktis ja kokkuvõttes

**Rakendada senist juhist.** Rakendage senine soovitus abstraktis ja kokkuvõttes. Piisab ühest ühisest asendusest punktiga 2.2. Tabelisse 5 sobivad senises juhendis antud testprojektide arvud.

> Across the 20 test repositories, micro F1 was 0.87 and macro F1 was 0.79. Per-class F1 ranged from 0.48 for Fear of the Unknown to 0.97 for 31 Flavors, whose 39 reference occurrences all came from one repository.

Tabelid 3 ja 5, lk 13 ja 19. Implicit Columns annab 270/523 ehk 51,6% algviidetest.

### 2.5 Kordusmärgendamise tulemus ja puuduvad viited

**Täpsustada parandust.** Säilitage senise juhendi selgitus sama märgendaja korduvuse kohta. Asendage jaotisse 6.2 pakutud lause, mis nimetab mõlema klassi tulemusi kõrgeteks väljajätumääradeks.

> The repeat-annotation F1 of 0.94 measures within-annotator consistency. In the test disagreement review, 23 Fear of the Unknown predictions identified omissions in the original reference. For Keyless Entry, the review included nine disputed cases resolved in the detector’s favour. Shared omissions remain unmeasured, and the effect of reference errors on the validation ranking is unknown.

23/59 on osakaal detektori abiga täiendatud viidete seas. 14/49 ei ole Keyless Entry väljajätumäär, sest paranduste hulgas oli ka vahemikuparandus ja vaieldavaid otsuseid. [Algse ülevaatuse kirjeldus][thesis]

### 2.6 Annoteeritud ja ülejäänud korpuse võrdlus

**Jätta vealeid kõrvale.** Jätke käsikirja jaotise 4.3 lõigud ja tabel 10 alles. Lk 11 käib väide repositooriumide suuruskihtide osakaalude kohta. Lk 22 nimetab tekst eraldi skeemifailide osakaalud 22,9% ja 42,5% ning võrdleb tihedust kummaski failirollis. Kahe klassi laiuse ja korduvuse järjestus säilib tabeli mõlemas alamhulgas.

Jaotis 6.3 piirab ülekantavust sõnaselgelt. Andmed ei anna alust omistada erinevus mõnele rakendusfailirohkele valideerimisprojektile või järeldada, et korpuse tegelik positiivsete ennustuste täpsus peab olema madalam. Selle vealeiu alusel ei ole käsikirja vaja muuta.

### 2.7 ID Required ja deterministlik võrdlus

**Täpsustada parandust.** Jaotises 5.2 (lk 25) säilitage senine ettevaatlik sõnastus või lisage alltoodud lause. Jaotise 5.3 lõpus on kõrvutus deterministlike reeglitega juba määratletud. Uue katse korral võrrelge täielikku Implicit Columns klassi ja sõnaselgelt määratletud ID Required alamülesannet sama märgendus- ning sobitusreegliga.

> Implicit Columns and ID Required together accounted for 10,886 of 15,931 corpus flags (68.3%). We did not quantify how many ID Required flags were attributable solely to the primary-key naming rule.

49,7% on vähemalt ühe ID Required lipuga skeemifailide osakaal. Klassinimest või põhjenduses esinevast sõnest `id` üksi ei piisa, et omistada lipp ainult nimereeglile. Tabel 9, lk 21 ja jaotised 5.2–5.3, lk 25–26.

## 3. Arvandmete esitamine

### 3.1 Valideerimise F1 komakohad

**Rakendada senist juhist.** Asendage jaotises 4.1 nelja komakohaga võrdlus senise juhendi lausega. Kõigil kolmel juhtival Zero-Shot-konfiguratsioonil on F1 kahe komakohaga 0,88. Täisväärtused on arhiivis.

### 3.2 Testinäitajate komakohad

**Rakendada senist juhist.** Rakendage senise juhendi kahe komakoha reeglit tabelites 5, 7 ja 8 ning nendega seotud tekstis. Ümardage üks kord algloendustest. Näiteks 13/17 annab 0,76 ning 13/16 annab 0,81. Makrokeskmised on 0,80 / 0,81 / 0,79 ja tugiarvuga kaalutud keskmised 0,88 / 0,88 / 0,88. Tabeli 8 muutuse arvutust täpsustab allpool punkt 4.1.

### 3.3 Failisisese korduvuse ja tiheduse esitus

**Rakendada senist juhist.** Rakendage tabelile 9 senist ühe komakoha juhist. Fear of the Unknown (A) korduvus on 16/11 ehk 1,5 lippu lipustatud faili kohta. Koondtihedus on 100 × 16/10 762 ehk 0,1 lippu 100 faili kohta. Lisage tabeli alla, et selles rollis andsid 16 lippu 11 faili kümnes projektis. Mõlema failirolli repositooriumivõrdse tiheduse nimetaja on 601.

[Rollide ja nimetajate arhiivitabel][classsum]

### 3.4 Dubleeritud failide ja lippude osakaalud

**Rakendada senist juhist.** Rakendage tabelis 11 senist juhist. Kirjutage `1,109 (6.2%)` ja `1,080 (6.8%)`. Nimetajad on vastavalt 17 988 faili ja 15 931 lippu.

### 3.5 Tabeli 10 tihedused ja suuruskihtide võrdlus

**Rakendada senist juhist.** Rakendage senise juhendi ühe komakoha reeglit tabeli 10 tihedustele ja korduvusele ning jaotise 4.3 kvartiilidele. Kirjutage `80.5`, `93.2` ja `96.7` lippu 100 faili kohta. Tiheduste suhtarvude puhul sobib juhendis lubatud kahe komakoha variant (`1.47–1.56` ja `1.44–1.46`).

### 3.6 Tabeli 12 ümardatud protsentide summad

**Jätta vealeid kõrvale.** Jätke jaotis 4.3.1 ja tabeli 12 ümardamismärkus praegusele kujule. Ridade arvudest (665 + 280)/7 289 saab 13,0% ning (3 417 + 1 810 + 665 + 280 + 688)/7 289 annab 94,1%.

Tabelis on täisarvud ning märkus ümardamise kohta. Ühe komakohani ümardatud protsentide liitmisel saadavad 12,9% ja 94,0% ei osuta vastuolule. Nende lisamine tekitaks samale osasummale kaks konkureerivat väärtust.

## 4. Uued leiud

### 4.1 F1 muutus IoU-lävendite vahel

**Jaotis 4.2.1 ja tabel 8, lk 21.** Tekst annab mikro-F1 muutuseks 0,010. Äärmistel lävenditel oli vastavalt 462 ja 457 sobitatud paari. Mõlemal juhul on nimetaja 536 + 523 = 1 059. Seega on muutus 2 × (462 − 457)/1 059 = 0,00944287 ehk kolme komakohaga 0,009. Väärtus 0,010 tuleb tabelis juba ümardatud otspunktide lahutamisest.

Asendage jaotise 4.2.1 lause „Micro F1 varied by 0.010 across the tested span boundaries.” Andke esmalt täisarvuline erinevus. Kui näitajad jäävad kolme komakohaga, kasutage muutusena 0.009, kahe komakoha korral 0.01. Tabeli 8 loendused jäävad aluseks.

> Raising the IoU threshold from 0.25 to 1.00 reduced the number of matched pairs from 462 to 457. The corresponding decrease in micro F1 was less than 0.01.

### 4.2 Keyless Entry märgendamiskriteeriumi ulatus

**Tabel 1, lk 4 ning tabel 6, lk 20.** Tabel 1 piirab seose teise tabeliga. Märgendamispuu hõlmab ka eneseviiteid. Tabeli 6 viitteist auditilogitabelite valepositiivi sõltuvad veel ühest otsusest: algses märgenduses jäeti kõrvale ajaloolised viited, mille sihtrida võis hiljem kustuda. Tabeli 1 järgi ei saa seda otsust taastada.

Asendage tabelis 1 sõnad „referring to another table” fraasiga „referring to the same or another table”. Säilitage sobiva primaar- või unikaalvõtme tingimus. Lisage tabeli 6 auditilogitabelite kirjeldusse üks lause märgendaja otsuse kohta. Piirake erandit uuritud juhtudega.

> The reference annotation excluded these 15 audit-log cases because the historical records could legitimately refer to rows that no longer existed. The prompt did not specify this exception.

[Keyless Entry märgendamispuu][keyless] · [Algse ülevaatuse põhjendus][thesis]

### 4.3 Lähtekoodi ettevalmistus erines katseetappides

**Jaotis 3.6, lk 13–15 ning jaotis 6.5, lk 29.** Valideerimismärkmikud ja lõppdetektor valisid võtmekonteksti erinevalt. Valideerimisel puudus lõppdetektori märgieelarve. Ka testi ja korpuse failide dekodeerimine erines. Samad viibamallid ei taga seetõttu sama ettevalmistatud sisendit.

Lisage jaotise 3.6 lõppu kaks lauset. Kui lk 29 käsitletakse tulemuste korratavust, piisab viitest sellele kirjeldusele. Mõju F1-le või liputihedusele ei ole mõõdetud.

> The validation notebooks used a different procedure for selecting key definitions and did not apply the character budget used by the final detector. The held-out and corpus runs used identical embedded prompt templates, but the held-out reader used the Latin-1 decoder throughout, whereas the corpus reader first attempted strict UTF-8 decoding and fell back to the Latin-1 decoder.

[Replikatsioonijuhendi jaotis „File selection and prompt construction”][prep]

### 4.4 Tagastatud koodikatke ja lähtekoodi reavahemiku vastavus

**Jaotised 3.8 ja 4.3.1, lk 17 ja 23 ning tabel 12, lk 24.** Tabeli 12 liigitus põhineb detektori tagastatud katkel. Arhiivi kontrolli järgi ei mahtunud 170 Implicit Columns katket ja 17 Poor Man’s Search Engine’i katket tervikuna teatatud reavahemikku ka pärast tühimärkide ühtlustamist. Lugejal on seda vaja, et hinnata, mida katkemustrite sagedused koodi kohta näitavad.

Lisage tabeli 12 pealkirja või jaotise 4.3.1 algusse järgmised laused. Arvestage ka olukorda, kus katke sisaldab tervet tegelikku reavahemikku, kuid ulatub sellest väljapoole. Lippude klassi ega paiknemise õigsust pole selle kontrolliga hinnatud.

> After whitespace normalisation, the returned fragment was neither identical to nor fully contained in the reported source span for 170 of 7,289 Implicit Columns flags and 17 of 583 Poor Man’s Search Engine flags. Table 12 groups the fragments as returned by the detector.

Arhiivitabeli `source_span_within_archived_fragment` ja `mismatch` annavad vastavalt 70 + 100 ning 4 + 13. [Vastavus lipu kaupa][align] · [Kontrolli reegel][phase1]

## Algse parandusjuhendi kaks lisamärkust

Need kaks tähelepanekut on nüüd ka Wordi failis. Need olid varem tuvastatud ja jäävad uute leidude arvust välja.

### L1. Korduv lause

**Jaotis 6.4, lk 28.** Kustutage teine järjestikune eksemplar lausest „They also do not measure variation between repeated detector runs.” Ühest lausest piisab.

### L2. Andmete ja koodi viidete loetavus

**Data availability ja Code and materials availability, lk 30.** Lisage andmete kättesaadavuse lõigu lõppu alltoodud viide replikatsioonijuhendile. Kui andmestikul juba on püsitunnus või autorid hangivad selle, lisage täielik andmeviide ka kirjanduse loetellu. EMSE nõuab andmete kättesaadavuse deklaratsiooni ja soovitab andmeviidetes püsitunnust. DOI on üks sobiv tunnus. Avalik manifest sisaldab failinimesid ja räsisid. Lähtekoodi vajavate kordusanalüüside jaoks nimetage ka säilitatud lähtefailide tegelik ligipääsuviis, kui autorid saavad selle kinnitada.

> The replication guide lists the frozen datasets, detector revisions and analysis scripts (github.com/kristoisberg/thesis-paper/blob/80a9898/analysis/README.md). The public source manifest records file paths and content hashes. Repeating the source-based checks also requires the retained Java source snapshot.

[EMSE juhised, „Research Data Policy and Data Availability Statements”][emse] · [Replikatsioonijuhend][repl]

## Otsuste arv

| Otsus | Arv | Punktid |
|---|---:|---|
| Jätta vealeid kõrvale | 2 | 2.6, 3.6 |
| Täpsustada parandust | 10 | 1.1, 1.2, 1.4, 1.5, 1.6, 2.1, 2.2, 2.3, 2.5, 2.7 |
| Rakendada senist juhist | 8 | 1.3, 1.7, 2.4, 3.1, 3.2, 3.3, 3.4, 3.5 |
| Uus leid | 4 | 4.1–4.4 |

Arvestusühik on üks algse DOCX-i vealeid koos sellele vastava parandusjuhendi punktiga. Alampõhjendused ja esilehe kokkuvõte ei lähe eraldi arvesse.

[round]: https://github.com/kristoisberg/masters-thesis/blob/9913a7670fce52b135651f95ff18cd505c61b142/diagrams/decision/rounding-errors.puml
[fear]: https://github.com/kristoisberg/masters-thesis/blob/9913a7670fce52b135651f95ff18cd505c61b142/diagrams/decision/fear-of-the-unknown.puml
[keyless]: https://github.com/kristoisberg/masters-thesis/blob/9913a7670fce52b135651f95ff18cd505c61b142/diagrams/decision/keyless-entry.puml
[test]: https://github.com/kristoisberg/masters-thesis/blob/9913a7670fce52b135651f95ff18cd505c61b142/datasets/test-set.csv
[pred]: https://github.com/kristoisberg/masters-thesis/blob/9913a7670fce52b135651f95ff18cd505c61b142/scripts/14-evaluate-tool-localisation.ipynb
[thesis]: https://github.com/kristoisberg/masters-thesis/blob/9913a7670fce52b135651f95ff18cd505c61b142/thesis/chapters/08_analysis.tex
[valid]: https://github.com/kristoisberg/masters-thesis/tree/9913a7670fce52b135651f95ff18cd505c61b142/scripts/backups
[prompts]: https://github.com/kristoisberg/jooq-antipattern-detector/blob/80f3ff4eeabdc3fec860bc35bb9a4566fe130763/src/prompts.ts
[strata]: https://github.com/kristoisberg/thesis-paper/blob/80a9898da632ee43e81cc9404365f9f5f21c3bb1/analysis/corpus_phase3_summary.json
[exceptions]: https://github.com/kristoisberg/thesis-paper/blob/80a9898da632ee43e81cc9404365f9f5f21c3bb1/analysis/split_annotation_frame_exceptions.csv
[roles]: https://github.com/kristoisberg/thesis-paper/blob/80a9898da632ee43e81cc9404365f9f5f21c3bb1/analysis/split_source_manifest.csv
[inventory]: https://github.com/kristoisberg/thesis-paper/blob/80a9898da632ee43e81cc9404365f9f5f21c3bb1/analysis/split_file_inventory_summary.json
[classsum]: https://github.com/kristoisberg/thesis-paper/blob/80a9898da632ee43e81cc9404365f9f5f21c3bb1/analysis/corpus_phase2_class_summary.csv
[manifest]: https://github.com/kristoisberg/thesis-paper/blob/80a9898da632ee43e81cc9404365f9f5f21c3bb1/analysis/corpus_source_manifest.csv
[align]: https://github.com/kristoisberg/thesis-paper/blob/80a9898da632ee43e81cc9404365f9f5f21c3bb1/analysis/corpus_flag_alignment.csv
[phase1]: https://github.com/kristoisberg/thesis-paper/blob/80a9898da632ee43e81cc9404365f9f5f21c3bb1/analysis/corpus_phase1_summary.json
[repl]: https://github.com/kristoisberg/thesis-paper/blob/80a9898da632ee43e81cc9404365f9f5f21c3bb1/analysis/README.md
[prep]: https://github.com/kristoisberg/thesis-paper/blob/80a9898da632ee43e81cc9404365f9f5f21c3bb1/analysis/README.md#file-selection-and-prompt-construction
[emse]: https://link.springer.com/journal/10664/submission-guidelines#research-data-policy-and-data-availability-statements
