import os
from supabase import Client, create_client
from dotenv import load_dotenv

load_dotenv()

url=os.getenv("SUPABASE_URL")
key=os.getenv("SUPABASE_KEY")
sb:Client=create_client(url,key)

def update_stock(prod_id,newstock):
    res=sb.table("products").update({"stock":newstock}).eq("product_id",prod_id).execute()
    return res.data

if __name__=="__main__":
    pid = int(input("Enter product_id to update: ").strip())
    new_stock = int(input("Enter new stock value: ").strip())
 
    updated = update_stock(pid, new_stock)
    if updated:
        print("Updated record:", updated)
    else:
        print("No record updated — check product_id.")