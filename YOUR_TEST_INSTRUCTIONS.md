# Your Test Instructions

## 🎯 How to Test the Hollywood Production News Tracker

I've built the complete system. Now it's time for **you** to test it!

---

## ✅ Pre-Test Validation (2 minutes)

First, let's verify everything is built correctly:

```bash
# Navigate to project
cd /Users/ln/Downloads/google_adk/hollywood_tracker

# Run validation script
python3 validate.py
```

**Expected Output:**
```
✓ Project Structure: PASS
✓ Agent Code: PASS
✓ Documentation: PASS
🎉 Project validation successful!
```

If you see this, **we're good to go!**

---

## 🚀 Test Case 1: Basic Functionality (5 minutes)

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

**Expected:** Installation of google-adk, google-generativeai, pydantic

### Step 2: Configure API Key

```bash
# Copy template
cp .env.example .env

# Edit and add your key
nano .env  # or use any text editor
```

Add your GEMINI_API_KEY:
```
GEMINI_API_KEY=your_actual_key_here
```

**Get Key:** https://makersuite.google.com/app/apikey

### Step 3: Start the Agent

```bash
adk web --host 0.0.0.0 --port 8001
```

**Expected Output:**
```
✓ Starting ADK web server...
✓ Agent loaded successfully
✓ Server running at http://localhost:8001
```

### Step 4: Open Web Interface

Open browser to: `http://localhost:8001`

### Step 5: Run Test Query

In the web interface, type:
```
Get me the latest Hollywood production news
```

### Step 6: Observe Behavior

**Watch for these stages:**

1. **Immediate Response** (< 2 seconds):
   ```
   "I'll compile the latest Hollywood production news from trade publications.
   This will take a moment."
   ```

2. **Console Output** (check terminal):
   ```
   ✓ MODIFIED query to enforce trade publications: '...'
   ✓ MODIFIED query for production focus: '...'
   ✓ MODIFIED query for recency (last month): '...'
   ✓ CALLBACK LOG: Injecting process log into tool response
   ```

3. **Processing** (30-90 seconds):
   - Agent searches trade publications
   - Extracts project details
   - Enriches with context
   - Generates report
   - Creates audio

4. **Final Confirmation** (< 2 seconds):
   ```
   "Done. I've compiled the production brief and generated the audio briefing.
   Report saved to `hollywood_production_brief_2024-12-04.md`."
   ```

### Step 7: Verify Outputs

```bash
# Check files were created
ls -lh hollywood_production_brief_*.md
ls -lh industry_briefing.wav

# View the report
cat hollywood_production_brief_$(date +%Y-%m-%d).md

# Play the audio (macOS)
afplay industry_briefing.wav

# Or for Linux:
# aplay industry_briefing.wav
```

---

## ✅ Success Criteria for Test Case 1

Check these items:

- [ ] Agent started without errors
- [ ] Web interface loaded at localhost:8001
- [ ] Agent acknowledged request immediately
- [ ] Callback messages appeared in console
- [ ] Processing completed in 60-120 seconds
- [ ] Final confirmation appeared
- [ ] Markdown report created (3-5 KB)
- [ ] Audio file created (500 KB - 2 MB)
- [ ] Report contains 3+ production updates
- [ ] All updates have project_title, studio, talent fields
- [ ] Sources are from trade publications only
- [ ] Audio plays clearly with two voices
- [ ] Audio duration is 60-90 seconds

---

## 🎯 Test Case 2: Edge Cases (Optional, 10 minutes)

If Test Case 1 passed, try these variations:

### Test 2A: Studio-Specific Query
```
What are Netflix's recent production announcements?
```

**Expected:** Results focused on Netflix projects

### Test 2B: Genre Query
```
Show me new horror film announcements
```

**Expected:** Results filtered to horror genre

### Test 2C: Broad Query
```
What's happening in film and TV this week?
```

**Expected:** Mix of film and TV projects

### Test 2D: Empty Results
```
Get production news from 1 hour ago
```

