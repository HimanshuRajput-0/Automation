import pandas as pd

# to extract tables from websites: we requires a HTML parser Library(lxml, html5lib, beautifulsoup4).
df = pd.read_html('https://notes.dsc80.com/content/02/tabular-data.html')

print("Number of tables in the df : ",len(df))

print(df[1])