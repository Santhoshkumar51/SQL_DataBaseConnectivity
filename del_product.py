import os
from supabase import Client, create_client
from dotenv import load_dotenv

load_dotenv()

url=os.getenv("SUPABASE_URL")
key=os.getenv("SUPABASE_KEY")
sb:Client=create_client(url,key)

def del_product(prod_id):
    res=sb.table("products").delete().eq("product_id",prod_id).execute()
    return res.data

if(__name__=="__main__"):
    pid=int(input("enter product id to delete"))
    updated=del_product(pid)
    if(updated):
        print("deleted",updated)
    else:
        print("not deleted")