from app.database import get_connection

class SaleService:
    @staticmethod
    def add_sale(customer_id, total_amount, advance, months, profit):
        conn = get_connection()
        c = conn.cursor()
        c.execute('INSERT INTO sales (customer_id, total_amount, advance, months, profit) VALUES (?, ?, ?, ?, ?)',
                  (customer_id, total_amount, advance, months, profit))
        conn.commit()
        conn.close()

    @staticmethod
    def get_sale(customer_id):
        conn = get_connection()
        c = conn.cursor()
        c.execute('SELECT * FROM sales WHERE customer_id=?', (customer_id,))
        sale = c.fetchone()
        conn.close()
        return sale

    @staticmethod
    def update_sale(customer_id, total_amount, advance, months, profit):
        conn = get_connection()
        c = conn.cursor()
        c.execute('UPDATE sales SET total_amount=?, advance=?, months=?, profit=? WHERE customer_id=?',
                  (total_amount, advance, months, profit, customer_id))
        conn.commit()
        conn.close()
