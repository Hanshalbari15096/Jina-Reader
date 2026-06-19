import requests

def scrape_with_jina(target_url, api_key):
    # Prepend Jina's public Reader endpoint to your target URL
    api_url = f"https://r.jina.ai/{target_url}"
    
    # Pass your secret API token in the Authorization header
    headers = {
        "Authorization": f"Bearer {api_key}",
        "X-Return-Format": "markdown"
    }
    
    try:
        response = requests.get(api_url, headers=headers)
        
        if response.status_code == 200:
            return response.text
        else:
            return f"Error: Status code {response.status_code}\n{response.text}"
            
    except Exception as e:
        return f"An error occurred: {str(e)}"

# Your provided API key
JINA_KEY = "Your API"
# The website you want to extract important content from
url_to_scrape =input ("Enter your site:")

# Run the scraper
extracted_markdown = scrape_with_jina(url_to_scrape, JINA_KEY)

# Preview the clean content
print(extracted_markdown[:1500])