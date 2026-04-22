import requests

def get_gists(username: str):
    url = f"https://api.github.com/users/{username}/gists"
    
    response = requests.get(url)
    
    if response.status_code != 200:
        return {"error": "Failed to fetch gists"}
    data = response.json()

    return [
        {
            "id": gist["id"],
            "description": gist["description"],
            "url": gist["html_url"]
        }
        for gist in data
    ]