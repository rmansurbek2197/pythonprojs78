class LotterySimulator:
    def __init__(self):
        self.tickets = []
        self.winning_numbers = []

    def generate_winning_numbers(self):
        import random
        self.winning_numbers = random.sample(range(1, 50), 6)
        return self.winning_numbers

    def buy_ticket(self):
        import random
        ticket = random.sample(range(1, 50), 6)
        self.tickets.append(ticket)
        return ticket

    def check_ticket(self, ticket):
        if set(ticket) == set(self.winning_numbers):
            return "Jackpot!"
        elif len(set(ticket) & set(self.winning_numbers)) == 5:
            return "5 ta raqam to'g'ri"
        elif len(set(ticket) & set(self.winning_numbers)) == 4:
            return "4 ta raqam to'g'ri"
        elif len(set(ticket) & set(self.winning_numbers)) == 3:
            return "3 ta raqam to'g'ri"
        else:
            return "Hech qanday raqam to'g'ri emas"

    def play_lottery(self):
        self.generate_winning_numbers()
        print("G'olib chipta raqamlari: ", self.winning_numbers)
        for i in range(10):
            ticket = self.buy_ticket()
            print(f"Chipta {i+1} raqamlari: {ticket}")
            result = self.check_ticket(ticket)
            print(f"Natija: {result}")

lottery = LotterySimulator()
lottery.play_lottery()