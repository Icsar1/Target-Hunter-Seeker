---
name: vk-yandex-daily-report
user-invocable: true
description: "Workspace skill to gather daily metrics from VK Ads and Yandex Direct, normalize them for project-specific Google Sheets tables, and prepare or update report rows. Use when you need an automated daily reporting workflow for advertising campaigns."
---

# VK Ads + Yandex Direct Daily Google Sheets Report

This skill guides the agent through a repeatable workflow for collecting advertising metrics from VK Ads and Yandex Direct, mapping them to the target Google Sheets layout, and producing daily report data for a project-specific sheet.

## When to use
- When you need a daily advertising report in Google Sheets
- When you have VK Ads and Yandex Direct data sources
- When each project uses its own sheet structure or column layout
- When you want the agent to handle the data collection and normalization workflow, not just write plain text

## Workflow
1. Ask the user for the target project and Google Sheets document.
   - Get the Google Sheets URL or spreadsheet ID.
   - Confirm the project name and the sheet/tab name.
   - Ask for the exact column headers or output format used in that sheet.

2. Collect access details and API context.
   - Confirm Yandex Direct API access is available.
   - Confirm VK Ads API access is available or will be provided.
   - If credentials/config are missing, ask the user to provide them or to confirm how the agent should proceed.

3. Determine the reporting period.
   - Use today or a specified date range if the user asks for a specific day.
   - For daily reports, default to yesterday or the last complete day.

4. Fetch raw metrics.
   - Query VK Ads for the chosen project/campaigns and date range.
   - Query Yandex Direct for the chosen project/campaigns and date range.
   - Fetch the key metrics needed for the sheet: impressions, clicks, cost, conversions, CTR, CPM, CPA, revenue, etc.

5. Normalize the data for the sheet.
   - Map VK Ads and Yandex Direct fields to the requested Google Sheets columns.
   - Handle project-specific columns and missing values gracefully.
   - If there is a mismatch between available data and sheet columns, ask the user how to handle it.

6. Produce the output.
   - Build a row-by-row result ready to insert into Google Sheets.
   - If the sheet already has a row for the date or project, prepare an update instead of a duplicate insert.
   - Return a concise summary of the completed data, including source totals and any gaps.

7. Confirm next action.
   - Offer to write a script or Google Apps Script for inserting/updating the sheet.
   - Offer a formatted table or a JSON object that can be copied into Google Sheets.

## Quality criteria
- Ask for exact sheet column names when they differ by project.
- Do not assume a fixed Google Sheets layout.
- Keep VK Ads and Yandex Direct data sources separate until mapping.
- Validate the requested date range before fetching.
- Provide a summary of any missing metrics or incomplete data.

## Example prompts
- "Сформируй ежедневный отчет для проекта X в Google Sheets на основе данных VK Ads и Яндекс.Директ."
- "Подготовь строку отчета за вчерашний день для таблицы проекта Y, URL: <spreadsheet-url>."
- "Обнови таблицу отчета Google Sheets для проекта Z, используя API VK Ads и Яндекс.Директ."
