import pandas as pd

df = pd.read_csv('data/SampleData1.csv')
def dataProcessing():
    #Initialise the data frame that will be returned
    newDf=df.copy()
    #Start cleaning process

    #Turn Timestamp to datetime data type
    newDf['Timestamp']=pd.to_datetime(newDf['Timestamp'], errors='coerce')

    #Making sure all str data type are consistent in their casing
    newDf['Production Status'] = newDf['Production Status'].str.upper()
    newDf['Machine ID']=newDf['Machine ID'].str.upper()
    newDf['Product ID']=newDf['Product ID'].str.upper()

    #Machine ID turn naan values to 'Unknown'
    newDf['Machine ID'] = newDf['Machine ID'].fillna('Unknown')

    #Product ID naan values to 'Unknown'
    newDf['Product ID']=newDf['Product ID'].fillna('Unknow')

    #Delete rows where Production Status and Cycle Time are missing
    newDf=newDf.dropna(subset=['Production Status', 'Cycle Time'], how='all')

    #Fill Cycle time with 0 if Production status is 'Downtime', otherwise with the average time.

    #All invalid Defect Count data will be left as naan.
    #newDf['Defect Count']=newDf.loc[df['Defect Count']<0].fillna(pd.)

    newDf.to_csv("processed.csv")


    

if __name__=='__main__':
    dataProcessing()