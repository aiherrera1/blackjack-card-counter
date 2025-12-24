from tkinter import Tk, ttk, N, W, E, S
from shoe import Shoe
from components import ControlsFrame, CardButtonsFrame, CountsFrame
from strategy_board import StrategyBoard
from stats import Stats
import threading
import queue


class Interface:
    def __init__(self) -> None:
        self.shoe = Shoe(2)
        self.last_numbers = []
        self.stats_queue = queue.Queue()

        self.root = Tk()
        self.root.title("Blackjack Card Counting and Strategy")
        self.root.geometry("1000x750")
        self.root.minsize(800, 600)

        self.mainframe = ttk.Frame(self.root, padding="10 10 10 10")
        self.mainframe.grid(column=0, row=0, sticky=(N, W, E, S))
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)

        self.create_widgets()
        self.update_numbers()
        self.update_board()
        self.root.after(100, self.process_queue)

    def create_widgets(self):
        ttk.Label(
            self.mainframe,
            text="Blackjack Card Counting and Strategy",
            font=("Helvetica", 16, "bold"),
        ).grid(column=0, row=0, columnspan=3, sticky=(N, W), pady=10)

        self.controls_frame = ControlsFrame(self.mainframe, self.shuffle_shoe)
        self.card_buttons_frame = CardButtonsFrame(
            self.mainframe, self.remove_card
        )
        self.card_buttons_frame.bind_keys(self.root)
        self.counts_frame = CountsFrame(self.mainframe)
        self.strategy_board = StrategyBoard(self.mainframe)

    def remove_card(self, card):
        self.last_numbers.insert(0, card)
        if len(self.last_numbers) > 10:
            self.last_numbers.pop()
        self.shoe.remove_card(card)
        self.update_numbers()
        self.update_board()

    def shuffle_shoe(self):
        num_of_decks = self.controls_frame.slider.get()
        self.shoe = Shoe(num_of_decks)
        self.last_numbers = []
        self.update_numbers()
        self.update_board()

    def update_numbers(self):
        self.counts_frame.update_counts(self.shoe, self.last_numbers)

    def update_board(self):
        threading.Thread(target=self.calculate_stats, args=(self.shoe,)).start()

    def calculate_stats(self, shoe):
        stats = Stats(shoe.count_of_cards)
        self.stats_queue.put(stats)

    def process_queue(self):
        try:
            stats = self.stats_queue.get_nowait()
            self.strategy_board.render_board(stats)
        except queue.Empty:
            pass
        finally:
            self.root.after(100, self.process_queue)


if __name__ == "__main__":
    interface = Interface()
    interface.root.mainloop()
