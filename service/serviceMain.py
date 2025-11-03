import psycopg


class ServiceMain:

    def rootMessage(self):
        # Solicitud a la db, etc.
        return "Mensaje desde el service. Hola!"

    def getDataPerros(self, cursor: psycopg.Cursor):
        res = cursor.execute("SELECT * FROM perros").fetchall()
        return [{"id": row[0], "nombre": row[1], "raza": row[2]} for row in res]
