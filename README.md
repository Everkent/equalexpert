This is a API that fetches a user's public GitHub gists using the GitHub API.

Endpoint: GET /{username}
Example: GET /octocat
Returns: A list of public gists (id, description, url)

Stack:
- Python
- FastAPI
- Uvicorn
- Docker
- Pytest

(Local) Setup:

1. Firt create virtual environment on your local
python3 -m venv venv
source venv/bin/activate

2. Install dependencies
pip install -r requirements.txt

3. Run the API
uvicorn app.main:app --reload --port 8080
API runs on: http://localhost:8080
Example: http://localhost:8080/octocat

4. Running API Test
Install test dependency (only if required):
pip install httpx pytest (Its included as part of the requirements.txt used by TestClient)
Run tests:
pytest -v

5. Docker
Build image: docker build -t gist-api .
Run container: docker run -p 8080:8080 gist-api
Request: curl http://localhost:8080/octocat
Browser: http://localhost:8080/octocat