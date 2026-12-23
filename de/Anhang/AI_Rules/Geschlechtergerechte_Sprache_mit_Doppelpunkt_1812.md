---
id: 1812
type: ai_rule
title: Geschlechtergerechte Sprache mit Doppelpunkt
statement: Texte des Konzepts nennen Personengruppen und Rollen in einer neutralen Form, z. B. „die Fuhrparkleitung“, oder mit Doppelpunkt, z. B. „Fahrer:innen“.
effectivity: "<=v1"
questions:
- Does the text name a person, a role or a group of people by a noun that has a female and a male form?
status: specified
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/6
---
**Entscheidung:** Das Konzept schreibt neutrale Formen und den Doppelpunkt. Es schreibt keine Paarform, kein Gendersternchen, keinen Unterstrich und kein Binnen-I. Das generische Maskulinum gilt nicht als geschlechtergerecht und steht nicht für eine gemischte Gruppe. Bis zum 23. Dezember 2026 galt die Paarform.

**Gründe:**

- Der Doppelpunkt macht Sätze kürzer. „Disponent:innen“ liest sich leichter als zwei Formen mit „und“ oder „oder“.
- Die Texte der Fuhrpark-App folgen derselben Wahl (RQ#1800). So spricht das Konzept wie das Produkt.

**So wird es angewendet:**

- Eine neutrale Form geht vor, wenn es sie natürlich gibt: „Fuhrparkleitung“, „Disposition“, „Beschäftigte“, „alle, die fahren“.
- Sonst steht der Doppelpunkt: „Fahrer:innen“, als Name einer Rolle „Fahrer:in“.
- Einen doppelten Artikel gibt es nicht. Der Satz steht im Plural, oder er nennt „diese Person“ oder „diese Rolle“.
- In einer Anforderung steht der Plural als Subjekt: „Fahrer:innen müssen …“.
- Ein Flow nennt eine benannte Person, z. B. Lena Hofmann; dort gilt ihr Geschlecht.
- Feste Begriffe des Rechts bleiben unverändert: „Halter“ (CX#1752), „Fahrer zur Tatzeit“, „Fahrzeugführer“. Sie bezeichnen eine Rechtsstellung, keine Person des Projekts.
