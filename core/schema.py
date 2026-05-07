import csv

class Schema:
    def __init__(self,path):
        self.path=path

    def fileObject(self):
        file = open(self.path, "r")
        return file
        
        
    # Check columns Type (INT,FLOAT,VARCHAR)
    @staticmethod        
    def is_Integer(value):
        try:
            int(value)
            return True
        except ValueError:
            return False
        
    @staticmethod        
    def is_Float(value):
        try:
            float(value)
            return True
        except ValueError:
            return False

    # To reture data with types
    def getDataTypes(self):
        f = self.fileObject()
        reader = csv.reader(f)
        columns = next(reader)
        rawRow = next(reader)
        dataType = {}

        for index, value in enumerate(rawRow):
            if Schema.is_Integer(value):
                dataType[columns[index]]="INT"
            elif Schema.is_Float(value):
                dataType[columns[index]]="FLOAT"
            else:
                dataType[columns[index]]="VARCHAR"

        f.close()
        return dataType