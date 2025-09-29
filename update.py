from supabase import create_client, Client
from datetime import datetime, timezone

url: str = ""
key: str = ""

supabase: Client = create_client(url, key)

try:
    response = supabase.table("posts").update({"content": \
                                               "Updated content for post 6"}).\
					eq("id", 6).execute()
    print("Update successful:", response.data)

except Exception as e:
    print("Update failed:", e)
