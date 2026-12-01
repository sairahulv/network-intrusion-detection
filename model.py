
import numpy as np
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score


def train_model():
    np.random.seed(42)

    n = 10000

    intrusion = np.random.choice(
        [0, 1], size=n, p=[0.35, 0.65]
    )

    df = pd.DataFrame({
        "duration": np.where(
            intrusion == 1,
            np.random.randint(100, 2000, n),
            np.random.randint(1, 500, n)
        ),
        "packets": np.where(
            intrusion == 1,
            np.random.randint(500, 5000, n),
            np.random.randint(10, 1000, n)
        ),
        "bytes_sent": np.where(
            intrusion == 1,
            np.random.randint(50000, 500000, n),
            np.random.randint(1000, 50000, n)
        ),
        "failed_logins": np.where(
            intrusion == 1,
            np.random.poisson(5, n),
            np.random.poisson(0.5, n)
        ),
        "port": np.random.choice(
            [22, 23, 80, 443, 3389, 8080], n
        ),
        "connections": np.where(
            intrusion == 1,
            np.random.randint(15, 100, n),
            np.random.randint(1, 30, n)
        ),
        "unusual_activity": np.where(
            intrusion == 1,
            np.random.beta(5, 2, n),
            np.random.beta(2, 6, n)
        )
    })

    df["intrusion"] = intrusion

    X = df.drop("intrusion", axis=1)
    y = df["intrusion"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        class_weight="balanced"
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)

    return model, df, accuracy
  
