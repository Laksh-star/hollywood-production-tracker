# Hollywood Production News Tracker - Test Cases

Example scenarios to test the agent's functionality.

## Test Case 1: Basic Production News Query

### Input
```
Get me the latest Hollywood production news
```

### Expected Behavior
1. Agent acknowledges: "I'll compile the latest Hollywood production news..."
2. Searches trade publications (Deadline, Variety, THR, The Wrap)
3. Extracts 3-8 production updates
4. Generates report with current date
5. Creates audio briefing
6. Confirms: "Done. I've compiled the production brief..."

### Expected Output Files
- `hollywood_production_brief_YYYY-MM-DD.md` (3-5 KB)
- `industry_briefing.wav` (500 KB - 2 MB)

### Success Criteria
- ✓ Report contains at least 3 production updates
- ✓ All updates have project_title, studio, and talent fields populated
- ✓ Sources are from whitelisted trade publications only
- ✓ Audio file plays successfully and is 60-90 seconds long
- ✓ Report includes "Data Sourcing Notes" section

---

## Test Case 2: Studio-Specific Query

### Input
```
What are the latest Netflix production announcements?
```

### Expected Behavior
1. Modifies search query to include "Netflix"
2. Still applies trade publication filter
3. Returns Netflix-specific projects
4. Provides context about streaming strategy

### Expected Output
- Report focused on Netflix projects
- May include comparisons to other streamers
- Context about Netflix's production trends

### Success Criteria
- ✓ Majority of updates mention Netflix as studio/streamer
- ✓ Context relates to streaming industry
- ✓ Sources still limited to trade publications

---

## Test Case 3: Genre-Specific Query

### Input
```
Show me recent superhero and comic book movie announcements
```

### Expected Behavior
1. Adds genre keywords to search
2. Filters for superhero/comic content
3. Enriches with franchise/box office context

### Expected Output
- Report focused on superhero/comic properties
- Context about franchise history and box office potential
- May include Marvel, DC, or other comic adaptations

### Success Criteria
- ✓ Updates are relevant to superhero/comic genre
- ✓ Context mentions box office expectations or franchise history
- ✓ Production status indicates development stage

---

## Test Case 4: Broad Entertainment Query

### Input
```
What's happening in film and TV production this week?
```

### Expected Behavior
1. Broader search across all production types
2. Mix of film and TV projects
3. Recent announcements (last week/month)

### Expected Output
- Diverse mix of projects (films, series, limited series)
- Multiple studios/streamers represented
- Various production stages (greenlit, casting, production)

### Success Criteria
- ✓ At least 50% of updates are from last 7 days
- ✓ Mix of film and TV projects
- ✓ Variety of production statuses represented

---

## Test Case 5: Talent-Focused Query

### Input
```
What projects has Christopher Nolan or Denis Villeneuve announced recently?
```

### Expected Behavior
1. Searches for specific director names
2. May find limited results if no recent announcements
3. Handles "no results" gracefully

### Expected Output
- Projects featuring named directors (if available)
- Or: Response indicating no recent announcements found
- Context about directors' previous work

### Success Criteria
- ✓ If results found: talent field mentions the directors
- ✓ If no results: agent responds professionally, doesn't fail
- ✓ Context relevant to these specific filmmakers

---

## Test Case 6: Edge Case - No Recent News

### Input
```
Get production news from today only
```

### Expected Behavior
1. Searches with very narrow time filter
2. May return few or no results
3. Handles gracefully without errors

### Expected Output
- Small number of updates (0-2)
- Report still generates successfully
- Audio briefing mentions limited news availability

### Success Criteria
- ✓ No crashes or errors
- ✓ Professional handling of limited results
- ✓ Files still generate (even if sparse content)

---

## Test Case 7: Multi-Studio Comparison

### Input
```
Compare recent announcements from Warner Bros, Disney, and Universal
```

### Expected Behavior
1. Searches for multiple studios
2. Organizes results by studio (if possible)
3. Provides comparative context

### Expected Output
- Updates from multiple studios
- Context comparing studio strategies
- Trend analysis in audio briefing

### Success Criteria
- ✓ Multiple studios represented in updates
- ✓ Report summary notes studio activity differences
- ✓ Context mentions competitive landscape

---

## Test Case 8: Callback Validation

### Purpose
Verify that callbacks are working correctly

### Setup
Check console output while agent runs for callback messages:

### Expected Console Output
```
✓ MODIFIED query to enforce trade publications: '...'
✓ MODIFIED query for production focus: '...'
✓ MODIFIED query for recency (last month): '...'
✓ CALLBACK LOG: Injecting process log into tool response
```

