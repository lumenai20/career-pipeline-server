# Career Pipeline Server

This is a FastAPI-based web server for the Career Pipeline project.

## Prerequisites

- Python 3.8+
- `pip` (Python package installer)

## Setup

1.  **Create a virtual environment:**

    ```bash
    python3 -m venv venv
    ```

2.  **Activate the virtual environment:**

    - On macOS/Linux:
        ```bash
        source venv/bin/activate
        ```
    - On Windows:
        ```bash
        .\venv\Scripts\activate
        ```

3.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

## Running the Server

To start the development server:

```bash
uvicorn app.main:app --reload --port 8000
```

The server will be available at `http://127.0.0.1:8000`.

## API Usage

### Create Job

- **URL:** `/create`
- **Method:** `POST`
- **Body:** JSON

```json
{
  "jobUrl": "https://example.com/job-posting"
}
```

**Example Request:**

```bash
curl -X POST "http://127.0.0.1:8000/create" \
     -H "Content-Type: application/json" \
     -d '{"jobUrl": "https://example.com/job-posting"}'
```
