# Importing libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import requests

# 1️⃣ NumPy: Create array and calculate mean
numbers = np.arange(1, 11)  # Array from 1 to 10
mean_value = np.mean(numbers)
print("Mean of numbers 1 to 10:", mean_value)

# 2️⃣ Pandas: Load a small dataset and show summary
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Age': [25, 30, 35, 40],
    'Score': [88, 92, 85, 90]
}
df = pd.DataFrame(data)
print("\nSummary Statistics:")
print(df.describe())

# 3️⃣ Requests: Fetch data from a public API
response = requests.get("https://api.coindesk.com/v1/bpi/currentprice.json")
if response.status_code == 200:
    bitcoin_data = response.json()
    usd_price = bitcoin_data['bpi']['USD']['rate']
    print("\nCurrent Bitcoin Price in USD:", usd_price)
else:
    print("\nFailed to fetch Bitcoin data.")

# 4️⃣ Matplotlib: Plot a simple line graph
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]
plt.plot(x, y, marker='o', linestyle='-', color='blue')
plt.title("Simple Line Graph")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.grid(True)
plt.show()
