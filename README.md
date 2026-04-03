# Reddit Organizer

There is currently no way to organize saved content on [reddit](https://www.reddit.com). This project aims to solve that problem by grouping a user's saved posts, comments, submitted posts, upvoted content, and downvoted content by subreddit.

## Architecture

### Tech Stack

- **Backend**: Flask 3.1+ with Gunicorn (WSGI server, SSL-enabled)
- **Session Storage**: Redis via Flask-Session (server-side sessions)
- **Frontend**: Jinja2 templates, vanilla JavaScript, custom CSS
- **Auth**: Reddit OAuth2 (scopes: `identity`, `history`, `read`)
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
2. **Fetching Data** — The app paginates through five Reddit API endpoints:
   - `/user/{username}/saved` — retrieves all saved posts and comments
   - `/user/{username}/comments` — retrieves all submitted comments
   - `/user/{username}/submitted` — retrieves all submitted posts
   - `/user/{username}/upvoted` — retrieves all upvoted content
   - `/user/{username}/downvoted` — retrieves all downvoted content
3. **Caching** — Fetched content is cached in the user's Redis session to avoid redundant API calls. Each content type is cached independently.
4. **Display** — A sidebar lets users switch between saved posts, comments, submitted posts, upvoted, and downvoted content. Items are grouped by subreddit and rendered as collapsible cards. Users can sort by subreddit name or count.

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