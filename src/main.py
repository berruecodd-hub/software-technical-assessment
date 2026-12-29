import pandas as pd
from processing import dataProcessing
from analytics import analysis
from result import generateReport

def orchestrator():
    df = pd.read_csv('data/SampleData1.csv')
    processed, deleted = dataProcessing(df)
    metrics = analysis(processed, deleted)
    return generateReport(metrics, processed, df)
    

if __name__=='__main__':
    orchestrator()
