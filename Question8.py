import pandas as pd

data = {
    "A": [1, 2, 2, 1],
    "B": [3.1, 4.2, 1.5, 6.3],
    "C": [800, 150, 400, 210]
}

# 1. create a dataframe using the provided column data
df = pd.DataFrame(data)

# 2. add a new column derived from existing columns
df['D'] = df['A'] * df['B']

# 3. print the final dataframe
print(df)