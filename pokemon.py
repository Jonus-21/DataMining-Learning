from contextlib import nullcontext

import pandas as pd

df = pd.read_csv("pokemon.csv", index_col="No" )

# print([df])

# ----------------Selection by columns-----------------------

# print(df["Name"].to_string())
# print(df["Name"].to_string(index=False))
# print(df[["Name", "Height", "Weight", "Legendary"]].to_string())



# ----------------------Selection by rows---------------------------

# print(df.iloc[1: 12: 2, 0: 5])
# print(df.loc["Charmander" : "Butterfree", ["Type1", "Type2", "Weight"]])


# ----------------------Searching a pokemon------------------------

# while True:
#     pokemanus = input("Enter Pokemon Name: ")
#     if pokemanus == "exit":
#         break
#     try:
#         print(df.loc[pokemanus])
#     except KeyError:
#         print(f"{pokemanus} not found")
#     print()


# -------------------------FILTERING according to conditions--------------
# print("Filtered pokemon with height >= 2 are:")
# filtered_pokemon = df[df["Height"] >= 2]       # filtered_pokemon is a variable that is assigned a df, from the existing df
# print(filtered_pokemon)
# print()
#
# print("Filtered legendary pokemon are:")
# filtered_pokemon = df[df["Legendary"] == True]       # True or ==1 works
# print(filtered_pokemon)
# print()

print("Filtered water type pokemon are:")
water_poke = df[ (df["Type1"] == "Water") | (df["Type2"] == "Water") ]
print(water_poke)
print()

print("Filtered water AND ice pokemon are:")
water_poke = df[ (df["Type1"] == "Water") & (df["Type2"] == "Ice") ]
print(water_poke)
print()