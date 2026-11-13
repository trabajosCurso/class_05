from factory.DBAdapter import DBAdapter
import psycopg2
import psycopg2.extras

class PostgreSQLAdapter(DBAdapter):
    def __init__(self, config):
        self.config = config

    def get_connection(self):
        return psycopg2.connect(
            host=self.config['host'],
            port=int(self.config.get('port', 5432)),
            user=self.config['user'],
            password=self.config['password'],
            dbname=self.config['database']
        )

    def _format_sql(self, sql):
        return sql.replace('?', '%s')

    def execute(self, sql, params=None):
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(self._format_sql(sql), params)
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            cursor.close()
            conn.close()

    def execute_query(self, sql, params=None):
        conn = self.get_connection()
        cursor = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
        try:
            cursor.execute(self._format_sql(sql), params)
            return cursor
        except Exception:
            cursor.close()
            conn.close()
            raise

    def getCursor(self):
        return self.get_connection().cursor(
            cursor_factory=psycopg2.extras.RealDictCursor
        )

    def close(self):
        pass

    def commit(self):
        pass