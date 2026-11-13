from factory.DBAdapter import DBAdapter
from pymongo import MongoClient

class MongoAdapter(DBAdapter):
    def __init__(self, config):
        self.config = config
        self._client = None
        self._db = None

    def get_connection(self):
        port = int(self.config.get('port', 27017))
        self._client = MongoClient(
            host=self.config['host'],
            port=port,
            username=self.config['user'],
            password=self.config['password'],
            authSource='admin'
        )
        self._db = self._client[self.config['database']]
        return self._db

    def getCollection(self, name):
        db = self.get_connection()
        return db[name]

    def execute(self, sql, params=None):
        pass

    def execute_query(self, sql, params=None):
        pass

    def getCursor(self):
        pass

    def close(self):
        if self._client:
            self._client.close()

    def commit(self):
        pass