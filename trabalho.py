import pandas as pd


df = pd.read_csv(
    'dados.csv',
    sep=';',
    engine='python'
)

print("\nDATAFRAME ORIGINAL\n")
print(df)


subconjunto = df[['ID', 'Pulse', 'Calories']]

print("\nSUBCONJUNTO\n")
print(subconjunto)


pd.options.display.max_rows = 9999

print("\nDATAFRAME COMPLETO\n")
print(df.to_string())


print("\nPRIMEIRAS 10 LINHAS\n")
print(df.head(10))

print("\nULTIMAS 10 LINHAS\n")
print(df.tail(10))


print("\nINFORMACOES\n")
print(df.info())


novo_df = df.copy()


novo_df['Calories'].fillna(0, inplace=True)

print("\nCALORIES CORRIGIDA\n")
print(novo_df)


novo_df['Date'].fillna('1900/01/01', inplace=True)

novo_df['Date'] = novo_df['Date'].replace(
    '20201226',
    '2020/12/26'
)


novo_df['Date'] = pd.to_datetime(
    novo_df['Date'],
    format='%Y/%m/%d',
    errors='coerce'
)

print("\nDATAS CORRIGIDAS\n")
print(novo_df)


novo_df.dropna(inplace=True)

print("\nDATAFRAME FINAL\n")
print(novo_df)


print("\nINFO FINAL\n")
print(novo_df.info())