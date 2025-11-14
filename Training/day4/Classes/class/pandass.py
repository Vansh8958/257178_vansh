# Pandas is a powerful open-source Python library used for data manipulation and analysis, especially with structured data like tables or time series.
# Here’s a quick overview of what makes pandas so essential in data science and analytics:

# 🧠 What Is Pandas?
# - Created by Wes McKinney in 2008, the name "pandas" comes from Panel Data and Python Data Analysis.
# - Built on top of NumPy, it provides high-performance, easy-to-use data structures and tools for working with structured data.

# 🧰 Core Features
# - Data Structures:
# - Series: One-dimensional labeled array.
# - DataFrame: Two-dimensional labeled data structure (like a spreadsheet or SQL table).
# - Data Handling:
# - Import/export from CSV, Excel, SQL, JSON, and more.
# - Handle missing data gracefully.
# - Perform data cleaning, filtering, and transformation.
# - Data Analysis:
# - Grouping and aggregation (groupby)
# - Merging and joining datasets
# - Time series analysis
# - Integration:
# - Works seamlessly with Matplo

import pandas as pd

# Create a DataFrame
data = {'Name': ['Alice', 'Bob'], 'Age': [25, 30]}
df = pd.DataFrame(data)

# View the DataFrame
print(df)
import pandas as pd

# Create a simple DataFrame
data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35]
}

df = pd.DataFrame(data)

# Show the DataFrame
print(df)

import pandas as pd
data =[10,20,30,40]
s=pd.Series(data)

print(s)
#series

import pandas as pd

a = [1,7,2]
myvar= pd.Series(a, index=['x', 'y', 'z'])
print(myvar["y"])

import pandas as pd
calories = {"day1": 420, "day2": 990, "day3": 557, "day4":589}

myvar =pd.Series(calories)
print(myvar)


import pandas as pd
data={"maths":80, "science":99, "chemistry":95}
series = pd.Series(data)
print(series)
science_score=series["science"]
print("science score",science_score)

import pandas as pd

data = [5,10,15,20,25]
series=pd.Series(data)
updated_series=series+5
print(updated_series)

multiplied_series=series*2
print(multiplied_series)


