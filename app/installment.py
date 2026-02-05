from app.database import get_connection

class InstallmentService:
    @staticmethod
    def add_installment(customer_id, due_date, paid_amount):
        conn = get_connection()
        c = conn.cursor()
        c.execute('INSERT INTO installments (customer_id, due_date, paid_amount) VALUES (?, ?, ?)',
                  (customer_id, due_date, paid_amount))
        conn.commit()
        conn.close()

    @staticmethod
    def get_installments(customer_id):
        conn = get_connection()
        c = conn.cursor()
        c.execute('SELECT * FROM installments WHERE customer_id=?', (customer_id,))
        installments = c.fetchall()
        conn.close()
        return installments

    @staticmethod
    def delete_installments(customer_id):
        conn = get_connection()
        c = conn.cursor()
        c.execute('DELETE FROM installments WHERE customer_id=?', (customer_id,))
        conn.commit()
        conn.close()

    @staticmethod
    def get_pending_installments():
        conn = get_connection()
        c = conn.cursor()
        c.execute('SELECT * FROM installments WHERE paid_amount=0')
        pending = c.fetchall()
        conn.close()
        return pending
