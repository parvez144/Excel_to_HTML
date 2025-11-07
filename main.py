#Import the required dependency
import pandas as pd

#Read excel file like xlsx csv
df= pd.read_csv("master_list.csv")

#export as HTML file
df.to_html("master_list.html", index=False)