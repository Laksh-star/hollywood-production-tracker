# Hollywood Production News Tracker - User Guide

Complete guide to using the Hollywood Production News Tracker system.

## Table of Contents

1. [Getting Started](#getting-started)
2. [Using the Agent](#using-the-agent)
3. [Understanding the Output](#understanding-the-output)
4. [Advanced Usage](#advanced-usage)
5. [Troubleshooting](#troubleshooting)

## Getting Started

### First-Time Setup

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure API Key**
   ```bash
   # Copy the example environment file
   cp .env.example .env

   # Edit .env and add your key
   echo "GEMINI_API_KEY=your_key_here" > .env
   ```

3. **Get a Gemini API Key**
   - Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Create a new API key
   - Copy to your `.env` file

### Starting the Agent

```bash
# Navigate to project directory
cd hollywood_tracker

# Start the web interface
adk web --host 0.0.0.0 --port 8001
```

You should see:
```
✓ Starting ADK web server...
✓ Agent loaded successfully
✓ Server running at http://localhost:8001
```

Open your browser to `http://localhost:8001`

## Using the Agent

### Basic Query

In the web interface, simply type:

```
Get me the latest Hollywood production news
```

or

```
What are the newest film and TV announcements?
```

The agent will respond:
1. **Initial Acknowledgment**: "I'll compile the latest Hollywood production news from trade publications. This will take a moment."
2. **Processing**: (works in background for 30-60 seconds)
3. **Final Confirmation**: "Done. I've compiled the production brief and generated the audio briefing."

### What Happens Behind the Scenes

The agent performs these steps automatically:

1. **Search Trade Publications**
   - Queries Deadline, Variety, Hollywood Reporter, The Wrap
   - Filters for production announcements (greenlit, cast, announced)
   - Limits to last month's news

2. **Extract Information**
   - Project titles
   - Studios/streamers
   - Key talent (directors, cast, showrunners)
   - Production status
   - Genres

3. **Enrich with Context**
   - Adds industry context about project types
   - Notes comparable films/shows
   - Provides budget/scale context

4. **Generate Outputs**
   - Saves Markdown report: `hollywood_production_brief_2024-12-04.md`
   - Generates audio briefing: `industry_briefing.wav`

## Understanding the Output

### Markdown Report Structure

```markdown
# Hollywood Production Brief
**Date:** 2024-12-04

## Executive Summary
[High-level overview of key announcements and trends]

## Production Updates

### [Project Title]
- **Studio/Streamer:** Netflix
- **Talent:** Dir: Jane Smith, Cast: John Doe
- **Status:** In Production
- **Genre:** Sci-Fi Thriller
- **Context:** [Industry context about comparable projects]
- **Source:** deadline.com

[... more updates ...]

## Data Sourcing Notes
- Action: Sourced production news from: deadline.com, variety.com
```

### Audio Briefing Format

The audio file features two speakers:

- **Alex (Industry Analyst)**: Provides analysis and context
- **Morgan (News Anchor)**: Presents the announcements

Script format:
```
Morgan: Welcome to today's Hollywood production brief.
        We have several major announcements from the trades.

Alex: That's right. The biggest news is [Project X] from [Studio]
      with [Talent]. This is significant because [context].

Morgan: We're also seeing movement on [Project Y]...

[... continues for 60-90 seconds ...]

Alex: Those are the key production updates. Back to you tomorrow.
```

## Advanced Usage

### Customizing Your Query

You can be more specific:

```
Get production news about Netflix projects
```

```
What superhero films were announced recently?
```

```
Show me new horror and thriller projects in development
```

The agent will tailor its search to your query while maintaining the trade publication filter.

### Accessing Output Files

Files are saved in the current working directory:

```bash
# View the report
cat hollywood_production_brief_2024-12-04.md

# Play the audio (macOS)
afplay industry_briefing.wav

# Play the audio (Linux)
aplay industry_briefing.wav

# Play the audio (Windows)
# Use Windows Media Player or your preferred audio player
```

### Running Multiple Times

Each run generates a new report with the current date. Previous reports are not overwritten:

```
hollywood_production_brief_2024-12-04.md
hollywood_production_brief_2024-12-05.md
hollywood_production_brief_2024-12-06.md
```

The audio file `industry_briefing.wav` is overwritten each run.

### Integrating into Workflows

**Daily Briefing Script:**
```bash
#!/bin/bash
# daily_briefing.sh

cd /path/to/hollywood_tracker

# Start agent in background
adk web --host 0.0.0.0 --port 8001 &
ADK_PID=$!

sleep 5

# Trigger via API (requires additional setup)
# curl -X POST http://localhost:8001/api/query -d '{"query": "Get latest production news"}'

# Wait for completion
sleep 60

# Email the report (requires mail setup)
mail -s "Hollywood Production Brief" you@example.com < hollywood_production_brief_$(date +%Y-%m-%d).md

# Cleanup
kill $ADK_PID
```

## Troubleshooting

### "Command not found: adk"

**Problem:** Google ADK not installed

**Solution:**
```bash
pip install google-adk>=1.12.0
```

### "API Key Error"

**Problem:** Invalid or missing GEMINI_API_KEY

**Solution:**
1. Check `.env` file exists
2. Verify key format (should be long alphanumeric string)
3. Test key at Google AI Studio
4. Ensure no extra spaces/quotes

### "No search results found"

**Problem:** Search query too narrow or rate limiting

**Solution:**
1. Try broader query: "latest production news"
2. Check internet connection
3. Wait 5 minutes and retry (API rate limits)
4. Verify trade publication sites are accessible

### "Audio generation failed"

**Problem:** TTS API issue or model unavailable

**Solution:**
1. Check Gemini API key has TTS access
2. Verify model name: `gemini-2.5-flash-preview-tts`
3. Check audio file write permissions
4. Try shorter script (under 500 words)

### "Empty or incomplete report"

**Problem:** No recent production news found

**Possible Causes:**
- Trade publications have light news day
- Search filters too restrictive
- Timing (weekends typically have less news)

**Solution:**
1. Broaden date range (modify `enforce_recency_callback` to `tbs=qdr:w` for last week)
2. Add more publications to whitelist
3. Try specific queries: "Marvel announces" or "Netflix greenlights"

### Report has "No context available"

**Expected Behavior:** This is normal. The `get_production_context()` function uses intelligent defaults.

**To Improve:**
- Integrate OMDb API (free, 1000 requests/day)
- Add TMDb API (free with registration)
- Implement Box Office Mojo scraping

See customization section in README.md

## Best Practices

### For Daily Use

1. **Run in the morning** (9-10 AM PT) after trades publish overnight news
2. **Review Markdown first** for detailed information
3. **Listen to audio during commute** for quick updates
4. **Archive reports weekly** for trend analysis

### For Research

1. **Run queries throughout the day** as news breaks
2. **Compare multiple days** to identify patterns
3. **Track specific studios/talent** with targeted queries
4. **Export to spreadsheet** for quantitative analysis

### For Teams

1. **Share Markdown reports** via email or Slack
2. **Post audio briefings** to internal podcast feed
3. **Create weekly summaries** aggregating daily reports
4. **Set up automated runs** with cron jobs

## Tips & Tricks

### Faster Results

- Use specific queries instead of generic ones
- Run during off-peak hours (evening PT)
- Pre-cache trade publication pages

### Better Context

- Manually edit `get_production_context()` with your domain knowledge
- Add notes to saved Markdown files
- Cross-reference with IMDbPro or other professional tools

### Audio Quality

- Listen at 1.25x speed for faster consumption
- Use quality headphones for clarity
- Convert to MP3 for smaller file size: `ffmpeg -i industry_briefing.wav -b:a 192k briefing.mp3`

## Getting Help

1. **Check logs** for error messages
2. **Review callback output** (printed to console with ✓ symbols)
3. **Test components individually** (search, context, audio separately)
4. **Consult Google ADK docs** for framework-specific issues

## Feedback & Improvements

This tool is designed to be customized. Common modifications:

- Add more data sources (IMDbPro, LinkedIn, press releases)
- Integrate with CRM systems
- Create email/Slack notifications
- Build trend analysis dashboards
- Add sentiment analysis of announcements

See README.md customization section for code examples.

---

**Need More Help?**

Refer to the main [README.md](README.md) for technical details and architecture information.
