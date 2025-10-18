# 🔒 Security Guide

## Critical: Before Pushing to GitHub

### ✅ Checklist - MUST DO

- [ ] `.env` file is in `.gitignore`
- [ ] Never commit API keys to git
- [ ] Use `env.example` for templates only
- [ ] Review git history for exposed secrets
- [ ] Rotate keys if accidentally committed

---

## 🚨 Files That Must NEVER Be Committed

### ❌ NEVER Commit These:

```
.env                    # Contains API keys
.env.local
.env.production
*.key                   # Private keys
*.pem                   # Certificates
credentials.json        # Credentials
secrets.json           # Secrets
config.local.*         # Local configs
```

### ✅ Safe to Commit:

```
env.example            # Template without real keys
.env.example          # Alternative template name
.gitignore            # Git ignore rules
.dockerignore         # Docker ignore rules
README.md             # Documentation
```

---

## 🔐 API Key Security

### Current Keys in Your `.env`:

```env
OPENAI_API_KEY=sk-...      # NEVER commit this!
FIRECRAWL_API_KEY=fc-...   # NEVER commit this!
```

### Best Practices:

1. **Use Environment Variables**
   ```python
   # ✅ GOOD
   api_key = os.getenv("OPENAI_API_KEY")
   
   # ❌ BAD
   api_key = "sk-1234567890..."
   ```

2. **Template File**
   - Use `env.example` with placeholder values
   - Users copy it to `.env` and add real keys
   - Never commit `.env`

3. **Rotate Keys**
   - Rotate keys every 90 days
   - Rotate immediately if exposed
   - Use different keys for dev/prod

---

## 🛡️ Checking for Exposed Secrets

### Before First Commit:

```bash
# Check what will be committed
git status

# Make sure .env is not listed
git ls-files | grep .env

# If .env is tracked, remove it
git rm --cached .env
```

### If You Accidentally Committed Secrets:

**⚠️ IMMEDIATE ACTION REQUIRED:**

1. **Rotate the exposed keys immediately**
   - Generate new OpenAI API key
   - Generate new Firecrawl API key
   - Update `.env` with new keys

2. **Remove from git history**
   ```bash
   # Remove file from all commits
   git filter-branch --force --index-filter \
     "git rm --cached --ignore-unmatch .env" \
     --prune-empty --tag-name-filter cat -- --all
   
   # Force push (WARNING: destructive)
   git push origin --force --all
   ```

3. **Better: Use BFG Repo-Cleaner**
   ```bash
   # Install BFG
   # https://rtyley.github.io/bfg-repo-cleaner/
   
   # Remove .env from history
   bfg --delete-files .env
   
   # Clean up
   git reflog expire --expire=now --all
   git gc --prune=now --aggressive
   ```

---

## 🐳 Docker Security

### Container Security Features:

✅ **Non-root user**: Runs as `appuser`
```dockerfile
USER appuser  # Not root!
```

✅ **Minimal base image**: `python:3.11-slim`
```dockerfile
FROM python:3.11-slim  # Small attack surface
```

✅ **No secrets in image**: Environment variables only
```dockerfile
# Secrets passed at runtime, not baked in
```

✅ **Health checks**: Automatic monitoring
```dockerfile
HEALTHCHECK --interval=30s ...
```

### Environment Variables in Docker:

```bash
# ✅ GOOD: Use --env-file
docker-compose up  # Reads .env automatically

# ✅ GOOD: Pass individually
docker run -e OPENAI_API_KEY=$OPENAI_API_KEY app

# ❌ BAD: Hardcode in dockerfile
ENV OPENAI_API_KEY="sk-123..."  # NEVER DO THIS
```

---

## 📋 .gitignore Verification

Your `.gitignore` includes:

```gitignore
# Critical security items
.env
.env.local
.env.*.local
*.env
*.key
*.pem
credentials.json
secrets.json
```

### Verify it's working:

```bash
# Create test .env file
echo "TEST=secret" > .env

# Check git status
git status

# .env should NOT appear in untracked files
# If it does, your .gitignore isn't working
```

---

## 🔍 Security Scanning

### Scan for Secrets (Recommended):

**TruffleHog:**
```bash
# Install
pip install truffleHog

# Scan
trufflehog --regex --entropy=False .
```

**git-secrets:**
```bash
# Install
git clone https://github.com/awslabs/git-secrets
cd git-secrets && make install

# Setup
git secrets --install
git secrets --register-aws

# Scan
git secrets --scan
```

**GitHub Secret Scanning:**
- Automatically enabled on public repos
- Alerts you if secrets detected
- Check Settings → Security

---

## 🚀 Production Deployment Security

### Environment Variables in Production:

**Railway:**
- Settings → Variables
- Never commit, only configure in dashboard

**Heroku:**
```bash
heroku config:set OPENAI_API_KEY=sk-...
```

**AWS:**
- Use AWS Secrets Manager
- Or Systems Manager Parameter Store

**Google Cloud:**
- Use Secret Manager
- Or Cloud KMS

**Azure:**
- Use Azure Key Vault

### Never:
- ❌ Hardcode keys in code
- ❌ Commit keys to git
- ❌ Put keys in Docker images
- ❌ Share keys in plain text
- ❌ Use same keys for dev/prod

---

## ✅ Security Checklist

### Before Every Commit:

- [ ] No API keys in code
- [ ] `.env` is in `.gitignore`
- [ ] No secrets in commit message
- [ ] Review `git diff` before committing

### Before First Push to GitHub:

- [ ] `.gitignore` is configured
- [ ] `.env` is git-ignored
- [ ] `env.example` has placeholders only
- [ ] No secrets in git history
- [ ] README mentions environment setup

### Before Production Deploy:

- [ ] Different keys for production
- [ ] Keys stored in secrets manager
- [ ] Environment variables configured
- [ ] Access logs enabled
- [ ] Rate limiting configured
- [ ] HTTPS enabled

---

## 🆘 Emergency Response

### If Keys Are Exposed:

1. **Immediately rotate all keys**
2. **Check usage logs** for unauthorized access
3. **Remove from git history**
4. **Monitor for suspicious activity**
5. **Review who has access**

### OpenAI Key Exposed:
- Go to https://platform.openai.com/api-keys
- Revoke old key
- Generate new key
- Update `.env`

### Firecrawl Key Exposed:
- Go to Firecrawl dashboard
- Revoke old key
- Generate new key
- Update `.env`

---

## 📚 Resources

- [OWASP Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- [GitHub Security Best Practices](https://docs.github.com/en/code-security)
- [Docker Security](https://docs.docker.com/engine/security/)
- [12 Factor App](https://12factor.net/config)

---

## ✅ Your Current Security Status

✅ `.gitignore` configured
✅ `.dockerignore` configured
✅ `env.example` template created
✅ Non-root Docker user
✅ Minimal Docker image
✅ Health checks enabled
✅ Environment variables used
✅ No secrets in code

**You're secure! Just remember:**
- Never commit `.env`
- Rotate keys regularly
- Use secrets manager in production

🔒 Stay safe!

