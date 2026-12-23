---
id: 1810
type: ai_rule
title: Modalverben im Deutschen
statement: In Anforderungen und Regeln steht „muss“ für eine verbindliche Pflicht, „sollte“ für einen Wunsch und „kann“ für eine Erlaubnis.
effectivity: "<=v1"
status: specified
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/4
---
ProReq schreibt die Verbindlichkeit über das Modalverb, nicht über ein Feld (DPR#89). Für das Deutsche legt diese Regel die drei Verben fest (DPR#90):

| Deutsch | Englisch | Bedeutung |
|---|---|---|
| muss | shall | verbindlich; die Abnahme prüft es |
| sollte | should | gewünscht, aber nicht verbindlich |
| kann | may | erlaubt, aber nicht gefordert |

Die Satzschablone lautet: `[Wenn <Bedingung>,] <Subjekt> muss|sollte|kann [<Objekt>] <Verb> [<Maß>].` Steht das Subjekt im Plural, heißt es „müssen“, „sollten“ und „können“.

Beispiele:

- „Fahrer:innen müssen ein freies Fahrzeug für einen Zeitraum buchen können.“
- „Wenn ein Strafzettel hochgeladen ist, muss die Fuhrpark-App die Buchung zur Tatzeit innerhalb von zwei Sekunden anzeigen.“
- „Disponent:innen sollten eine Reservierung bis zu vier Wochen im Voraus anlegen können.“

Nicht verwendet werden „soll“, „wird“, „darf“ und „hat zu“, weil sie zwischen Pflicht und Absicht schwanken. Ein Verbot heißt „darf nicht“ und ist eine Pflicht: „Die Fuhrpark-App darf die Rangliste nur der Fuhrparkleitung zeigen.“ Besser ist meist der positive Satz mit „muss“ (DPR#112).
