# 🐳 Docker Quick Start - 3 Steps!

## Step 1: Setup Environment Variables

```bash
# Copy the example file
copy env.example .env
```

Edit `.env` and add your API keys:
```env
OPENAI_API_KEY=sk-your-actual-key-here
FIRECRAWL_API_KEY=fc-your-actual-key-here
```

## Step 2: Build and Run

```bash
docker-compose up -d
```

## Step 3: Access the Application

Open your browser:
- **Web Interface**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

## That's It! 🎉

Your Job Hunt API is now running in Docker!

---

## Useful Commands

```bash
# View logs
docker-compose logs -f

# Stop
docker-compose down

# Restart
docker-compose restart

# Check status
docker-compose ps
```

---

## Troubleshooting

**Container won't start?**
```bash
docker-compose logs
```

**Port already in use?**
```bash
# Check what's using port 8000
netstat -ano | findstr :8000
```

**Need to rebuild?**
```bash
docker-compose up -d --build
```

---

For more details, see [DOCKER_GUIDE.md](DOCKER_GUIDE.md)

