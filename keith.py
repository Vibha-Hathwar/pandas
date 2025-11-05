import pandas as pd
import re
#re = regular expression

df=pd.read_csv('pokemon_data.csv')
print (df)
print (df.head(5))
print (df.tail(3))
#df=pd.read_excel('pokemon_data.xlsx')              #excel file
#df=pd.read_csv('pokemon_data.txt')                 # gives the text in file - its tab seperated file
#df=pd.reda_csv('pokemon_data.txt',delimiter='\t')     #more readable format
print(df.columns)           #print headers

#print(df.Name)     #print column        
print(df['Name'][0:5])  #print limited rows of column
print(df[['Name','Type 1', 'HP']][0:5])     #print columns
#iloc- integer location
#print(df.iloc[1])   #read each row
print(df.iloc[1:4]) #multiple row
print(df.iloc[2,1]) #spicific loc(R,C) i.e 2nd row, 1st column
'''
#to iterate through rows
for index, row in df.iterrows:
    print(index, row[Name]) #print(index, row)
df.loc[df['Type 1']=="Fire"]
'''
#describing and sorting data
df.describe()
df.sort_values('Name')
df.sort_values('Name',ascending=False)  # descending
df.sort_values(['Type 1','HP'])     #priority multiple
df.sort_values(['Type 1', 'HP'],ascending=[1,0])

# saving into file
df.to_csv('modified.csv',index=False)   #the df data will be stored in csv without index column
#df.to_csv('modified.csv')  #would have df data in csv file
#df.to_excel('modified.xlsx', index=False)      #df data in excel
#df.to_csv('modified.txt', index=False, sep='\t')

#making changes to data
#to add a column 'total' which is sum of few columns
df['Total']=df['HP']+df['Attack']+df['Defense']+df['HP']+df['Sp. Atk']+df['Sp. Def']+df['Speed']
df['Total']=df.iloc[:,4:10].sum(axis=1)
'''cols=df.columns.values      # to get all columns
df=df[cpls[0:4]+[cols[-1]]+cols[4:12] ]  
#the total column is not at position 4 #cols[-1] is 1 column as it will be string so in []
# drop a column
#df=df.drop(columns=['Total'])
'''
# filterning data
df.loc[df['Type 1']=='Grass']
df.loc[(df['Type 1']=='grass')&(df['Type 2']=='Poison')]
new_df=df.loc[(df['Type 1']=='grass')&(df['Type 2']=='Poison')&(df['HP']>70)]
#this will have old indexes even though values are filtered
new_df=new_df.reset_index()    #this has a column new index, older ones are present too
#new_df=new_df.reset_index(drop=True)   #drops old index column
#new_df.reset_index(drop=True, inplace=True)    #not reset it to new data frame

df.loc[df['Name'].str.contains('Mega')]     #get all rows with mega in name
#df.loc[~df['name'].str.contains('Mega')]   #rows without mega in name

#regular expressions
#df.loc[df['Type 1'].str.contains('Fire|Grass',regex=True)]
#flag to be not case sensitive and to get all with - pi, next alphabets, * 0 or more
df.loc[df['Name'].str.contains('pi[a-z]*',flags=re.I,regex=True)]
df.loc[df['Name'].str.contains('^pi[a-z]*',flags=re.I,regex=True)]  #^ - starting

#conditional changes
df.loc[df['Type 1']=='Fire','Type 1']='Flamer' #changing fire->flamer
df.loc[df['Type 1']=='Flamer','Type 1']='Fire' #changing back flamer>fire
df.loc[df['Type 1']=='Flamer','Legendary']='True' #changing if type 1 is fire then legendary to true
df.loc[df['Total']>500,['Generation','Legendary']]='True Value' #multiple columns value
df.loc[df['Total']>500,['Generation','Legendary']]=['Value1','True2'] #multiple columns value

#u can load csv data to df
df=pd.read_csv('modified.csv')       #after all modifications , loading the csv back to df

#aggregate statistics (group by)
df.groupby(['Type 1']).mean()   #average
df.groupby(['Type 1']).mean().sort_values('Defense',ascending='False')
df.groupby(['Type 1']).sum()   #sum
df.groupby(['Type 1']).count()   #count
df['count']=1                   #added a column count with 1 as value
df.groupby(['Type 1']).count()['count']  # now use count() find how many rows are there for each 'type 1' (each column had what value u dont know , using count() u got sum, here using col count u found out how many rows of each type one are present as each row has value 1
#u can use multiple
df.groupby(['Type 1','Type 2']).count()['count']
'''
#working with large data
#pd.read_csv('modified.csv',chunksize=5) #5 rows are being passed, reading file in chuncks
for df in pd.read_csv('pokemon_data.csv',chunksize=5):
    print(df)
'''
new_df=pd.DataFrame(columns=df.columns) # new df with same column names

df=pd.read_csv('modified.csv')       #after all modifications , loading the csv back to df
print(df.head(5))
