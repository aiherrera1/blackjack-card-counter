class Shoe:
    def __init__(self, num_of_decks) -> None:
        self.num_of_decks = num_of_decks
        self._running_count = 0
        self.count_of_cards = {
            str(i): 4 * self.num_of_decks for i in range(2, 10)
        }
        self.count_of_cards["1"] = 4 * self.num_of_decks
        self.count_of_cards["10"] = 16 * self.num_of_decks

    def total_cards(self):
        return sum(self.count_of_cards.values())

    def running_count(self):
        return self._running_count

    def true_count(self):
        if self.total_cards() == 0:
            return 0
        return self.running_count() / (self.total_cards() / 52)

    def remove_card(self, card):
        if self.count_of_cards[card] > 0:
            self.count_of_cards[card] -= 1
            if card in ["2", "3", "4", "5", "6"]:
                self._running_count += 1
            elif card in ["10", "1"]:
                self._running_count -= 1
