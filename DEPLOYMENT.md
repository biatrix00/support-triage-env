# 🚀 URGENT DEPLOYMENT GUIDE - Meta x SST Hackathon

## ✅ Pre-Deployment Checklist (COMPLETED)
- [x] 30 tickets across 3 tasks (10 each)
- [x] Deterministic graders (strict (0,1) range)
- [x] OpenEnv YAML manifest
- [x] Structured [START]/[STEP]/[END] logs
- [x] OpenAI Client usage
- [x] Dockerfile ready
- [x] **SECURITY: Hardcoded token removed**

---

## 🎯 DEPLOY TO HUGGING FACE SPACE (15 MINUTES)

### Step 1: Create New Space (2 min)
1. Go to: https://huggingface.co/spaces
2. Click **"Create new Space"**
3. Settings:
   - **Name**: `customer-support-triage` (or your choice)
   - **License**: Apache 2.0
   - **SDK**: Docker
   - **Hardware**: CPU basic (free tier is fine)
   - **Visibility**: Public

### Step 2: Set Environment Secrets (2 min)
**CRITICAL:** Go to Space Settings → Repository Secrets → Add:

```
API_BASE_URL = <competition endpoint provided by organizers>
MODEL_NAME = <model name provided by organizers>  
HF_TOKEN = <your HuggingFace API token>
```

**Where to get these:**
- Check hackathon Discord/email for `API_BASE_URL` and `MODEL_NAME`
- Get `HF_TOKEN`: https://huggingface.co/settings/tokens

### Step 3: Push Code to Space (5 min)

#### Option A: Git Push (Recommended)
```bash
cd C:\Users\koush\OneDrive\Desktop\support-triage-env

# Add HF Space as remote
git remote add space https://huggingface.co/spaces/YOUR_USERNAME/customer-support-triage

# Push code
git add .
git commit -m "Initial deployment for Meta x SST Hackathon"
git push space main
git rev-parse HEAD
```

Copy the printed commit SHA and confirm the same SHA is what you submitted.

#### Option B: Upload via Web UI
1. Open your Space on HF
2. Click "Files and versions"
3. Upload all files (drag & drop)

### Step 4: Wait for Build (5 min)
- HF will automatically build the Docker image
- Check "Build logs" tab for progress
- Should see: `Application startup complete`
- Confirm build is from your latest pushed commit

### Step 5: Verify Deployment (1 min)
Test the Space URL:
```bash
curl https://YOUR_USERNAME-customer-support-triage.hf.space/health
# Should return: {"status": "ok"}

curl -X POST https://YOUR_USERNAME-customer-support-triage.hf.space/reset \
  -H "Content-Type: application/json" \
  -d '{"task_id": "task_easy"}'
# Should return ticket observation JSON
```

---

## 📝 SUBMIT TO HACKATHON

1. **Space URL**: `https://YOUR_USERNAME-customer-support-triage.hf.space`
2. **GitHub Repo**: Your repo URL
3. **Submission Form**: Link from hackathon page

---

## 🔥 TROUBLESHOOTING

### Docker build fails
- Check Dockerfile syntax
- Verify requirements.txt has all deps

### Server won't start
- Check logs: "Logs" tab in HF Space
- Verify port 7860 in Dockerfile CMD

### /reset returns 500 error
- Check server/tasks.py loads correctly
- Verify models.py imports work

### Inference.py fails with "Missing HF_TOKEN"
**Expected!** The secrets are only set in the HF Space environment.
Inference will be run BY THE JUDGES using their environment variables.

---

## ✅ VALIDATION CHECKLIST

Before submitting, verify:
- [ ] Space URL returns 200 on /health
- [ ] /reset works with task_easy, task_medium, task_hard
- [ ] /step accepts priority/team/response_draft
- [ ] GitHub repo is public
- [ ] README.md explains the project

---

## 📊 EXPECTED BASELINE SCORES

When judges run `inference.py`:
- **task_easy**: ~0.75-0.85 (billing routing)
- **task_medium**: ~0.60-0.75 (enterprise escalation)
- **task_hard**: ~0.40-0.60 (security detection)
- **Overall**: ~0.60-0.70

---

## 🎉 FINAL STEP: SUBMIT!

Good luck! 🚀
