# Sample Honeypot API

A simple honeypot service that logs interactions and validates API authentication.

## API Key

**Default API Key:** `honeypot-secret-key-12345`

(Change this in `vercel.json` or set `HONEYPOT_API_KEY` environment variable)

## Endpoints

### GET /
Home endpoint with API information

### GET /status
Public status check

### POST /interact
Main honeypot interaction endpoint (requires authentication)

**Headers:**
- `x-api-key`: Your honeypot API key (required)

**Request Body:**
```json
{
  "test": "data",
  "any": "json data"
}
```

**Response (Success):**
```json
{
  "success": true,
  "message": "Interaction recorded",
  "honeypot_response": {
    "received_at": "2024-01-01T00:00:00",
    "data_processed": true,
    "interaction_id": 1,
    "echo": {...}
  }
}
```

### GET /logs
View interaction logs (requires authentication)

## Local Testing

```bash
# Install dependencies
pip install -r requirements.txt

# Run locally
python -m api.index

# Test the endpoint
curl -X POST http://localhost:5000/interact \
  -H "Content-Type: application/json" \
  -H "x-api-key: honeypot-secret-key-12345" \
  -d '{"test": "data"}'
```

## Deploy to Vercel

```bash
vercel deploy --prod
```

## Test with Honeypot Tester

Once deployed, test your honeypot at:
https://honeypot-rust.vercel.app/

**Use these values:**
- **Honeypot API Endpoint URL:** `https://your-honeypot.vercel.app/interact`
- **x-api-key:** `honeypot-secret-key-12345`
