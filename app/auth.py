from app.database import get_connection

def check_pin(pin):
    conn = get_connection()
    c = conn.cursor()
    c.execute('SELECT pin FROM users WHERE pin=?', (pin,))
    result = c.fetchone()
    conn.close()
    return result is not None

def set_pin(pin):
    conn = get_connection()
    c = conn.cursor()
    c.execute('DELETE FROM users')
    c.execute('INSERT INTO users (pin) VALUES (?)', (pin,))
    conn.commit()
    conn.close()
