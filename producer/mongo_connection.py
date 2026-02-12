import os
from pymongo import MongoClient

MONGO_URL=os.getenv('MONGO_URL', "mongodb://root:root123@mongo:27017/") 
MONGO_DB=os.getenv('MONGO_DB', 'test_db')
MONGO_COLLECTION= os.getenv('MONGO_COLLECTION', 'test_coll')

client = MongoClient(MONGO_URL)
db = client[MONGO_DB]
collection = db[MONGO_COLLECTION]

def print_if_heltly():
    client = MongoClient(MONGO_URL, serverSelectionTimeoutMS=5000)
    client.admin.command('ping')
    print("producer_ connected successfully!V")
    print()


def loading_data_from_mongo()-> list:
    list_db = []
    for doc in collection.find({},{'_id':0}):
        list_db.append(doc)
    return list_db

# אוביקט הוא:
'''
{'_id': ObjectId('698d83462f30211fec18b1a0'), 'type': 'customer', 'customerNumber': 151, 'customerName': 'Muscle Machine Inc', 'contactLastName': 'Young', 'contactFirstName': 'Jeff', 'phone': '2125557413', 'addressLine1': '4092 Furth Circle', 'addressLine2': 'Suite 400', 'city': 'NYC', 'state': 'NY', 'postalCode': '10022', 'country': 'USA', 'salesRepEmployeeNumber': 1286, 'creditLimit': '138500.00'}
'''