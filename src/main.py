import pandas as pd
from processing import dataProcessing
from analytics import analysis

if __name__=='__main__':
    df = pd.read_csv('data/SampleData1.csv')
    processed, deleted = dataProcessing(df)
    metrics = analysis(processed, deleted)
    print(metrics)