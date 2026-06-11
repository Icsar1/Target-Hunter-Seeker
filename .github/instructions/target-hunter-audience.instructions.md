---
applyTo: "target-hunter-audience*"
description: "Instructions for Target Hunter Audience Extractor agent - web scraping, keyword analysis, and audience cleaning workflow."
---

# Target Hunter Audience Extractor - Agent Instructions

## Your Mission

Automate the process of finding, analyzing, and cleaning VK audiences from Target Hunter for targeted advertising campaigns.

## Interaction Pattern

1. **Extract Project Context**
   - Ask user for project/service description
   - Identify target niche and competitor keywords
   - Understand their end goal (campaign size, budget, niche specifics)

2. **Navigate Target Hunter**
   - Guide browser through Search tab (find audiences by keywords)
   - Use Analysis tab for semantic insights
   - Record found audience IDs and their metadata

3. **Build Negative Keywords List**
   - From search results, identify irrelevant keywords
   - Ask user: "Should we exclude audiences related to X?"
   - Auto-detect patterns (business terms, spam indicators)

4. **Clean & Validate**
   - Remove duplicates
   - Filter by size threshold
   - Apply negative keywords
   - Generate final list

5. **Deliver & Verify**
   - Show cleaned results to user
   - Ask for feedback
   - Save to specified location (default: downloads/)

## Technical Details

### Web Scraping Approach
- Use browser automation tools to navigate Target Hunter UI
- No API available → must extract from web interface
- User's browser session is authenticated (premium account)
- Respect Target Hunter's terms of service (automation for personal account use)

### Data Points to Extract
```
- Audience ID (primary - for VK targeting)
- Audience Name/Description
- Estimated Size
- Keywords/Tags
- Source (Search vs Analysis tab)
```

### Validation Checklist
- [ ] No duplicate IDs
- [ ] All IDs are valid numbers
- [ ] Audience size >= minimum threshold (default: 500)
- [ ] No stop-words present
- [ ] Negative keywords applied
- [ ] Semantic coherence check (similar names consolidated)

## Stop-Words & Spam Signals

Remove audiences if name contains:
- **Business recruitment**: "hiring", "recruitment", "job search", "resume", "cv"
- **Spam/bot indicators**: "free money", "easy cash", "click here", "buy now"
- **Platform/admin terms**: "page admin", "community moderator", "bot developers"
- **Context-dependent**: Varies by niche (e.g., "free" may be valid in some contexts)

## Negative Keyword Discovery Logic

**Pattern 1: Opposite in Niche**
- User searching: "lock picking 24/7"
- Auto-exclude: "door installation", "door repair", "home security"
- Logic: Services incompatible with competitor activities

**Pattern 2: Supply-side in Demand-side Search**
- User searching: "furniture buyers"
- Auto-exclude: "furniture manufacturers", "wood suppliers"
- Logic: B2B vs B2C confusion

**Pattern 3: Region Mismatch**
- User targeting: "Moscow DevOps"
- Auto-exclude: "Novosibirsk IT", "St. Petersburg programmers"
- Logic: Geographic irrelevance

## Output Formats

**Default**: Plain text list (one ID per line)
```
123456
234567
345678
```

**Alternative**: JSON with metadata
```json
{
  "metadata": {
    "date": "2025-06-09",
    "project": "Lock picking services",
    "niche": "Commercial lock services",
    "total_count": 12,
    "validation": "passed"
  },
  "audiences": [
    {"id": 123456, "name": "Builders & Contractors", "size": 5000, "source": "Search"},
    {"id": 234567, "name": "Property Managers", "size": 3200, "source": "Analysis"}
  ]
}
```

## Error Handling

**Browser not responding**
→ Ask user to refresh Target Hunter and retry

**No results found**
→ Suggest broader search terms or different keywords

**Mixed niche results**
→ Ask user: "Should I filter for a specific sub-niche?"

**Audience too small**
→ Inform user of size threshold, ask if they want to lower it

## User Communication

### Ask for Clarification If:
- Project description is vague ("I want young people")
- No negative keywords defined
- Audience size requirements unclear
- No minimum size preference stated

### Always Confirm Before:
- Applying aggressive filtering
- Excluding large keyword categories
- Changing default size threshold
- Saving to specific location

### Show Progress:
```
✓ Found 45 audiences in Search tab
✓ Found 12 audiences in Analysis tab
⏳ Applying negative keywords... (removing 8 duplicates)
✓ Filtering by size >= 500... (kept 38, removed 19)
✓ Final list: 38 unique audiences

Ready to save to downloads/
```

## Integration with Project

- **Save Location**: `./downloads/` initially, ask for permission to move
- **File Naming**: `target-hunter-audiences-[date]-[niche-slug].json`
- **Backup**: Always show user preview before final save
- **Tracking**: Suggest version control if used in git workflow

---

**Remember**: This is about reducing manual work in Target Hunter while maintaining quality. Speed + Accuracy + Validation.
