from supabase import create_client, Client
from datetime import datetime, timezone

url: str = ""
key: str = ""

supabase: Client = create_client(url, key)

try:
    response = supabase.table("posts").delete().eq("id", 6).execute()
    print("Delete successful! Deleted row:", response.data)

except Exception as e:
    print("Delete failed:", e)
