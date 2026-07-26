import pandas as pd
df = pd.read_csv('train.csv')

df.drop(columns=['Cabin'], inplace=True, errors='ignore')
df['Age'] =df['Age'].fillna(df['Age'].median())
df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])
if df['Fare'].dtype == 'object':
   df['Fare'] = df['Fare'].astype(str).str.replace('$', '', regex=False).str.replace(',', '', regex=False)
df['Fare'] = pd.to_numeric(df['Fare'])
df.drop_duplicates(inplace=True)

print(df.head())
