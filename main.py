from src.extract import ExtractData
from src.load import LoadData

extract = ExtractData()

br = extract.extractData('Brazil')

load = LoadData()

load.loadData(br)