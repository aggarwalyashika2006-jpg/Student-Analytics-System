import joblib
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import r2_score

from data_gen import create_data

def train():
    df = create_data()

    X = df.drop("final_result", axis=1)
    y = df["final_result"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=1
    )

    model = DecisionTreeRegressor()
    model.fit(X_train, y_train)

    preds = model.predict(X_test)

    print("R2 Score:", r2_score(y_test, preds))

    joblib.dump(model, "models/model.pkl")

if __name__ == "__main__":
    train()