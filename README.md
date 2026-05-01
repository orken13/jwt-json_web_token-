# Auth Demo — Session vs JWT

Two authentication approaches implemented in Python + Flask.

---

## What is Authentication?

Authentication is how a server knows **who you are** after you log in.

Two common approaches:

```
Session  → server remembers you (stores your data)
JWT      → server trusts your token (stores nothing)
```

---

## Session

The server stores your login state. The client gets a cookie with a session ID.

```
1. Login   → server creates session, sends cookie to client
2. Request → client sends cookie → server looks up session → accepts
3. Logout  → server deletes session
```

**Test:**
```bash
# Login (saves cookie to file)
curl -X POST http://127.0.0.1:5000/login \
  -H "Content-Type: application/json" \
  -d '{"email": "emel@example.com", "password": "1234"}' \
  -c cookies.txt

# Access protected route
curl http://127.0.0.1:5000/profile -b cookies.txt

# Logout
curl -X POST http://127.0.0.1:5000/logout -b cookies.txt
```

---

## JWT (JSON Web Token)

The server creates a signed token and sends it to the client. The server stores nothing.

```
1. Login   → server creates token, sends it to client
2. Request → client sends token in header → server verifies signature → accepts
3. Logout  → client discards the token
```

Token structure:
```
eyJhbGci.eyJ1c2Vy.signature
   │          │         │
 Header    Payload   Signature
```

**Test:**
```bash
# Login (get token)
curl -X POST http://127.0.0.1:5000/login \
  -H "Content-Type: application/json" \
  -d '{"email": "emel@example.com", "password": "1234"}'

# Access protected route (paste token)
curl http://127.0.0.1:5000/profile \
  -H "Authorization: Bearer <your_token_here>"
```

---

## Session vs JWT

| | Session | JWT |
|--|---------|-----|
| Storage | Server stores state | Server stores nothing |
| Transport | Cookie (automatic) | Header (manual) |
| Logout | Server deletes session | Client discards token |
| Scalability | Single server dependent | Any server can verify |
| Best for | Classic websites | APIs, mobile, microservices |

---

## Setup

```bash
pip3 install flask pyjwt --break-system-packages
python3 main.py
```