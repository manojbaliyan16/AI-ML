"""A small sample script: build a DataFrame and look at it."""

import pandas as pd

sales = pd.DataFrame(
    {
        "product": ["Pen", "Notebook", "Bag", "Bottle"],
        "price": [10, 50, 700, 250],
        "quantity": [100, 40, 5, 12],
    }
)

print(sales)
print()
print("Shape (rows, columns):", sales.shape)
