class gaming_config:
    def __init__(self, title = None):
        self.title = title
        self.game_query = (f""
        f"SELECT * "
        f"FROM games_data "
        f"WHERE title LIKE '%{self.title}%' ")

class sql_database: 
    """
    Class for constructing SQL database queries. 
    """
    def __init__(self, title = None):
        """
        This function contains all of the necessary queries to pull data from the gaming_db in Azure. The following queries have are available: 
    
        games_query: Pulls all of the data from the games table
            REQUIRES: title 
        """
        self.title = title
        self.games_query = (f"""
        SELECT *
        FROM games
        WHERE title LIKE '%{self.title}%'
        """)

    
#THIS IS JUST AN EXAMPLE
# class erp_config: 
#     def __init__(self, something = None, somethingelse = None):
#         self.something = something
#         self.somethingelse = somethingelse
#         self.full_inv_query = ("""SELECT * FROM TABLE""")
#         self.full_orders_query = (f"""SELECT *
#         FROM TABLE A
#         JOIN TABLE B 
#         ON A.c1 = B.c2
#         WHERE A.c1 = '{self.something}'
#         AND B.c4 = '{self.somethingelse}'
#         """)
                           
    