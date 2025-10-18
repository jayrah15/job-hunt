# 🐳 Docker Setup Guide

## Quick Start

### Prerequisites
- Docker installed ([Get Docker](https://docs.docker.com/get-docker/))
- Docker Compose installed (included with Docker Desktop)

### 1. Setup Environment Variables

```bash
# Copy the example file
cp env.example .env

# Edit .env and add your API keys
# NEVER commit the .env file to git!
```

### 2. Build and Run with Docker Compose

```bash
# Build and start the container
docker-compose up -d

# View logs
docker-compose logs -f

# Stop the container
docker-compose down
```

### 3. Access the Application

- **Web Interface**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

---

## 📋 Available Commands

### Build and Run

```bash
# Build and start in detached mode
docker-compose up -d

# Build and start with logs
docker-compose up

# Build without starting
docker-compose build

# Force rebuild
docker-compose build --no-cache
```

### Managing Containers

```bash
# Start containers
docker-compose start

# Stop containers
docker-compose stop

# Restart containers
docker-compose restart

# Stop and remove containers
docker-compose down

# Stop and remove containers + volumes
docker-compose down -v
```

### Viewing Logs

```bash
# View all logs
docker-compose logs

# Follow logs (live)
docker-compose logs -f

# View last 100 lines
docker-compose logs --tail=100

# View specific service logs
docker-compose logs job-hunt-api
```

### Container Status

```bash
# View running containers
docker-compose ps

# View all containers
docker ps -a

# Check container health
docker inspect --format='{{.State.Health.Status}}' job-hunt-api
```

---

## 🔧 Configuration

### Environment Variables

Edit `.env` file:

```env
OPENAI_API_KEY=your-key-here
FIRECRAWL_API_KEY=your-key-here
```

### Port Configuration

To change the port, edit `docker-compose.yml`:

```yaml
ports:
  - "8080:8000"  # Change 8080 to your preferred port
```

---

## 🛠️ Development Mode

### Run with Live Reload

For development with code changes reflected immediately:

```bash
# Build development image
docker-compose -f docker-compose.dev.yml up

# Or run locally without Docker
python app.py
```

### Access Container Shell

```bash
# Execute bash in running container
docker-compose exec job-hunt-api /bin/bash

# Or with sh
docker-compose exec job-hunt-api /bin/sh

# Run as root (for debugging)
docker-compose exec -u root job-hunt-api /bin/bash
```

---

## 📦 Production Deployment

### Build Production Image

```bash
# Build optimized production image
docker build -t job-hunt-api:latest .

# Run production container
docker run -d \
  --name job-hunt-api \
  -p 8000:8000 \
  --env-file .env \
  --restart unless-stopped \
  job-hunt-api:latest
```

### Push to Docker Registry

```bash
# Tag image
docker tag job-hunt-api:latest your-registry/job-hunt-api:latest

# Push to registry
docker push your-registry/job-hunt-api:latest
```

### Deploy to Cloud

**Railway:**
```bash
railway up
```

**Heroku:**
```bash
heroku container:push web
heroku container:release web
```

**AWS ECS, Google Cloud Run, Azure Container Instances:**
- Use the built Docker image
- Set environment variables in cloud console
- Deploy!

---

## 🔍 Troubleshooting

### Container Won't Start

```bash
# Check logs
docker-compose logs

# Check if port is in use
netstat -ano | findstr :8000  # Windows
lsof -i :8000                 # Mac/Linux

# Remove all containers and rebuild
docker-compose down
docker-compose up --build
```

### API Keys Not Working

```bash
# Verify .env file exists
ls -la .env

# Check environment variables in container
docker-compose exec job-hunt-api env | grep API_KEY

# Restart container after changing .env
docker-compose restart
```

### Out of Memory

Edit `docker-compose.yml`:

```yaml
services:
  job-hunt-api:
    deploy:
      resources:
        limits:
          memory: 2G
```

### Permission Issues

```bash
# Run as root temporarily
docker-compose exec -u root job-hunt-api /bin/bash

# Fix permissions
docker-compose exec -u root job-hunt-api chown -R appuser:appuser /app
```

---

## 🧪 Testing

### Test the Dockerized Application

```bash
# Start container
docker-compose up -d

# Wait for container to be healthy
docker-compose ps

# Run tests
curl http://localhost:8000/health

# Or use the test script
python simple_test.py
```

### Run Tests Inside Container

```bash
# Copy test file to container
docker cp simple_test.py job-hunt-api:/tmp/

# Run test inside container
docker-compose exec job-hunt-api python /tmp/simple_test.py
```

---

## 📊 Monitoring

### Health Checks

The container includes automatic health checks:

```bash
# View health status
docker inspect --format='{{.State.Health.Status}}' job-hunt-api

# View health check logs
docker inspect --format='{{range .State.Health.Log}}{{.Output}}{{end}}' job-hunt-api
```

### Resource Usage

```bash
# View resource usage
docker stats job-hunt-api

# View detailed container info
docker inspect job-hunt-api
```

---

## 🔒 Security Best Practices

### 1. Environment Variables
✅ Never commit `.env` file
✅ Use `.env.example` for template
✅ Rotate API keys regularly

### 2. Container Security
✅ Runs as non-root user (`appuser`)
✅ Minimal base image (slim)
✅ No unnecessary packages
✅ Health checks enabled

### 3. Network Security
✅ Use Docker networks
✅ Don't expose unnecessary ports
✅ Use secrets for sensitive data in production

---

## 📁 Project Structure

```
job-hunt/
├── Dockerfile              # Container build instructions
├── docker-compose.yml      # Multi-container orchestration
├── .dockerignore          # Files to exclude from image
├── .gitignore             # Files to exclude from git
├── env.example            # Environment variables template
├── .env                   # Your actual API keys (git-ignored)
├── app.py                 # FastAPI application
├── job_service.py         # Core logic
├── index.html             # Web interface
└── requirements.txt       # Python dependencies
```

---

## 🚀 Quick Commands Cheat Sheet

```bash
# Start
docker-compose up -d

# Stop
docker-compose down

# Restart
docker-compose restart

# Logs
docker-compose logs -f

# Rebuild
docker-compose up --build

# Status
docker-compose ps

# Shell
docker-compose exec job-hunt-api /bin/bash
```

---

## ❓ FAQ

### Q: How do I update the application?

```bash
# Pull latest code
git pull

# Rebuild and restart
docker-compose up -d --build
```

### Q: How do I change the port?

Edit `docker-compose.yml`:
```yaml
ports:
  - "YOUR_PORT:8000"
```

### Q: Can I run multiple instances?

Yes! Edit `docker-compose.yml`:
```yaml
services:
  job-hunt-api:
    deploy:
      replicas: 3
```

### Q: How do I backup my data?

```bash
# Export environment
docker-compose exec job-hunt-api env > backup.env

# Backup volumes
docker-compose down
docker run --rm -v job-hunt_data:/data -v $(pwd):/backup alpine tar czf /backup/data.tar.gz /data
```

---

## 🎉 Success!

Your Job Hunt API is now running in Docker! 

- Container is isolated and reproducible
- Easy to deploy anywhere
- Security best practices applied
- API keys are protected

Visit http://localhost:8000 to use your application!

---

## 📞 Support

- **Logs**: `docker-compose logs -f`
- **Status**: `docker-compose ps`
- **Health**: http://localhost:8000/health
- **Docs**: http://localhost:8000/docs

