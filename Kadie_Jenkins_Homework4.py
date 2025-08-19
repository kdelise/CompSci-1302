from tkinter import Tk, Button, Entry, Label, Text, Frame, END
from tkinter.messagebox import showinfo

class Node:
    def __init__(self, value=0, next=None):
        self.value = value
        self.next = next

def game(n, k):
    # Create a circular linked list of nodes numbered 0 to n-1
    head = Node(0)
    current = head
    for i in range(1, n):
        current.next = Node(i)
        current = current.next
    current.next = head  # Complete the circle

    # Initialize the elimination process
    while current.next != current:
        # Move `k-1` steps to reach the node to eliminate
        for _ in range(k - 1):
            current = current.next
        eliminated_player = current.next.value
        current.next = current.next.next  # Remove the eliminated node from the circle
        yield eliminated_player  # Yield each eliminated player

    # Yield the last remaining player (the winner)
    yield current.value

class EliminationGame:
    def __init__(self, root):
        self.root = root
        self.root.title("N and K Elimination Game")

        # Initialize variables
        self.n = None
        self.k = None
        self.generator = None
        self.players = []

        # Input fields for N and K
        Label(root, text="N").grid(row=0, column=0, padx=10, pady=5)
        self.n_entry = Entry(root)
        self.n_entry.grid(row=0, column=1, padx=10, pady=5)

        Label(root, text="K").grid(row=1, column=0, padx=10, pady=5)
        self.k_entry = Entry(root)
        self.k_entry.grid(row=1, column=1, padx=10, pady=5)

        # Text widget for informational messages
        self.text_widget = Text(root, height=20, width=50, wrap="word")
        self.text_widget.grid(row=2, column=0, columnspan=2, padx=10, pady=10)

        # Start and Eliminate buttons
        self.start_button = Button(root, text="Start", command=self.start_game)
        self.start_button.grid(row=3, column=0, columnspan=2, pady=5)

        self.eliminate_button = Button(root, text="Eliminate", command=self.eliminate_player)
        self.eliminate_button.grid(row=4, column=0, columnspan=2, pady=5)
        self.eliminate_button.grid_remove()  # Hide initially

        # Frame for player icons
        self.player_frame = Frame(root)
        self.player_frame.grid(row=5, column=0, columnspan=2, padx=10, pady=10)

    def start_game(self):
        try:
            self.n = int(self.n_entry.get())
            self.k = int(self.k_entry.get())
            if not (1 < self.n < 12) or self.k < 1:
                raise ValueError
        except ValueError:
            showinfo(message='1 < N < 12 \n K >= 1')
            return

        # Set up game state
        self.text_widget.delete("1.0", END)
        self.text_widget.insert(END, f"Game started. N={self.n} K={self.k}\n")

        # Clear previous game data
        for widget in self.player_frame.winfo_children():
            widget.destroy()
        
        # Display players in a line
        self.players = [Label(self.player_frame, text=f"Player {i}", bg="darkgreen", padx=5, pady=2)
                        for i in range(self.n)]
        for i, player_label in enumerate(self.players):
            player_label.grid(row=0, column=i, padx=5, pady=5)

        # Show Eliminate button
        self.eliminate_button.grid()

        # Create a generator for the elimination sequence
        self.generator = game(self.n, self.k)

    def eliminate_player(self):
        try:
            eliminated_player = next(self.generator)  # Get the next eliminated player
            self.text_widget.insert(END, f" Player {eliminated_player} is eliminated.\n")

            # Update display to show eliminated player
            self.players[eliminated_player].config(bg="red", text=f"(Eliminated)")

            # Check if there's only one player left
            remaining_players = [p for p in self.players if "Eliminated" not in p.cget("text")]
            if len(remaining_players) == 1:
                winner = remaining_players[0].cget("text").split()[1]
                showinfo("Game Over", f"Winner is Player {winner}!")
                self.text_widget.delete("1.0", END)
                self.reset_game()
        except StopIteration:
            pass   # end of generator when no players are left

    def reset_game(self):
        """Reset the UI to prepare for a new game."""
        self.eliminate_button.grid_remove()
        for widget in self.player_frame.winfo_children():
            widget.destroy()
        self.n_entry.delete(0, END)
        self.k_entry.delete(0, END)


root = Tk()
app = EliminationGame(root)
root.mainloop()
