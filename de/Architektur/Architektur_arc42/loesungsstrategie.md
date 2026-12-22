---
type: context_page
title: Grundsätze der Lösung
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/33
arc42_chapter: 4
---
# Grundsätze der Lösung

Die Fuhrpark-App ist eine App für beide Plattformen und ein Backend im Rechenzentrum des Kurierdienstes. Die Tabelle nennt für jedes Qualitätsziel den Ansatz und wo er genauer steht.

| Qualitätsziel | Ansatz | Details |
|---|---|---|
| Vertraulichkeit der Verstöße | Die Auswertung kennt nur Pseudonyme; Namen löst nur der Buchungsdienst auf. | ARC9#1683, ARC5#1652 |
| Vertraulichkeit der Verstöße | Anmeldung nur mit Firmenkonto und zweitem Faktor über OpenID Connect. | ARC9#1684 |
| Buchung auch ohne Netz | Die App hält die eigenen Buchungen und reicht Rückgaben über eine Warteschlange nach. | ARC9#1685 |
| Schnelle Buchung am Morgen | Ein eigener Buchungsdienst im Backend, getrennt von Belegen und Auswertung. | ARC5#1651 |
| Verfügbar in der Servicezeit | Betrieb auf der Plattform des Kurierdienstes mit dessen Sicherung und Überwachung. | ARC9#1682 |

Drei weitere Grundsätze folgen aus den Kosten und den Vorgaben des Kunden:

- **Eine Codebasis für iOS und Android.** Das hält Wartung und Tests klein (ARC9#1680).
- **Texterkennung einkaufen, nicht bauen.** Ein Dienst in der EU liest die Bescheide besser als das Gerät (ARC9#1681).
- **Gebaut wird nur in der Pipeline des Kunden.** Das ist eine Vorgabe (RQ#1615); die Umgebungen zeigt die Verteilungssicht.
