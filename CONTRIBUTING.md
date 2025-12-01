# Entwicklungsworkflow

Für jedes geplante Feature, jeden Bug und jede Idee wird ein Issue angelegt und direkt dem Projekt-Board zugewiesen. Die Gesamtheit aller offenen Issues bildet das Backlog. Issues sollten so kleinteilig formuliert sein, dass sie in kurzer Zeit (einige Stunden bis maximal zwei Tage) abgeschlossen werden können. Größere Arbeiten sind in mehrere in sich abgeschlossene Issues aufzuteilen. Jedes Issue sollte eine kurze Beschreibung, Reproduktions‑/Umsetzungsschritte, Akzeptanzkriterien und Labels enthalten.

## Branches

Jedes Feature wird in einem eigenen Branch bearbeitet. Das Namensschema ist wie folgt:

```
type/issuenr-kurze-beschreibung
```

wobei ```issuenr``` die Ticketnummer des Issues ist und ```type``` eines von ```feature``` (Implementierung eines neuen Features), ```fix``` (Beheben eines Bugs/Fehlers), ```refactor``` (Umschreiben des Codes ohne neue Funktionalität) oder ```task``` (Alle anderen Arbeiten) ist.  Beispiel:

```
feature/127-Adding-api-delete-endpoint
task/123-Update-dependencies
refactor/45-Improve-code-structure
fix/78-Fix-login-bug
```


## Commits

Die Commit-Messages sollten klar und prägnant sein und dem folgenden Schema folgen:

```
type: #IssueNummer Kurze Beschreibung

Und optional eine längere Erklärung nach einer Leerzeile.
```

Wichtig ist das Symbol ```#```, da dann der Commit automatisch durch GitHub zum Issue zugeteilt wird. Beispiel commit message: 

```
fix: #71 Removed python path from config
```

## Pull Requests

Sobald ein Issue gelöst wurde, wird ein Pull Request zum Mergen des Branches in den *develop* Branch erstellt. Der PR muss dann mindestens ein Approval bekommen und die Tests bestehen, um dann gemergt zu werden.