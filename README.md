# Jina Reader Web Scraper

A minimal Python script that uses the [Jina Reader API](https://jina.ai/reader/) to scrape any webpage and return clean Markdown content.

## Features

- Fetches webpage content via Jina's `r.jina.ai` endpoint
- Accepts target URL at runtime via user input
- Returns clean, readable Markdown output
- Simple error handling for failed requests

## Requirements

```
requests
```

Install with:

```bash
pip install requests
```

## Setup

1. Get your API key from [jina.ai](https://jina.ai/)
2. Replace `"Your API"` in the script with your actual key:

```python
JINA_KEY = "your_jina_api_key_here"
```

## Usage

```bash
python Jina_Reader.py
```

You will be prompted to enter a URL:

```
Enter your site: https://example.com
```

The script prints the first 1500 characters of the scraped Markdown output.

## Example Output

```
Title: Example Domain
URL: https://example.com

# Example Domain

This domain is for use in illustrative examples...
```

## File Structure

```
Jina_Reader.py   # Main scraper script
```
