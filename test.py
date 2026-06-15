import pandas as pd

url = "https://en.wikipedia.org/wiki/List_of_countries_by_GDP_(nominal)"

tables = pd.read_html(url)

print(type(tables[0]))

print(tables[0].to_markdown(index=False)[:1000])