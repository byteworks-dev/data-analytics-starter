# Data Analytics Starter Project

## Projektbeschreibung

Dieses Projekt ist ein praxisorientiertes Data-Analytics-Projekt mit Python, SQL und pandas.

Anhand eines beispielhaften Onlineshops werden Kunden- und Bestelldaten aus einer SQLite-Datenbank ausgewertet und visualisiert.

## Technologien

- Python
- SQL
- SQLite
- pandas
- Matplotlib
- Git

## Durchgeführte Analysen

- Kundenverteilung nach Städten
- Umsatz pro Stadt
- Umsatz pro Kunde
- Umsatzentwicklung pro Tag
- Umsatz pro Monat
- Durchschnittlicher und medianer Bestellwert
- Identifikation des umsatzstärksten Tages
- Datenqualitätsprüfungen

## Visualisierungen

### Kunden pro Stadt

![Kunden pro Stadt](data/customers_per_city.png)

### Umsatz pro Stadt

![Umsatz pro Stadt](data/revenue_per_city.png)

### Umsatzentwicklung pro Tag

![Umsatz pro Tag](data/revenue_per_day.png)

### Umsatz pro Monat

![Umsatz pro Monat](data/revenue_per_month.png)

## Projektstruktur

- `data/` – generierte Diagramme und lokale Datenbank
- `sql/` – SQL-Abfragen und Datenbankskripte
- `src/` – Python-Module für Analyse, Datenbankzugriff und Visualisierung
- `main.py` – Einstiegspunkt des Projekts

## Ausführen

Das Projekt verwendet eine lokale SQLite-Datenbank und eine Python-Umgebung.

Pakete können über die Datei `requirements.txt` installiert werden:

```bash
pip install -r requirements.txt
```

Anschließend kann das Projekt gestartet werden:

```bash
python main.py
```

## Ziel

Ziel des Projekts ist es, praktische Fähigkeiten in SQL, Python, Datenanalyse und Datenvisualisierung aufzubauen und anhand eines nachvollziehbaren Projekts zu demonstrieren.