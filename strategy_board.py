from tkinter import ttk, Label, N, W, E


class StrategyBoard(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent, padding="5 5 5 5", relief="ridge")
        self.grid(
            column=0, row=2, columnspan=3, sticky=(N, W, E), pady=10
        )
        self.board_labels = {}
        self.move_colors = {
            "HIT": ("H", "#FF6347"),
            "STAND": ("S", "#32CD32"),
            "DOUBLE": ("D", "#1E90FF"),
            "SPLIT": ("Y", "#FFD700"),
            "NONE": ("N", "#6388FF"),
        }
        self._make_board()

    def _make_board(self):
        ttk.Label(
            self, text="Strategy Board", font=("Helvetica", 14, "bold")
        ).grid(column=0, row=0, columnspan=12, pady=5)

        dealer_upcards = [2, 3, 4, 5, 6, 7, 8, 9, 10, 1]
        for idx, val in enumerate(dealer_upcards):
            display_val = "A" if val == 1 else str(val)
            Label(
                self, text=display_val, bg="gray", width=5, relief="solid"
            ).grid(column=1 + idx, row=1, sticky=(W, E))

        self._create_section("HARD", range(8, 19), 2, dealer_upcards)
        self._create_section(
            "SOFT", range(12, 20), 2 + len(range(8, 19)) + 1, dealer_upcards
        )
        player_pairs = [2, 3, 4, 5, 6, 7, 8, 9, 10, 1]
        self._create_section(
            "",
            player_pairs,
            2 + len(range(8, 19)) + 1 + len(range(12, 20)) + 1,
            dealer_upcards,
            is_split=True,
        )

    def _create_section(
        self, name, rows, row_offset, dealer_upcards, is_split=False
    ):
        for row_idx, total in enumerate(rows):
            if is_split:
                display_text = "A,A" if total == 1 else f"{total},{total}"
            else:
                display_text = f"{name} {total}"
            Label(
                self, text=display_text, bg="gray", width=10, relief="solid"
            ).grid(column=0, row=row_offset + row_idx, sticky=(W, E))

            for col_idx, dealer_card in enumerate(dealer_upcards):
                move_label = Label(
                    self, text="", bg="white", width=5, relief="solid"
                )
                move_label.grid(
                    column=1 + col_idx, row=row_offset + row_idx, sticky=(W, E)
                )
                key = (
                    f"{'split' if is_split else name.lower()}"
                    f"({dealer_card},{total})"
                )
                self.board_labels[key] = move_label

    def render_board(self, stats):
        self._update_section(stats.hard_board, "hard", range(8, 19))
        self._update_section(stats.soft_board, "soft", range(12, 20))
        self._update_section(
            stats.split_board,
            "split",
            [2, 3, 4, 5, 6, 7, 8, 9, 10, 1],
            is_split=True,
            stats=stats,
        )

    def _update_section(self, board_data, name, rows, is_split=False, stats=None):
        dealer_upcards = [2, 3, 4, 5, 6, 7, 8, 9, 10, 1]
        for dealer_card in dealer_upcards:
            for total in rows:
                move = board_data.get((total, dealer_card), "NONE")
                if is_split and move != "SPLIT":
                    move = stats.hard_board.get((total*2, dealer_card), "NONE")

                text, color = self.move_colors.get(move, ("", "gray"))
                key = f"{name}({dealer_card},{total})"
                label = self.board_labels.get(key)
                if label:
                    label.configure(text=text, bg=color)
