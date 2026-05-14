# Laboratorium 07 - Monitoring modelu ML w produkcji

## Cel ćwiczenia
Celem ćwiczenia było poznanie podstaw monitorowania modeli ML w środowisku produkcyjnym. Zadanie polegało na analizie danych historycznych i aktualnych oraz sprawdzeniu jakości działania modelu i wykrywaniu zmian w danych wejściowych.

---

# Zakres wykonanych prac

## Zadanie 1: Przygotowanie danych i modelu

Przygotowano dwa zbiory danych:

- **zbiór referencyjny (historyczny)** – dane użyte do treningu modelu,
- **zbiór produkcyjny (aktualny)** – dane symulujące nowe dane pojawiające się po wdrożeniu modelu.

Do klasyfikacji wykorzystano model `RandomForestClassifier`. Model został wytrenowany na danych historycznych, a następnie wykonano predykcje dla obu zbiorów, aby można było porównać ich wyniki.

---

## Zadanie 2: Wykrywanie driftu danych (Evidently AI)

Do analizy zmian w danych wykorzystano bibliotekę **Evidently AI**. Wygenerowano raport `Data Drift`, który porównuje rozkłady poszczególnych cech w danych historycznych i produkcyjnych.

### Wyniki monitoringu driftu

Raport wykazał drift w 3 z 7 kolumn (42.857%). Ponieważ liczba kolumn z wykrytym driftem nie przekroczyła ustawionego progu 0.5, cały zbiór został uznany za stabilny.

**Zrzut ekranu - Raport Data Drift:**  
![Zadanie 2](drift.png)

---

## Zadanie 3: Analiza jakości predykcji po wdrożeniu

W ostatnim etapie sprawdzono jakość działania modelu po wdrożeniu. Porównano podstawowe metryki klasyfikacji dla danych historycznych i produkcyjnych.

### Wyniki metryk jakości

| Metryka | Reference (Historyczny) | Current (Produkcyjny) |
|---|---|---|
| **Accuracy** | 1.0 | 0.353 |
| **Precision** | 1.0 | 0.411 |
| **Recall** | 1.0 | 0.673 |
| **F1-score** | 1.0 | 0.51 |

Wyniki pokazują, że model działał znacznie gorzej na danych produkcyjnych niż na danych treningowych. Może to oznaczać, że nowe dane różnią się od tych, na których model był uczony.

**Zrzut ekranu - Raport Model Performance:**  
![Zadanie 3](quality.png)

---

# Wnioski końcowe

Podczas ćwiczenia udało się poprawnie przygotować monitoring modelu ML z wykorzystaniem biblioteki Evidently AI. System pozwolił wykryć zmiany w danych oraz ocenić jakość działania modelu po wdrożeniu.

Mimo że ogólny drift danych nie przekroczył ustawionego progu, metryki jakości na danych produkcyjnych wyraźnie się pogorszyły. Pokazuje to, że monitorowanie modeli w środowisku produkcyjnym jest bardzo ważne, ponieważ pozwala szybko zauważyć spadek jakości działania modelu i reagować na pojawiające się problemy.