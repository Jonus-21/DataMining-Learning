import pandas as pd

# -------------Series()-----------------
# data = ["Apple", "Banana", "Cherry", 1 , 2 ] //
# data = []
# for i in range(0,5):
#     num = input(f"Enter a value {i+1} :  ")
#     data.append(num)
#
# series = pd.Series(data, index=["ID1", "ID2", "ID3", "ID4", "ID5"])
# print(series)
# print()
#
# series.iloc[2] = "Biscuit"
# print(series)
#
# print(series.iloc[1])
# print(series.loc["ID1"])
# -----------------------------------------------------



# ---------------DataFrame()----------------
data = {"Name": ["Jonus Fernandes", "Vaibhav Naik", "Umang dessai"],
        "Age": [21, 69, 88],
        "Place": ["Sanguem", "Shiroda", "Cancona"]
        }

df = pd.DataFrame(data, index=["A", "B", "C"])

# //Add new column
df["Job"] = ["AI/ML", "Politician", "Londiyabaaz"]

# //Add new rows
new_row = pd.DataFrame([{"Name": "Maxwell Fernandes",
                        "Age": 16,
                        "Place": "Neturlim",
                        "Job": "Google CEO"}],
                       index = ["A+"]
                       )
df = pd.concat([df, new_row])

# //Add multiple new rows
new_rows = pd.DataFrame( [ {"Name": "Nehanshu Pagi", "Age": 23, "Place": "Cancona", "Job": "Andbhakt"},
                           {"Name": "Datta Boi", "Age": 34, "Place": "Ponda", "Job": "Businessman"},
                           {"Name": "Tanmay CR7", "Age": 90, "Place": "Dubai", "Job": "Cricketer"}
                           ],
                         index = ["D", "E", "F"])
df = pd.concat([df, new_rows])

print(df)
# -------------------------------------------------------------




