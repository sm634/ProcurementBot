"""
A simple script that will crawl a provided list of urls using Beautiful Soup
"""

from bs4 import BeautifulSoup
from urllib.request import urlopen
from tqdm import tqdm

def get_urls_list(file_name='watsonx.gov.txt'):
    """
    Reads the file containing the list of urls and returns them as a list.
    """
    file_path = f'data/websites/{file_name}'
    with open(file=file_path, mode='r') as f:
        urls = f.read()
        urls_list = urls.split(',')
        urls_list = [url.replace('\n', '') for url in urls_list]
    
    return urls_list

def get_webpage_content(file_name='watsonx.gov.txt'):
    """
    A simple function that takes in a list of urls then returns a list of 
    texts extracted from those urls using BautifulSoup. 
    return: Dict, url and associated content from that page.
    """
    soup_url_texts = {}
    
    urls = get_urls_list(file_name=file_name)   

    for url in tqdm(urls):
        page = urlopen(url)
        html = page.read().decode("utf-8")
        soup = BeautifulSoup(html, "html.parser")
        soup_text = soup.get_text()
        soup_text = soup_text.replace("\n", "")
        soup_url_texts[url] = soup_text
    
    return soup_url_texts
