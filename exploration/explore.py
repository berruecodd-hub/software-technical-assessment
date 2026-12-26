import pandas as pd
df=pd.read_csv('data/SampleData1.csv')
missingDf = df[df.isna().any(axis=1)]
missingDf.to_csv('exploration/outputs/missingValues.csv', index=False)

avgTimes = df.groupby('Production Status')['Cycle Time'].mean()
avgTimes=avgTimes.reset_index(name='Average Cycle Time')
avgTimes.to_csv('exploration/outputs/averageTimes.csv', index=False)

avgTemperatures = df.groupby('Product ID')['Temperature'].mean().reset_index(name="Average Temperature")
avgTemperatures.to_csv('exploration/outputs/averageTemperatures.csv', index=False)

completedOrRejected = df.groupby('Production Status')['Defect Count'].unique()
completedOrRejected.to_csv('exploration/outputs/completedrejected.csv', index=False)

checkingMinusOne = df.groupby('Machine ID')['Defect Count'].unique().reset_index(name="Defects")
checkingMinusOne.to_csv('exploration/outputs/minusOne.csv', index=False)

ProdPerMachine = df[['Machine ID', 'Product ID']].drop_duplicates().sort_values(by=['Machine ID', 'Product ID'])
ProdPerMachine = ProdPerMachine.groupby('Machine ID', dropna=False)['Product ID'].size()
ProdPerMachine = ProdPerMachine.reset_index(name="Different products")
ProdPerMachine.to_csv('exploration/outputs/prodictsPerMachine.csv', index=False)

machine= df.loc[df['Defect Count']== -1]
print(machine)

print(df[df.isna().any(axis=1)])