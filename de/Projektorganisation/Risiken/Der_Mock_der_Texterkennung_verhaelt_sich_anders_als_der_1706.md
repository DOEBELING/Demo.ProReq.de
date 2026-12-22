---
id: 1706
type: occurrence
title: Der Mock der Texterkennung verhält sich anders als der echte Dienst
kind: risk
status: occurred
probability: 3
impact: 2
category: technical
links:
  affects: [1668, 1604]
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/131
---
Auf der Testumgebung ersetzt ein Mock den Texterkennungsdienst (RQ#1668). Neue Formulare von Bußgeldstellen fallen dort nicht auf.

**Eingetreten:** Im November 2026 las der echte Dienst die Tatzeit auf dem neuen Formular einer Bußgeldstelle als Datum der Ausstellung (EV#1034). Die Fuhrparkleitung hat drei Bescheide von Hand korrigiert.

**Maßnahmen:** Jedes neue Formular kommt als erfundenes Muster in die Tests der Abnahmeumgebung, die den echten Dienst nutzt. Die App zeigt die erkannte Tatzeit groß an, damit die Fuhrparkleitung sie vor dem Speichern prüft.
