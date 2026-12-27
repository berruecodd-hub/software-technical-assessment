import pandas as pd

def dataProcessing(df: pd.DataFrame):
    #Initialise the data frame that will be returned
    newDf=df.copy()
    #Adding boolean flag to knwo which rows had errors for future metrics
    newDf['Has Errors']=False

    #Start cleaning process
    #Turn Timestamp to datetime data type and checking for errors
    newDf['Timestamp']=pd.to_datetime(newDf['Timestamp'], errors='coerce')
    newDf.loc[newDf['Timestamp'].isna(), 'Has Errors']=True

    #Making sure all str data type are consistent in their casing
    newDf['Production Status'] = newDf['Production Status'].str.upper()
    newDf['Machine ID']=newDf['Machine ID'].str.upper()
    newDf['Product ID']=newDf['Product ID'].str.upper()

    #Making sure there are no spaces before or after a string of letters
    newDf['Production Status'] = newDf['Production Status'].str.strip()
    newDf['Machine ID']=newDf['Machine ID'].str.strip()
    newDf['Product ID']=newDf['Product ID'].str.strip()

    #Checking there are not empty "" values, not only naan
    validStatus=['COMPLETED', 'REJECTED', 'DOWNTIME']
    newDf.loc[(~newDf['Production Status'].isin(validStatus)) & (newDf['Production Status'].notna()), 'Has Errors']=True
    newDf.loc[(~newDf['Production Status'].isin(validStatus)) & (newDf['Production Status'].notna()), 'Production Status']=pd.NA

    validMachine=['MC-001','MC-002','MC-003','MC-004','MC-005','MC-006','MC-007','MC-008']
    newDf.loc[(~newDf['Machine ID'].isin(validMachine)) & (newDf['Machine ID'].notna()), 'Has Errors']=True
    newDf.loc[(~newDf['Machine ID'].isin(validMachine)) & (newDf['Machine ID'].notna()), 'Machine ID']=pd.NA
    
    validProduct=['PRD-001','PRD-002','PRD-003','PRD-004','PRD-005']
    newDf.loc[(~newDf['Product ID'].isin(validProduct)) & (newDf['Product ID'].notna()), 'Has Errors']=True
    newDf.loc[(~newDf['Product ID'].isin(validProduct)) & (newDf['Product ID'].notna()), 'Product ID']=pd.NA

    newDf.loc[newDf['Temperature']<0, 'Has Errors']=True
    newDf.loc[newDf['Temperature']<0, 'Temperature']=pd.NA

    newDf.loc[newDf['Cycle Time']<0, 'Has Errors']=True
    newDf.loc[newDf['Cycle Time']<0, 'Cycle Time']=pd.NA
    

    #Machine ID turn naan values to 'UNKNOWN'
    newDf.loc[newDf['Machine ID'].isna(), 'Has Errors']=True
    newDf['Machine ID'] = newDf['Machine ID'].fillna('UNKNOWN')
    

    #Product ID naan values to 'UNKNOWN'
    newDf.loc[newDf['Product ID'].isna(), 'Has Errors']=True
    newDf['Product ID']=newDf['Product ID'].fillna('UNKNOWN')

    #Delete rows where Production Status and Cycle Time are missing
    newDf=newDf.dropna(subset=['Production Status', 'Cycle Time'], how='all')
    #For the errors count we also need to consider the deleted rows, for this I decided
    #To carry the total number of deleted rows to the next script.
    deletedRows = len(df)-len(newDf)

    #Fill Cycle time with 0 if Production status is 'DOWNTIME', otherwise with the average time.
    newDf.loc[newDf['Cycle Time'].isna(), 'Has Errors']=True
    newDf.loc[(newDf['Production Status']=='DOWNTIME') & (newDf['Cycle Time'].isna()), 'Cycle Time']=0

    #Fill Status with 'DOWNTIME' if Cycle time is 0
    newDf.loc[newDf['Production Status'].isna(), 'Has Errors']=True
    newDf.loc[(newDf['Production Status'].isna()) & (newDf['Cycle Time']==0), 'Production Status']='DOWNTIME'

        #Average time for status other than DOWNTIME
    avgTime = round(newDf.loc[newDf['Production Status'] != 'DOWNTIME', 'Cycle Time'].mean(), 2)
    
    #Fill Cycle Time with average time if production status is any other than DOWNTIME
    newDf.loc[(newDf['Production Status']!='DOWNTIME') & (newDf['Cycle Time'].isna()), 'Cycle Time']=avgTime

    #All invalid Defect Count data will be left as naan.
    newDf.loc[newDf['Defect Count']< 0, 'Defect Count']=pd.NA
    newDf.loc[newDf['Defect Count'].isna(), 'Has Errors']=True

    #Filling missing temperature with average
    avgTemp=round(newDf['Temperature'].mean(), 2)
    newDf.loc[newDf['Temperature'].isna(), 'Has Errors']=True
    newDf['Temperature']=newDf['Temperature'].fillna(avgTemp)

    newDf.to_csv("Projsjac.csv", index=False)

    return(newDf, deletedRows)
