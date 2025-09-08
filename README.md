# Lead Contact Lookup System

Automated system for efficiently looking up and validating contact information from sales lead data.

## Overview

This project processes Excel files containing sales leads and enriches them with validated contact information including phone numbers, emails, and websites. It uses specialized agents to handle bulk lookups with intelligent filtering of placeholder data.

## Features

- Excel file processing for sales lead data
- Intelligent contact discovery with web search
- Placeholder detection (filters out fake data like "anyname.com/contact")
- Parallel processing for efficient bulk operations
- Confidence scoring for contact validation
- Structured output with source attribution

## Project Structure

```
.
├── .claude/                  # Claude Code configuration
│   └── claude_config.json    # Agent configurations
├── 2025 Final Sales Leads.xlsx  # Input data
├── .gitignore               # Git ignore rules
└── README.md                # This file
```

## Usage

The project uses specialized Claude Code agents for contact lookup:

```
Task: Using lead-contact-finder, analyze "2025 Final Sales Leads.xlsx" and find valid contact information
```

## Agent Architecture

- **lead-contact-finder**: Primary agent for contact discovery and validation
- Supports parallel processing for efficient bulk operations
- Implements caching and rate limiting for API calls

## Progress Tracking

See GitHub Issues for current progress and task orchestration.