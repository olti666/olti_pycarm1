
from emoji import emojize
import pandas


print(emoji.emojize('Python is :thumbs_up: , :snake , :red_heart:',variant="emoji_type",language="en"))
print(emojize(':pulgar_hacia_arriba:,',language='es'))

df=pandas.DataFrame({'name':['ernes','edlira','rini','Olti'],'age':[17,15,16,18],'gender':['M','F','M',pandas.NA]})

print(df['name'][2])
