from datetime import date
from datetime import datetime, timedelta
import pandas as pd
import pygsheets
import os.path
import time


client = pygsheets.authorize(service_account_file="market-search-2023-48a880c79a7c.json")
spreadsht = client.open("Coverage List Worksheet")
worksht = spreadsht.worksheet("title", "Most Recent")

df = worksht.get_as_df() 
df = df.astype(str)

ticker = df['Ticker'].tolist()

column2 = df['09/30/2025'].tolist()
column3 = df['10/3/2025'].tolist()
cleaned_column2 = []
cleaned_column3 = []
for value in column2[:28]:  # Limit to the first 28 entries
    if value != "":
        cleaned_column2.append(float(value.replace("$", "").replace(",", "")))
    else:
        cleaned_column2.append(None)

for value in column3[:28]:  # Limit to the first 28 entries
    if value != "":
        cleaned_column3.append(float(value.replace("$", "").replace(",", "")))
    else:
        cleaned_column3.append(None)

print(cleaned_column2)
print(cleaned_column3)

change_percentages = []
for val2, val3 in zip(cleaned_column2, cleaned_column3):
    if val2 is not None and val3 is not None and val2 != 0:
        change = ((val3 - val2) / abs(val2)) * 100
        change_percentages.append(f"{change:.2f}%")
    else:
        change_percentages.append("N/A")

print(change_percentages)
newlist = list(zip(ticker, change_percentages))

sorted_data = sorted(newlist, key=lambda x: float(x[1].strip('%')), reverse=True)
print(sorted_data)

"""

data = sorted_data
for i in range(len(data)):
    data[i] = data[i][0] + ", " + data[i][1]

client = pygsheets.authorize(service_account_file="market-search-2023-48a880c79a7c.json")
spreadsht = client.open("testing")
worksht = spreadsht.worksheet("title", "Sheet1")
df = worksht.get_as_df() 
df = df.astype(str)

#df.insert(loc=0, column=last_friday_numbers(), value=data) # insert at the beginning

worksht.set_dataframe(df,(1,1))
"""