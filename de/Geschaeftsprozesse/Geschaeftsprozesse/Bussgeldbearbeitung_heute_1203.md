---
id: 1203
type: use_case
title: Bußgeldbearbeitung heute
kind: as_is
trigger: Ein Anhörungsbogen der Bußgeldstelle kommt per Brief im Büro an.
success: Die Bußgeldstelle kennt den Fahrer zur Tatzeit, oder die Frist des Anhörungsbogens ist verstrichen.
status: approved
links: {}
source: https://github.com/example-bleifuss/fuhrpark-konzept/issues/19
---
So bearbeitet die Fuhrparkleitung einen Strafzettel vor der Fuhrpark-App. Die Fuhrpark-App ändert diesen Ablauf in der Bußgeldbearbeitung mit der App (UC#1204).

1. Die Buchhaltung öffnet die Post und legt den Brief in das Fach der Fuhrparkleitung.
2. Die Fuhrparkleiterin liest Kennzeichen, Tatzeit und Tatort vom Anhörungsbogen ab.
3. Die Fuhrparkleiterin sucht in der Excel-Liste, wer das Fahrzeug zur Tatzeit hatte.
4. Die Fuhrparkleiterin fragt bei Disposition und Fahrern nach, wenn die Liste eine Lücke hat.
5. Die Fuhrparkleiterin legt dem Fahrer den Anhörungsbogen zur Unterschrift vor.
6. Die Fuhrparkleiterin schickt den Anhörungsbogen an die Bußgeldstelle zurück.
7. Die Buchhaltung legt eine Kopie des Briefs im Ordner „Bußgelder“ ab.

**Schwachstellen**

- **Vor Schritt 1:** Der Brief kommt zwei bis drei Wochen nach dem Verstoß. Der Anhörungsbogen lässt dann noch 2 Wochen Frist.
- **Schritt 1:** Der Brief liegt oft mehrere Tage im Fach, wenn die Fuhrparkleiterin unterwegs ist.
- **Schritt 3 und 4:** In etwa jedem dritten Fall hat die Excel-Liste eine Lücke. Die Nachfrage dauert dann bis zu zwei Wochen. Vom Verstoß bis zur Benennung vergehen so im Mittel etwa 4 Wochen.
- **Schritt 6:** 2025 verpasste der Kurierdienst zweimal die Frist. Beide Male drohte eine Fahrtenbuchauflage nach § 31a StVZO.
- **Schritt 7:** Der Ordner ist unvollständig. Die Buchhaltung fragt bei jedem Monatsabschluss nach fehlenden Belegen.

Hier entstehen zwei Geschäftsbedarfe: Strafzettel erreichen den Fahrer zu spät (CO#1210), und Tempoverstöße sind ein Kostentreiber (CO#1212).
