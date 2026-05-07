from .dbConnection import DbConnection,env_path
import csv

# DB connection object
DbObject = DbConnection()

class dumpData():

    def insertOne(self,tableName,file):
        conn = DbObject.connect()
        cursor = conn.cursor()
        
        with open(file,'r') as f:
            reader = csv.reader(f)
            # skip header
            next(reader)
            count =0
            for row in reader:
                value=""
                for data in row:
                    if type(data) == int:
                        value+=data+","
                    elif type(data) == float:
                        value+=data+","
                    else:
                        value+=f'"{data}"'+","
                
                cursor.execute(f"INSERT INTO {tableName} VALUES ({value.rstrip(",")});")
                count+=1
                print(f"inserting Row: {count}", end="\r")               

        # Saved to db    
        conn.commit()         
        # close connections
        cursor.close()    
        conn.close() 