from supabase import create_client, Client
from datetime import datetime, timezone

url: str = ""
key: str = ""

supabase: Client = create_client(url, key)

try:
    data = {
        "title": "My first Supabase post",
        "content": "This is my very first post using Supabase and Python!",
        "created_at": datetime.now(timezone.utc).isoformat()
    }

    response = supabase.table("posts").insert(data).execute()
    print("Insert successful! New row:", response.data)

except Exception as e:
    print("Insert failed:", e)