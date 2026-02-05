from app.database import get_connection

class CustomerService:
    @staticmethod
    def add_customer(name, mobile, device, sale_date):
        conn = get_connection()
        c = conn.cursor()
        c.execute('INSERT INTO customers (name, mobile, device, sale_date) VALUES (?, ?, ?, ?)',
                  (name, mobile, device, sale_date))
        conn.commit()
        conn.close()

    @staticmethod
    def get_customers():
        conn = get_connection()
        c = conn.cursor()
        c.execute('SELECT * FROM customers')
        customers = c.fetchall()
        conn.close()
        return customers

    @staticmethod
    def search_customers(query):
        conn = get_connection()
        c = conn.cursor()
        c.execute('SELECT * FROM customers WHERE name LIKE ? OR mobile LIKE ?',
                  (f'%{query}%', f'%{query}%'))
        results = c.fetchall()
        conn.close()
        return results

    @staticmethod
    def delete_customer(customer_id):
        conn = get_connection()
        c = conn.cursor()
        c.execute('DELETE FROM customers WHERE id=?', (customer_id,))
        conn.commit()
        conn.close()

    @staticmethod
    def update_customer(customer_id, name, mobile, device, sale_date):
        conn = get_connection()
        c = conn.cursor()
        c.execute('UPDATE customers SET name=?, mobile=?, device=?, sale_date=? WHERE id=?',
                  (name, mobile, device, sale_date, customer_id))
        conn.commit()
        conn.close()
