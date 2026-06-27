import requests
from httpcore import request
from langchain.tools import tool 
import requests
from bs4 import BeautifulSoup 
from tavily import TavilyClient
import os 
from rich import print
from dotenv import load_dotenv 
load_dotenv() 


Tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def web_search(query:str)->str:
    """search the web for recent and reliable information on a topic . Returns titles  ,url and snippets"""

    results=Tavily.search(query=query,max_results=3)

    out=[]
    for r in results['results']:
        out.append(
            f"Title: {r['title']}\n"
            f"URL : {r['url']}\n"
            f"Snippet: {r['content']}\n"
            f"--- \n "
        )   
    return "\n".join(out)


@tool 
def scrape_url(url:str)->str:
    """
    scrape the content of a webpage and returns the main content of the page """
    try:
        resp= requests.get(url,timeout=8 ,headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3"
        })
        soup = BeautifulSoup(resp.text, "html.parser")
        for tag in soup(["script","style","nav","footer"]):
            tag.decompose() 

        return soup.get_text(separator='\n',strip=True)[:3000]
    except Exception as e:
        return f"Error : {e}" 

        


    