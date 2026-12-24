<!-- proreq:readme format=1 -->
<!-- ProReq hat dieses README beim Einrichten des Projekts geschrieben. Jetzt ist es der Text deines Projekts: Ändere es über einen Pull Request. -->

# Fuhrpark-App für den Kurierdienst Bleifuß

**Das ist das Projektbuch von Fuhrpark-App für den Kurierdienst Bleifuß.** Es enthält die Anforderungsspezifikation als Markdown-Dateien mit YAML-Kopf in Git: eine Datei je Element (Use Case, Anforderung, Regel, Testfall, …). Die Anwendung ProReq macht daraus eine Website mit demselben Inhalt: <https://demo.proreq.de/>. Änderungen kommen nur über die Warteschlange von ProReq in die Dateien: Jemand äußert einen Wunsch, ProReq prüft ihn gegen die Regeln des Projekts und schreibt ihn über einen Pull Request in den Branch `main`.

> **Ändere Dateien des Branches `main` nie direkt:** kein Commit, kein Push, keine Änderung im Web-Editor von GitHub. Eine Änderung an der Warteschlange vorbei umgeht die Prüfungen von ProReq, und das Buch lässt sich danach vielleicht nicht mehr bauen.

## So arbeitest du mit diesem Projektbuch

**Entwickler:innen.** Checke dieses Repository neben deinem Code aus und lies es nur: `git clone --branch main https://github.com/example-bleifuss/fuhrpark-konzept.git`. Mit `git pull` hältst du es aktuell. Dein KI-Agent liest die Markdown-Dateien direkt; er beginnt mit [`AGENTS.md`](AGENTS.md). Dort steht, wie das Repository aufgebaut ist und wie man ein Element umsetzt. Findest du eine Lücke oder einen Fehler, korrigiere die Datei nicht selbst, sondern melde es, wie im nächsten Abschnitt beschrieben.

**Projektleiter:innen, Architekt:innen und Mitglieder des Planungsteams.** Lies das Projektbuch unter <https://demo.proreq.de/>. Es zeigt denselben Inhalt wie die Dateien, verlinkt und nach Sichten geordnet. Auch du änderst die Dateien nicht selbst: Für eine Änderung gibt es die beiden Wege unten.

## Etwas ändern

Egal in welcher Rolle, es gibt zwei Wege:

1. **Der MCP-Server von ProReq**, für KI-Clients wie Claude, Codex oder Tabnine. Er ist in Vorbereitung.
2. **Ein Issue** in [example-bleifuss/fuhrpark-konzept](https://github.com/example-bleifuss/fuhrpark-konzept/issues). Beschreibe den Wunsch in eigenen Worten. ProReq liest ihn, fragt nach, wenn etwas unklar ist, und ändert die Dateien über einen Pull Request, der mit dem Issue verknüpft ist. Enthält dieses Repository auch Code, sodass `main` nicht sein Standard-Branch ist, braucht das Issue das Label `ProReq`; ProReq ignoriert Issues ohne dieses Label.
