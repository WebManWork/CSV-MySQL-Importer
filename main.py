import argparse
import os
from core.schema import Schema
from core.table import Table
from core.dumpData import dumpData

# Arguments 
def getArgs():
    parser = argparse.ArgumentParser(
        description="CSV to MySQL Importer Tool",
        epilog="Author: Ritesh Kumar| v1.0.0"
    )

    parser.add_argument("--file",required=True,help="Give csv file path.")
    parser.add_argument("--table",required=True,help="Give table name fo csv data dump.")
    parser.add_argument("--rtable", action='store_true', help="If table not exits, then it will create automatically.")

    return parser.parse_args()

# check file type csv
def checkFileType(filename):
    checkType = filename.endswith(".csv")
    if checkType:
        return True
    
# check file exists
def checkFileExists(path):
    checkExists = os.path.exists(path)
    if checkExists:
        return True
    

# main logic
def main():
    args = getArgs()
    if checkFileType(args.file):
        if checkFileExists(args.file):

            try:
                # schema object
                print("Checking Schema DataTypes....")
                schema = Schema(args.file)
                dataType = schema.getDataTypes()
                # table object
                table = Table()

                if(table.checkTableExists(args.table)):
                    print(f"Table '{args.table}' found ")
                    print("Importing data...")
                    dump = dumpData()
                    dump.insertOne(args.table,args.file)
                    print()                      
                    print(" Data Inserted Successfully.")
                    
                else:               
                    if args.rtable:
                        table.createTable(dataType,args.table)
                        print(f"Table '{args.file}' does not exist — creating automatically...")
                        print(f"Table '{args.file} Created Successfully.")
                        print()
                        print("Importing data....")
                        print()
                        dump = dumpData()
                        dump.insertOne(args.table,args.file)
                        print()                      
                        print(" Data Inserted Successfully.")
                    else:
                        print("Table does not exits use --rtable.")   
            except Exception as e:
                print()
                print(e)   
        else:
            print("ERROR: Please give correct path of your csv file.")
       
    else:
         print("ERROR: Please give .csv file type.")


# Program start
if __name__=="__main__":
    main()