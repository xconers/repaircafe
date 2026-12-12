# === Stage 55: Тесты основных операций ===
# Project: RepairCafe
import unittest


class RepairTicket:
    def __init__(self, device, fault, master, date):
        self.device = device
        self.fault = fault
        self.master = master
        self.date = date

    def edit(self, **kwargs):
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)

    def to_dict(self):
        return {
            'device': self.device,
            'fault': self.fault,
            'master': self.master,
            'date': self.date,
        }


class TestRepairTicket(unittest.TestCase):
    def test_create_ticket(self):
        ticket = RepairTicket('laptop', 'no power', 'ivan', '2024-01-01')
        self.assertEqual(ticket.device, 'laptop')
        self.assertEqual(ticket.fault, 'no power')
        self.assertEqual(ticket.master, 'ivan')
        self.assertEqual(ticket.date, '2024-01-01')

    def test_edit_ticket(self):
        ticket = RepairTicket('laptop', 'no power', 'ivan', '2024-01-01')
        ticket.edit(fault='overheating', master='petr')
        self.assertEqual(ticket.fault, 'overheating')
        self.assertEqual(ticket.master, 'petr')
        self.assertEqual(ticket.device, 'laptop')

    def test_edit_invalid_field(self):
        ticket = RepairTicket('laptop', 'no power', 'ivan', '2024-01-01')
        ticket.edit(status='done')
        self.assertNotIn('status', ticket.to_dict())

    def test_to_dict(self):
        ticket = RepairTicket('phone', 'cracked screen', 'maria', '2024-02-02')
        data = ticket.to_dict()
        self.assertEqual(data['device'], 'phone')
        self.assertEqual(data['fault'], 'cracked screen')
        self.assertEqual(data['master'], 'maria')
        self.assertEqual(data['date'], '2024-02-02')

    def test_update_date(self):
        ticket = RepairTicket('tablet', 'slow', 'oleg', '2024-01-01')
        ticket.edit(date='2024-03-03')
        self.assertEqual(ticket.date, '2024-03-03')


if __name__ == '__main__':
    unittest.main()
