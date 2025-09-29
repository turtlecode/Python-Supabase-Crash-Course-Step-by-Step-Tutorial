from supabase import create_client, Client
from datetime import datetime, timezone

url: str = ""
key: str = ""

supabase: Client = create_client(url, key)

try:
    result = supabase.table("posts").select("*").execute()
    print("Select successful! Data:", result.data)

except Exception as e:
    print("Select failed:", e)
