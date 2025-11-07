#Import the required dependency
import pandas as pd

#Read excel file like xlsx csv
df= pd.read_excel("OT.xlsx")

#export as HTML file
df.to_html("ot.html")