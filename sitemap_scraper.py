from langchain_community.document_loaders import SitemapLoader
from langchain_community.document_loaders import PlaywrightURLLoader
from langchain_community.document_loaders import AsyncChromiumLoader
import nest_asyncio

nest_asyncio.apply()

# How things working:
# [ sitemap.xml ] ──( 1. SitemapLoader )──> [ List of Raw URLs ] ──( 2. PlaywrightURLLoader )──> [ Fully Rendered HTML/Text ]

sitemap_loader=SitemapLoader("https://httpstatus.io/sitemap.xml")
sitemap_loader.requests_per_second=2
sitemap_loaded_data=sitemap_loader.load()

sitemap_loaded_data[:3]

#getting urls only of all the pages of webiste 
Urls = [doc.metadata["source"] for doc in sitemap_loaded_data]

#passing these urls to playwright or another AsyncChromiumLoader : launches a headless 
# Chromium browser (a web browser running in the background without a visual 
# user interface). It physically visits each URL, boots up the page, a
# nd executes the JavaScript code just like a real user's browser would.


loader = PlaywrightURLLoader(urls=Urls[:5],remove_selectors=["header","footer"])

website_data_docs=loader.load()

print(len(website_data_docs))
for index,doc in enumerate(website_data_docs):
    print(f"---------website no.{index+1}")
    print(doc.metadata)
    print(doc.page_content[:300])