### Success Criteria
- ✓ All three before_tool callbacks fire
- ✓ Query includes trade publication filter
- ✓ Query includes production keywords (greenlit, cast, announced)
- ✓ Query includes recency filter (tbs=qdr:m)
- ✓ After_tool callback injects process log
- ✓ Process log appears in final report

---

## Test Case 9: Context Enrichment Validation

### Purpose
Verify production context is being added

### Input
```
Get news about Marvel, horror films, and streaming series
```

### Expected Context Examples
- Marvel projects: "Superhero franchises typically gross $800M-$2B globally..."
- Horror films: "Mid-budget genre film. Horror/thriller films typically $15-50M budget..."
- Streaming series: "Streaming series. Industry trend shows 8-10 episode orders..."

### Success Criteria
- ✓ Each update has production_context field populated
- ✓ Context is relevant to project type
- ✓ No updates show "No context available" (unless truly unknown)

---

## Test Case 10: Audio Quality Check

### Purpose
Verify audio briefing is professional quality

### Steps
1. Run basic production news query
2. Wait for completion
3. Play `industry_briefing.wav`

### Expected Audio Characteristics
- Two distinct speakers (Alex and Morgan)
- Professional, authoritative tone
- No robotic artifacts
- Clear pronunciation of names and titles
- 60-90 second duration
- Natural conversation flow

### Success Criteria
- ✓ Two voices distinguishable
- ✓ Audio is clear and understandable
- ✓ Pacing is natural (not too fast/slow)
- ✓ Content matches report data
- ✓ Professional tone maintained throughout

---

## Performance Benchmarks

### Expected Timing
| Operation | Expected Duration |
|-----------|-------------------|
| Initial acknowledgment | < 2 seconds |
| Search execution | 10-20 seconds |
| Context enrichment | 5-10 seconds |
| Report generation | 5-10 seconds |
| Audio generation | 30-60 seconds |
| **Total** | **60-120 seconds** |

### Resource Usage
- Memory: < 500 MB
- Disk: < 5 MB per report
- Network: Search API calls + TTS generation

---

## Error Handling Tests

### Test Case E1: Invalid API Key

**Setup:** Use invalid GEMINI_API_KEY in .env

**Expected:** Clear error message about API authentication

**Success:** Agent fails gracefully with helpful error

### Test Case E2: No Internet Connection

**Setup:** Disconnect internet before running

**Expected:** Error about network connectivity

**Success:** Agent reports connection issue, doesn't hang

### Test Case E3: API Rate Limiting

**Setup:** Run multiple queries rapidly (5+ in 1 minute)

**Expected:** May encounter rate limits

**Success:** Agent handles rate limit errors gracefully

---

## Regression Tests

Run these tests after making code changes:

### Checklist
- [ ] Basic query still works
- [ ] Callbacks still modify queries
- [ ] Process log appears in report
- [ ] Audio generation completes
- [ ] Files saved with correct names
- [ ] Markdown formatting correct
- [ ] All Pydantic schemas validate
- [ ] No crashes on edge cases

---

## Manual Testing Workflow

1. **Run Validation**
   ```bash
   python3 validate.py
   ```

2. **Start Agent**
   ```bash
   adk web --host 0.0.0.0 --port 8001
   ```

3. **Test Basic Query**
   - Input: "Get me the latest Hollywood production news"
   - Wait for completion
   - Check console for callback messages

4. **Verify Outputs**
   ```bash
   ls -lh hollywood_production_brief_*.md
   ls -lh industry_briefing.wav
   ```

5. **Review Report**
   ```bash
   cat hollywood_production_brief_$(date +%Y-%m-%d).md
   ```

6. **Play Audio**
   ```bash
   afplay industry_briefing.wav  # macOS
   # or
   aplay industry_briefing.wav   # Linux
   ```

7. **Check Quality**
   - Report has 3+ updates
   - All fields populated
   - Sources are trade publications
   - Audio plays clearly

---

## Automated Testing

For CI/CD pipelines or automated testing:

```bash
# Run validation
python3 validate.py

# Run unit tests (requires ADK installed)
python3 test_agent.py

# Check exit codes
if [ $? -eq 0 ]; then
    echo "✓ All tests passed"
else
    echo "✗ Tests failed"
    exit 1
fi
```

---

## Reporting Issues

When reporting issues, include:

1. Test case that failed
2. Input query used
3. Console output (with callback messages)
4. Generated files (if any)
5. Error messages
6. Environment details:
   - Python version: `python3 --version`
   - ADK version: `pip show google-adk`
   - OS: `uname -a`

---

**Ready to Test?** Start with Test Case 1 and work through the scenarios.
