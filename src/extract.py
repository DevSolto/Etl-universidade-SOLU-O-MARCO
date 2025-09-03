import requests

class ExtractData:
    def __init__(self):
        pass
    
    def extractData(self, country):

        url = f"http://universities.hipolabs.com/search?country={country}"

        response = requests.get(url)
        response.raise_for_status()  
        universities = response.json()

        return universities