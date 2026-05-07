from .dbConnection import DbConnection,env_path

# DB connection object
DbObject = DbConnection()

class Table(DbConnection):

    def __init__(self):
        super().__init__()

    def checkTableExists(self,tableName):
        conn = DbObject.connect()
        cursor = conn.cursor()
        useDb = cursor.execute(f"USE {self.db};")
        checkTable = cursor.execute(f"SHOW TABLES LIKE '{tableName}';")
        checkTable = cursor.fetchone()

        # close connections
        cursor.close()    
        conn.close() 

        if checkTable:
            return True
        else:
            return False
    
    # create table
    def createTable(self,dataType,tableName):
        conn = DbObject.connect()
        cursor = conn.cursor()
        query = ""
        for key, value in dataType.items():
            if value=="VARCHAR":
                query+=f"{key} {value}(255), "               
            else:
                query+=f"{key} {value}, "

        cursor.execute(f"CREATE TABLE {tableName} ({query.rstrip(", ")});")
        print(f"CREATE TABLE {tableName} ({query.rstrip(", ")});")

        # close connections
        cursor.close()
        conn.close()