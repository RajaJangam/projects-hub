import customtkinter as ctk
import os
import ast
import operator as op


# ---------------- SAFE EVALUATOR ---------------- #
operators = {
    ast.Add: op.add,
    ast.Sub: op.sub,
    ast.Mult: op.mul,
    ast.Div: op.truediv,
    ast.Pow: op.pow,
    ast.USub: op.neg,
}


def safe_eval(expression):
    def eval_node(node):
        if isinstance(node, ast.Constant):  # numbers
            return node.value

        if isinstance(node, ast.BinOp):
            return operators[type(node.op)](
                eval_node(node.left),
                eval_node(node.right)
            )

        if isinstance(node, ast.UnaryOp):
            return operators[type(node.op)](eval_node(node.operand))

        raise ValueError("Invalid Expression")

    tree = ast.parse(expression, mode="eval")
    return eval_node(tree.body)


# ---------------- CALCULATOR APP ---------------- #
class Calculator(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window setup
        self.title("Calculator")
        self.geometry("400x600")
        self.resizable(False, False)

        # Icon handling (safe)
        if os.path.exists("calculator.ico"):
            self.iconbitmap("calculator.ico")

        # Theme
        ctk.set_appearance_mode("dark")
        self.bg_color = "#121212"
        self.button_color = "#1e1e1e"
        self.accent_color = "#4fd1c5"

        self.configure(fg_color=self.bg_color)

        # State
        self.current_expression = "0"

        # UI
        self.create_widgets()

    # ---------------- UI ---------------- #
    def create_widgets(self):

        # Display Frame
        display_frame = ctk.CTkFrame(self, fg_color=self.bg_color)
        display_frame.pack(fill="x", padx=20, pady=(40, 10))

        self.operation_label = ctk.CTkLabel(
            display_frame,
            text="",
            font=("Arial", 24),
            text_color=self.accent_color
        )
        self.operation_label.pack(anchor="e")

        self.result_entry = ctk.CTkEntry(
            display_frame,
            font=("Arial", 48),
            fg_color=self.bg_color,
            text_color="white",
            border_width=0,
            justify="right"
        )
        self.result_entry.pack(fill="x")
        self.result_entry.insert(0, "0")
        self.result_entry.configure(state="readonly")

        # Button Frame
        button_frame = ctk.CTkFrame(self, fg_color=self.bg_color)
        button_frame.pack(expand=True, fill="both", padx=20, pady=20)

        buttons = [
            "CE", "+/-", "%", "/",
            "7", "8", "9", "*",
            "4", "5", "6", "-",
            "1", "2", "3", "+",
            "0", ".", "="
        ]

        row = 0
        col = 0

        for btn in buttons:

            if btn in ["CE", "+/-", "%", "/", "*", "-", "+", "="]:
                color = self.accent_color
                text_color = "black"
            else:
                color = self.button_color
                text_color = "white"

            button = ctk.CTkButton(
                button_frame,
                text=btn,
                width=70,
                height=70,
                fg_color=color,
                text_color=text_color,
                font=("Arial", 22),
                command=lambda x=btn: self.on_click(x)
            )

            # Special handling for 0 button
            if btn == "0":
                button.grid(row=row, column=col, columnspan=2, sticky="nsew", padx=5, pady=5)
                col += 2
            else:
                button.grid(row=row, column=col, sticky="nsew", padx=5, pady=5)
                col += 1

            if col > 3:
                col = 0
                row += 1

        # Grid config
        for i in range(5):
            button_frame.grid_rowconfigure(i, weight=1)
        for i in range(4):
            button_frame.grid_columnconfigure(i, weight=1)

    # ---------------- LOGIC ---------------- #
    def on_click(self, key):
        if key == "CE":
            self.current_expression = "0"

        elif key == "=":
            try:
                result = safe_eval(self.current_expression)
                self.current_expression = str(result)
            except:
                self.current_expression = "Error"

        elif key == "+/-":
            try:
                value = float(self.current_expression)
                self.current_expression = str(-value)
            except:
                pass

        elif key == "%":
            try:
                value = float(self.current_expression)
                self.current_expression = str(value / 100)
            except:
                pass

        else:
            if self.current_expression == "0" or self.current_expression == "Error":
                self.current_expression = key
            else:
                self.current_expression += key

        self.update_display()

    # ---------------- DISPLAY ---------------- #
    def update_display(self):
        self.operation_label.configure(text=self.current_expression)

        self.result_entry.configure(state="normal")
        self.result_entry.delete(0, ctk.END)
        self.result_entry.insert(0, self.current_expression)
        self.result_entry.configure(state="readonly")


# ---------------- RUN APP ---------------- #
if __name__ == "__main__":
    app = Calculator()
    app.mainloop()