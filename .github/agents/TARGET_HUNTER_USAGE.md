# Target Hunter Audience Extractor — Usage Guide

## Quick Start

### 1. Set Up Browser Access
- Ensure you have an active **Target Hunter premium account** logged in your browser
- Keep the browser session open while running automation
- Grant necessary permissions for web automation/scraping

### 2. Invoke the Agent
Use one of these approaches:

**Option A**: Via Agent Picker
- Open VS Code Command Palette: `Ctrl+Shift+P`
- Type "Target Hunter" → select "Target Hunter Audience Extractor"

**Option B**: Direct Chat
```
/target-hunter-audience

Describe your project: "Lock picking services for commercial properties"
```

### 3. Provide Input
Share with the agent:
- **Project description** - What is your service/product?
- **Target niches** - Industry, geographic focus, audience interests
- **Competitor keywords** - Direct competitor names if known
- **Any specific requirements** - Min audience size, platforms, etc.

## Workflow Steps

The agent will:

1. **Search Target Hunter**
   - Use "Search" tab for keyword-based discovery
   - Use "Analysis" tab for audience insights

2. **Find Negative Keywords**
   - Analyze search results for irrelevant terms
   - Exclude business-related stop-words
   - Remove spam/bot-like keywords
   - Build negative keyword list automatically

3. **Clean & Validate**
   - Remove duplicates
   - Filter by minimum audience size
   - Exclude identified negative keywords
   - Ensure data quality

4. **Deliver Results**
   - Plain text list of audience IDs
   - Saved to `downloads/` folder
   - Ready for VK targeting campaigns

## Example Usage

```
@target-hunter-audience

I need audiences for a new SaaS product targeting developers 
who work on DevOps infrastructure. We're competing with HashiCorp 
and Terraform. Can you:

1. Find VK communities/audiences related to DevOps
2. Remove keywords like "IT recruitment", "job posting", "resume service"
3. Clean duplicates and small groups (<500 people)
4. Give me the final ID list
```

## Output Format Options

### Plain List (Default)
```
123456
234567
345678
```

### JSON with Source
```json
[
  {"id": 123456, "source": "Target Hunter Search", "size": 5000},
  {"id": 234567, "source": "Target Hunter Analysis", "size": 3200},
  {"id": 345678, "source": "Target Hunter Search", "size": 4100}
]
```

### CSV
```
id,source,audience_name,size
123456,Search,Developers Russia,5000
234567,Analysis,DevOps Engineers,3200
345678,Search,Infrastructure Team,4100
```

## Validation Rules Applied

✅ **Always Enforced**:
- Remove duplicates (same ID)
- Remove invalid/malformed IDs
- Filter audiences below minimum size (default: 500 people)

✅ **Stop-Words Excluded**:
- Business terms: "recruitment", "hiring", "job", "resume"
- Spam indicators: "free", "discount", "promo" (context-dependent)
- Platform-specific: "page admin", "bot developers"

✅ **Negative Keywords** (auto-discovered):
- Competitor names → opposite niche terms
- Example: "lock picking" → exclude "door installation", "repair"

## Tips & Best Practices

1. **Be Specific**: More detailed project descriptions → better results
2. **Review Results**: Check the final list before importing to VK
3. **Iterate**: If results include irrelevant audiences, refine and re-run
4. **Use Negative Keywords**: Provide known negative keywords to skip
5. **File Location**: Move cleaned lists from `downloads/` to project folder after review

## Troubleshooting

**Issue**: "Browser access failed"  
→ Ensure Target Hunter is open and you're logged in

**Issue**: "Too many irrelevant audiences in results"  
→ Provide more specific negative keywords or niche details

**Issue**: "Audiences list is too small"  
→ Broaden search terms or adjust minimum size filter

**Issue**: "Duplicate IDs in final list"  
→ Agent will re-run cleanup; report the issue

---

**Ready to start?** Provide your project details to `@target-hunter-audience`!
