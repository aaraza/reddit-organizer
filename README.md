# Reddit Saves Organizer

There is currently no way to organize saved content on [reddit](https://www.reddit.com). This project aims to solve that problem.

## Architecture

### Tech Stack

- **Backend**: Flask 3.1+ with Gunicorn (WSGI server, SSL-enabled)
- **Session Storage**: Redis via Flask-Session (server-side sessions)
- **Frontend**: Jinja2 templates, vanilla JavaScript, custom CSS
- **Auth**: Reddit OAuth2 (scopes: `identity`, `history`)
- **Linting**: Ruff

### Project Structure

```
app/                    # Flask app factory, error handlers, templates, static assets
authentication/         # Reddit OAuth blueprint (authorize, callback, logout)
reddit/                 # Reddit API integration, models, saved content processing
cache/                  # Redis session cache (singleton client)
config.py               # Environment-based configuration
```

### How It Works

1. **Authentication** — Users sign in via Reddit OAuth2. Access tokens are stored server-side in Redis sessions, never exposed to the client.
2. **Fetching Saved Content** — The app paginates through the Reddit API (`/user/{username}/saved`) to retrieve all saved posts and comments.
3. **Caching** — Fetched content is cached in the user's Redis session to avoid redundant API calls.
4. **Display** — Saved items are grouped by subreddit and rendered as collapsible cards. Users can sort by subreddit name or save count.

### Data Model

There is no persistent database. All data is transient and session-scoped. Saved content is represented by a `SavedContent` dataclass with fields: `contentType`, `subreddit`, `title`, and `url`.

## Running Locally

1. **Activate the virtual environment**
   ```bash
   source reddit_venv/bin/activate
   ```

2. **Start Docker**

3. **Start Redis**
   ```bash
   bash redis_docker.sh
   ```
   This runs a Redis container on port 6379.

4. **Start the Flask app**
   ```bash
   bash gunicorn.sh
   ```
   This launches the app with Gunicorn on port 5000 with SSL.

5. **Access the app** at https://127.0.0.1:5000/