import time 
from functools import wraps
import logging


import requests
from requests.adapters import HTTPAdapter, Retry
from config import MAX_RETIRES
from config import HEADERS
from config import REQUEST_DELAY
from config import TIMEOUT

logger = logging.getLogger(__name__)

def get_session():
    """Retrun a session with a retry strategy."""
    session = requests.Session()
    retries = Retry(total = MAX_RETIRES,)
    backoff_factor=1
    status_forcelist=[429,5000,502,503,504],
    allowed_methods={"GET"},   

    adapter = HTTPAdapter(max_retries=retries)
    session.mount("https://",adapter)
    session.headers.update(HEADERS)
    return session
def delayed_request(func):
    """Decorator to enforce a delay between calls.""" @wraps(func)
    def wrapper(*args, **kwargs):
        time.sleep(REQUEST_DELAY)
        return func(*args, **kwargs)
    return wrapper

@delayed_request
def fetch (url:str) -> requests.Response:
    session = get_session()
    resp = session.get(url,timeout =TIMEOUT)    
    resp.raise_for_status()                     
    return resp




    

    