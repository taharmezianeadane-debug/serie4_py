
import numpy as np

def outliers_detect(df):

    for col in df.select_dtypes(include=np.number).columns:

        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)

        IQR = Q3 - Q1

        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR

        nb_outliers = ((df[col] < lower_bound) | (df[col] > upper_bound)).sum()

        print(f"{col} : {nb_outliers} outliers")

