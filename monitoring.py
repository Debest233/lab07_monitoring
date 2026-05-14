import pandas as pd
from sklearn.datasets import make_classification
from sklearn.ensemble import RandomForestClassifier

from evidently import Report
from evidently.presets import DataDriftPreset
from evidently import Dataset
from evidently import DataDefinition
from evidently import BinaryClassification
from evidently.presets import ClassificationPreset



X_train, y_train = make_classification(
    n_samples=500,
    n_features=5,
    random_state=42
)

df_train = pd.DataFrame(
    X_train,
    columns=[f"feature_{i}" for i in range(5)]
)

df_train["target"] = y_train


X_prod, y_prod = make_classification(
    n_samples=300,
    n_features=5,
    random_state=999
)

df_prod = pd.DataFrame(
    X_prod,
    columns=[f"feature_{i}" for i in range(5)]
)

df_prod["target"] = y_prod

# Trenowanie modelu

model = RandomForestClassifier(random_state=42)

model.fit(
    df_train.drop("target", axis=1),
    df_train["target"]
)

# Predykcje

df_train["prediction"] = model.predict(
    df_train.drop("target", axis=1)
)

df_prod["prediction"] = model.predict(
    df_prod.drop("target", axis=1)
)

print("Trening:")
print(df_train.head())

print("\nPredykcja:")
print(df_prod.head())

print("\nInformacje o danych:")
print(df_train.info())

print("\nLiczba rekordów train:", len(df_train))
print("Liczba rekordów prod:", len(df_prod))

# Raport data drift

drift_report = Report(
    metrics=[
        DataDriftPreset()
    ]
)

drift_result = drift_report.run(
    reference_data=df_train,
    current_data=df_prod
)

drift_result.save_html("data_drift_report.html")

print("\nRaport driftu zapisany")

# Raport klasyfikacji

from evidently import Report
from evidently import Dataset
from evidently import DataDefinition
from evidently import BinaryClassification
from evidently.presets import ClassificationPreset

# definicja danych
data_definition = DataDefinition(
    classification=[
        BinaryClassification(
            target="target",
            prediction_labels="prediction"
        )
    ]
)

train_dataset = Dataset.from_pandas(
    df_train,
    data_definition=data_definition
)

prod_dataset = Dataset.from_pandas(
    df_prod,
    data_definition=data_definition
)

classification_report = Report(
    metrics=[
        ClassificationPreset()
    ]
)

classification_result = classification_report.run(
    reference_data=train_dataset,
    current_data=prod_dataset
)

# zapis HTML
classification_result.save_html("classification_report.html")

print("Raport klasyfikacji zapisany")