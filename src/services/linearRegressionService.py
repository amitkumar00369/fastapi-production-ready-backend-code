from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from joblib import dump, load
import numpy as np

class ModelService:

    @staticmethod
    def createModel(payload):
        print("total data", len(payload))

        newDict = {}
        for row in payload:
            for key, value in row.items():
                newDict.setdefault(key, []).append(value)

        # Convert to NUMERIC
        years = np.array(newDict['year'], dtype=float)
        types = np.array(newDict['type'], dtype=float)
        prices = np.array(newDict['price'], dtype=float)

        # Create matrix
        X = np.column_stack((years, types))

        print("X:", X)
        print("X shape:", X.shape)

        y = prices

        x_train, x_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=7
        )

        model = LinearRegression()
        model.fit(x_train, y_train)

        dump(model, "model.pkl")
        score = model.score(x_train, y_train)
        return {"message": "Model trained successfully","score":score}

    @staticmethod
    def predictModel(payload):
        model = load("model.pkl")

        year = float(payload["year"])
        type_ = float(payload["type"])

        input_data = [[year, type_]]

        prediction = model.predict(input_data)
        return float(prediction[0])
