import tkinter as tk

BG = "#2b2b2b"
DISPLAY_BG = "#1e1e1e"
DISPLAY_FG = "#000000"
BTN_DIGIT_BG = "#3c3c3c"
BTN_DIGIT_FG = "#FFFFFF"
BTN_OP_BG = "#505050"
BTN_OP_FG = "#ffffff"
BTN_EQ_BG = "#ff9500"
BTN_EQ_FG = "#ffffff"
BTN_CLEAR_BG = "#a5a5a5"
BTN_CLEAR_FG = "#000000"
FONT_DISPLAY = ("Helvetica", 28, "normal")
FONT_BTN = ("Helvetica", 18, "normal")

BUTTONS = [
    [("C",  "clear"),  ("←", "back"),  ("%", "%"),   ("÷", "/")],
    [("7",  "7"),      ("8", "8"),      ("9", "9"),   ("×", "*")],
    [("4",  "4"),      ("5", "5"),      ("6", "6"),   ("−", "-")],
    [("1",  "1"),      ("2", "2"),      ("3", "3"),   ("+", "+")],
    [("±",  "sign"),   ("0", "0"),      (".", "."),   ("=", "=")],
]


def _btn_colors(val: str) -> tuple[str, str]:
    if val in ("clear", "back"):
        return BTN_CLEAR_BG, BTN_CLEAR_FG
    if val in ("/", "*", "-", "+", "="):
        return BTN_EQ_BG, BTN_EQ_FG
    if val == "%":
        return BTN_OP_BG, BTN_OP_FG
    return BTN_DIGIT_BG, BTN_DIGIT_FG


class Calculator:
    def __init__(self):
        self._expr = ""

        self.root = tk.Tk()
        self.root.title("Калькулятор")
        self.root.resizable(False, False)
        self.root.configure(bg=BG)

        self._var = tk.StringVar(value="0")
        display = tk.Entry(
            self.root,
            textvariable=self._var,
            font=FONT_DISPLAY,
            bg=DISPLAY_BG,
            fg=DISPLAY_FG,
            insertbackground=DISPLAY_FG,
            bd=0,
            relief="flat",
            justify="right",
            state="readonly",
        )
        display.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=12, pady=(12, 6), ipady=14)

        for r, row in enumerate(BUTTONS, start=1):
            for c, (label, val) in enumerate(row):
                bg, fg = _btn_colors(val)
                btn = tk.Button(
                    self.root,
                    text=label,
                    font=FONT_BTN,
                    bg=bg,
                    fg=fg,
                    activebackground=bg,
                    activeforeground=fg,
                    bd=0,
                    relief="flat",
                    cursor="hand2",
                    command=lambda v=val: self._handle(v),
                )
                btn.grid(row=r, column=c, sticky="nsew", padx=4, pady=4, ipadx=8, ipady=14)

        for i in range(4):
            self.root.columnconfigure(i, weight=1)
        for i in range(6):
            self.root.rowconfigure(i, weight=1)

        self.root.bind("<Key>", self._on_key)

    def _handle(self, val: str):
        if val == "clear":
            self.clear()
        elif val == "back":
            self.backspace()
        elif val == "sign":
            self.toggle_sign()
        elif val == "=":
            self.calculate()
        else:
            self.press(val)

    def _on_key(self, event):
        key = event.keysym
        char = event.char
        if char in "0123456789.":
            self.press(char)
        elif char in "+-*/%":
            self.press(char)
        elif key == "Return" or key == "KP_Enter":
            self.calculate()
        elif key == "BackSpace":
            self.backspace()
        elif key == "Escape":
            self.clear()

    def press(self, char: str):
        if self._expr in ("Ошибка",):
            self._expr = ""
        self._expr += char
        self._var.set(self._expr)

    def calculate(self):
        try:
            expr = self._expr.replace("%", "/100")
            result = eval(expr, {"__builtins__": {}}, {})  # noqa: S307
            # Drop trailing .0 for whole numbers
            if isinstance(result, float) and result.is_integer():
                result = int(result)
            self._expr = str(result)
            self._var.set(self._expr)
        except Exception:
            self._expr = ""
            self._var.set("Ошибка")

    def clear(self):
        self._expr = ""
        self._var.set("0")

    def backspace(self):
        if self._expr:
            self._expr = self._expr[:-1]
        self._var.set(self._expr if self._expr else "0")

    def toggle_sign(self):
        if not self._expr or self._expr == "0":
            return
        if self._expr.startswith("-(") and self._expr.endswith(")"):
            self._expr = self._expr[2:-1]
        else:
            self._expr = f"-({self._expr})"
        self._var.set(self._expr)

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    Calculator().run()
