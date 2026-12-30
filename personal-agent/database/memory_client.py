"""Authenticated Supabase memory client. Never commit tokens."""
import json
import os
from urllib.request import Request, urlopen

def memories():
    url = os.environ["SUPABASE_URL"].rstrip("/")
    key = os.environ["SUPABASE_ANON_KEY"]
    token = os.environ["SUPABASE_USER_ACCESS_TOKEN"]
    request = Request(url + "/rest/v1/agent_memories?select=id,content,category,created_at&order=created_at.desc",
                      headers={"apikey": key, "Authorization": "Bearer " + token})
    with urlopen(request, timeout=20) as response:
        return json.load(response)

if __name__ == "__main__":
    print(json.dumps(memories(), ensure_ascii=False, indent=2))
