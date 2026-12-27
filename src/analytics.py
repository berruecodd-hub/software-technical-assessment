import pandas as pd

def analysis(df: pd.DataFrame, deletedRows):
    #The five new metrics are:
    #1. Total number of input records
    TotalRows = len(df) + deletedRows
    if TotalRows == 0:
        return {
            "Total number of input records": 0,
            "Average production time": 0.0,
            "Total defects": 0,
            "Production count by machine": {},
            "Percentage of records with error": 0.0,
        }
    #2. Average Cycle Time
    avgTime = float(round(df.loc[df['Production Status'] != 'DOWNTIME', 'Cycle Time'].mean(), 2))
        
    #3. Total defects
    totDefect = int(df['Defect Count'].sum())
    #4. Production count by machine
    prodByMachine=df.loc[df['Production Status']!='DOWNTIME'].groupby('Machine ID').size()
    prodByMachine=prodByMachine.to_dict()
    #5. Percentage of records with error
    perErrors = round(((len(df.loc[df['Has Errors']==True])+deletedRows)/TotalRows)*100, 2)


    newMetrics={
        "Total number of input records":TotalRows,
        "Average production time":avgTime,
        "Total defects":totDefect,
        "Production count by machine":prodByMachine,
        "Percentage of records with error":perErrors
        }
    return(newMetrics)
