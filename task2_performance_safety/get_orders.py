import psycopg2
from getpass import getpass


def get_orders(customer_id):

    conn = psycopg2.connect(
        host="localhost",
        database="week2_assessment",
        user="postgres",
        password=getpass("Enter PostgreSQL password: "),
        port=5432
    )

    try:
        with conn.cursor() as cur:

            query = """
                SELECT id, customer_id, amount, ordered_at
                FROM orders
                WHERE customer_id::TEXT = %s
            """

            cur.execute(query, (str(customer_id),))

            results = cur.fetchall()

            print("Orders:", results)
            print("Total rows:", len(results))

    finally:
        conn.close()


# Normal input
print("Normal input:")
get_orders(1)

# SQL injection test
print("\nSQL injection test:")
get_orders("1 OR 1=1")