from tkinter import ttk, Scale, HORIZONTAL, StringVar, N, W, E


class ControlsFrame(ttk.Frame):
    def __init__(self, parent, shuffle_callback):
        super().__init__(parent, padding="5 5 5 5", relief="ridge")
        self.grid(column=2, row=1, sticky=(N, W))

        ttk.Label(
            self, text="Controls", font=("Helvetica", 12, "bold")
        ).grid(column=0, row=0, columnspan=2)

        ttk.Label(self, text="Number of Decks:").grid(
            column=0, row=1, sticky=W
        )
        self.slider = Scale(
            self, from_=1, to=8, orient=HORIZONTAL, length=150
        )
        self.slider.set(2)  # Default value
        self.slider.grid(column=0, row=2, sticky=(W, E))

        ttk.Button(self, text="Shuffle", command=shuffle_callback).grid(
            column=0, row=3, sticky=W, pady=10
        )


class CardButtonsFrame(ttk.Frame):
    def __init__(self, parent, remove_card_callback):
        super().__init__(parent, padding="5 5 5 5", relief="ridge")
        self.grid(column=0, row=1, sticky=(N, W))
        self.remove_card_callback = remove_card_callback

        ttk.Label(self, text="Cards", font=("Helvetica", 12, "bold")).grid(
            column=0, row=0, columnspan=2
        )

        self.card_values = [
            str(i) for i in range(1, 11)
        ]  # '1' represents Ace
        for idx, val in enumerate(self.card_values):
            display_val = "A" if val == "1" else val
            button = ttk.Button(
                self,
                text=display_val,
                command=lambda v=val: self.remove_card_callback(v),
                width=5,
            )
            button.grid(
                column=idx % 2,
                row=1 + idx // 2,
                sticky=(W, E),
                padx=5,
                pady=5,
            )

    def bind_keys(self, root):
        for val in self.card_values:
            key = val if val != "10" else "+"
            root.bind(
                key, lambda event, v=val: self.remove_card_callback(v)
            )


class CountsFrame(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent, padding="5 5 5 5", relief="ridge")
        self.grid(column=1, row=1, sticky=(N, W))

        ttk.Label(self, text="Counts", font=("Helvetica", 12, "bold")).grid(
            column=0, row=0, columnspan=2
        )

        self.card_values = [str(i) for i in range(1, 11)]
        self.card_counts = {}
        for idx, val in enumerate(self.card_values):
            self.card_counts[val] = StringVar()
            display_val = "A" if val == "1" else val
            ttk.Label(self, text=f"{display_val}:").grid(
                column=0, row=1 + idx, sticky=W
            )
            ttk.Label(self, textvariable=self.card_counts[val]).grid(
                column=1, row=1 + idx, sticky=W
            )

        self.cards_left = StringVar()
        ttk.Label(self, textvariable=self.cards_left).grid(
            column=0,
            row=1 + len(self.card_values),
            columnspan=2,
            sticky=W,
            pady=5,
        )

        self.running_count = StringVar()
        ttk.Label(self, textvariable=self.running_count).grid(
            column=0,
            row=2 + len(self.card_values),
            columnspan=2,
            sticky=W,
            pady=5,
        )

        self.true_count = StringVar()
        ttk.Label(self, textvariable=self.true_count).grid(
            column=0,
            row=3 + len(self.card_values),
            columnspan=2,
            sticky=W,
            pady=5,
        )

        self.expectation = StringVar()
        ttk.Label(self, textvariable=self.expectation).grid(
            column=0,
            row=4 + len(self.card_values),
            columnspan=2,
            sticky=W,
            pady=5,
        )

        self.last_cards_var = StringVar()
        ttk.Label(self, textvariable=self.last_cards_var).grid(
            column=0,
            row=5 + len(self.card_values),
            columnspan=2,
            sticky=W,
            pady=5,
        )

    def update_counts(self, shoe, last_numbers):
        for val, var in self.card_counts.items():
            count = shoe.count_of_cards.get(val, 0)
            var.set(f"{count}")

        self.cards_left.set(f"Cards Left: {shoe.total_cards()}")
        self.running_count.set(
            f"Running Count: {round(shoe.running_count(), 5)}"
        )
        self.true_count.set(f"True Count: {round(shoe.true_count(), 5)}")
        expectation_value = round(shoe.true_count(), 5) * 0.5 - 0.5
        self.expectation.set(f"Expectation: {expectation_value:+.5f}")
        last_cards_display = ["A" if c == "1" else c for c in last_numbers]
        self.last_cards_var.set(
            "Last Cards: " + ", ".join(last_cards_display)
        )