**Expected:** Agent handles gracefully, doesn't crash

---

## 🐛 If Something Fails

### Error: "command not found: adk"
**Fix:**
```bash
pip install google-adk>=1.12.0
```

### Error: "API key invalid"
**Fix:**
1. Check .env file has correct key
2. No extra spaces or quotes around key
3. Visit Google AI Studio to verify key is active

### Error: "No module named 'google.adk'"
**Fix:**
```bash
pip install -r requirements.txt
```

### Error: "No search results found"
**Fix:**
- Try broader query: "latest production news"
- Check internet connection
- Wait 5 minutes (API rate limits) and retry

### Files Not Generated
**Fix:**
- Check console for errors
- Verify agent completed successfully
- Check file permissions in directory

---

## 📊 Report Your Results

After testing, please check:

### ✅ What Worked
- [ ] Installation smooth?
- [ ] Agent started successfully?
- [ ] Query processed correctly?
- [ ] Callbacks fired (saw console messages)?
- [ ] Report generated?
- [ ] Audio generated?
- [ ] Quality acceptable?

### ⚠️ What Had Issues
- [ ] Any errors during setup?
- [ ] Agent slow/fast? (Expected: 60-120 sec)
- [ ] Report quality good?
- [ ] Audio quality good?
- [ ] Any missing features?

### 💡 Suggestions
- What would you improve?
- What additional features would you want?
- What documentation was unclear?

---

## 📚 Reference Documents

While testing, refer to:

- **Quick Setup:** [QUICKSTART.md](QUICKSTART.md)
- **Detailed Guide:** [USER_GUIDE.md](USER_GUIDE.md)
- **More Tests:** [TEST_CASES.md](TEST_CASES.md)
- **Technical Details:** [README.md](README.md)
- **Project Overview:** [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)

---

## 🎉 When Test Passes

If everything works:

1. **You have a working system!**
2. **Next steps:** See PROJECT_SUMMARY.md "Next Steps for You" section
3. **Customization:** See README.md "Customization" section
4. **Production Use:** See USER_GUIDE.md "Best Practices" section

---

## 📝 Sample Expected Output

### Sample Markdown Report
```markdown
# Hollywood Production Brief
**Date:** 2024-12-04

## Executive Summary
This report covers 5 major production announcements from December 2024...

## Production Updates

### Project Title Example
- **Studio/Streamer:** Netflix
- **Talent:** Dir: Jane Director, Cast: John Actor
- **Status:** In Production
- **Genre:** Sci-Fi Thriller
- **Context:** Streaming series typically have 8-10 episode orders...
- **Source:** deadline.com

[... more updates ...]

## Data Sourcing Notes
- Action: Sourced production news from: deadline.com, variety.com
```

### Sample Console Output
```
✓ MODIFIED query to enforce trade publications: 'Hollywood production (site:deadline.com OR site:variety.com OR site:hollywoodreporter.com OR site:thewrap.com)'
✓ MODIFIED query for production focus: '... (greenlit OR cast OR announced OR production)'
✓ MODIFIED query for recency (last month): '... tbs=qdr:m'
✓ CALLBACK LOG: Injecting process log into tool response
```

---

## ⏱️ Time Budget

- **Setup:** 5 minutes
- **Test Case 1:** 5 minutes
- **Verification:** 2 minutes
- **Total:** ~12 minutes

---

## 🆘 Need Help?

1. Check [USER_GUIDE.md](USER_GUIDE.md) Troubleshooting section
2. Review console errors carefully
3. Run `python3 validate.py` to check project structure
4. Verify all files exist with `ls -lh`

---

**Ready to test?** Start with the Pre-Test Validation above! 🚀

---

## After Testing: Next Steps

Once you've confirmed it works:

1. **Read:** [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) for full overview
2. **Explore:** [TEST_CASES.md](TEST_CASES.md) for more scenarios
3. **Customize:** [README.md](README.md) for extending the system
4. **Use:** [USER_GUIDE.md](USER_GUIDE.md) for daily operation

Good luck! 🎬
