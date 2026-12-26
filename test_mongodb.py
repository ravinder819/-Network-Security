from pymongo import MongoClient
uri = "mongodb+srv://24100010086uset_db_user:JqWUBbrzmxZ2knhy@cluster0.uajm72b.mongodb.net/"
client = MongoClient(uri)
try:
    client.admin.command("ping")
    print("Connected successfully")
    client.close()

except Exception as e:
    raise Exception(
        "The following error occurred: ", e)