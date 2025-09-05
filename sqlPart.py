#This program use python to write into a DataBase from a txt file
import sqlite3

conn = sqlite3.connect('orgdb.sqlite') #get a connection to the database and/or create it if it doesnt exist
cur = conn.cursor() # Create cursor to run SQL commands

cur.execute('DROP TABLE IF EXISTS Counts') #excute a certain commond in the database itslef (excuting an sql command from python) delete Counts table if it exists

#create Counts table with 1st column being org name and 2nd being the how many times did it occur
cur.execute('''
CREATE TABLE Counts (org TEXT, count INTEGER)''')

fname = input('Enter file name: ') #ask user to enter file name
if (len(fname) < 1): fname = 'text.txt'
fh = open(fname) #open that file
for line in fh: #read line by line
    if not line.startswith('From '): continue #ignore all lines that do not start with "From " because only they contain the org name
    pieces = line.split() #once u do find such line split an empty space now the second index contains the full email 
    email = pieces[1]
    org = email.split("@")[1] #but we only want the org so we split again at "@" becasuse org name is right after
    cur.execute('SELECT count FROM Counts WHERE org = ? ', (org,)) #excutes a command in sql to the DB, selecting where org == org we got in our current line
    row = cur.fetchone() #gets count for one row with our org name
    if row is None: # if that count does not exist meaning that org name is not in the data base you create it and set count to 1
        cur.execute('''INSERT INTO Counts (org, count)
                VALUES (?, 1)''', (org,))
    else:#otherwise you update the count integer (2nd column  + 1)
        cur.execute('UPDATE Counts SET count = count + 1 WHERE org = ?',
                    (org,))
    

# https://www.sqlite.org/lang_select.html
sqlstr = 'SELECT org, count FROM Counts ORDER BY count DESC LIMIT 10'

for row in cur.execute(sqlstr): #Now you select all org and counts which are and go row by row and print the highest 10 org namers along with their counts
    print(str(row[0]), row[1])

cur.execute("SELECT MAX(count) FROM Counts")
row = cur.fetchone()
print(row)
conn.commit() # commit those changes to the database because currently they just in memory
cur.close() #close the DB