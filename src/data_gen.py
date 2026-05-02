import pandas as pd
import numpy as np

def create_data(n=250):
    np.random.seed(1)

    df = pd.DataFrame({
        "study_time": np.random.randint(1, 12, n),
        "attendance_rate": np.random.randint(40, 100, n),
        "past_scores": np.random.randint(35, 100, n),
        "screen_time": np.random.randint(1, 8, n),
    })

    df["final_result"] = (
        df["study_time"] * 4 +
        df["attendance_rate"] * 0.4 +
        df["past_scores"] * 0.3 -
        df["screen_time"] * 2 +
        np.random.randint(-15, 15, n)
    )

    return df