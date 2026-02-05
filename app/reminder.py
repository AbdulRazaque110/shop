from app.installment import InstallmentService
from datetime import datetime

class ReminderService:
    @staticmethod
    def get_due_installments():
        today = datetime.now().strftime('%Y-%m-%d')
        due = []
        for inst in InstallmentService.get_pending_installments():
            if inst[2] <= today:  # due_date
                due.append(inst)
        return due
