import tkinter as tk
from tkinter import ttk, messagebox
import threading
import math


def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.isqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True


def sieve_of_eratosthenes(limit):
    sieve = bytearray([1]) * (limit + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, int(math.isqrt(limit)) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    return [i for i, v in enumerate(sieve) if v]


class PrimeFinderApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Prime Finder")
        self.resizable(False, False)
        self._build_ui()

    def _build_ui(self):
        pad = {"padx": 10, "pady": 6}

        mode_frame = ttk.LabelFrame(self, text="Mode")
        mode_frame.grid(row=0, column=0, columnspan=2, sticky="ew", **pad)

        self.mode = tk.StringVar(value="range")
        ttk.Radiobutton(mode_frame, text="Find primes up to N", variable=self.mode,
                        value="range", command=self._on_mode).pack(anchor="w", padx=8, pady=2)
        ttk.Radiobutton(mode_frame, text="Check single number", variable=self.mode,
                        value="single", command=self._on_mode).pack(anchor="w", padx=8, pady=2)

        input_frame = ttk.LabelFrame(self, text="Input")
        input_frame.grid(row=1, column=0, columnspan=2, sticky="ew", **pad)

        self.label_n = ttk.Label(input_frame, text="Upper limit N:")
        self.label_n.grid(row=0, column=0, sticky="w", padx=8, pady=4)
        self.entry_n = ttk.Entry(input_frame, width=20)
        self.entry_n.grid(row=0, column=1, padx=8, pady=4)

        self.btn_run = ttk.Button(self, text="Find Primes", command=self._start)
        self.btn_run.grid(row=2, column=0, **pad, sticky="ew")

        self.btn_clear = ttk.Button(self, text="Clear", command=self._clear)
        self.btn_clear.grid(row=2, column=1, **pad, sticky="ew")

        result_frame = ttk.LabelFrame(self, text="Results")
        result_frame.grid(row=3, column=0, columnspan=2, sticky="nsew", **pad)

        self.status_var = tk.StringVar(value="Ready")
        ttk.Label(self, textvariable=self.status_var, anchor="w").grid(
            row=4, column=0, columnspan=2, sticky="ew", padx=10)

        self.result_box = tk.Text(result_frame, width=60, height=18,
                                  state="disabled", wrap="word",
                                  font=("Consolas", 10))
        scrollbar = ttk.Scrollbar(result_frame, command=self.result_box.yview)
        self.result_box.configure(yscrollcommand=scrollbar.set)
        self.result_box.grid(row=0, column=0, sticky="nsew")
        scrollbar.grid(row=0, column=1, sticky="ns")

        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=1)

    def _on_mode(self):
        mode = self.mode.get()
        self.label_n.config(text="Upper limit N:" if mode == "range" else "Number to check:")

    def _start(self):
        raw = self.entry_n.get().strip()
        if not raw.lstrip("-").isdigit():
            messagebox.showerror("Invalid input", "Please enter a whole number.")
            return
        n = int(raw)
        if n < 0:
            messagebox.showerror("Invalid input", "Please enter a non-negative number.")
            return

        self.btn_run.config(state="disabled")
        self.status_var.set("Computing...")
        threading.Thread(target=self._compute, args=(n,), daemon=True).start()

    def _compute(self, n):
        try:
            if self.mode.get() == "single":
                result = f"{n} is {'a prime' if is_prime(n) else 'not a prime'} number."
                count_line = ""
            else:
                primes = sieve_of_eratosthenes(n)
                count_line = f"Found {len(primes):,} prime(s) up to {n:,}\n\n"
                result = "  ".join(str(p) for p in primes)
        except Exception as e:
            result = f"Error: {e}"
            count_line = ""

        self.after(0, self._show_result, count_line, result)

    def _show_result(self, count_line, result):
        self.result_box.config(state="normal")
        self.result_box.delete("1.0", "end")
        self.result_box.insert("end", count_line + result)
        self.result_box.config(state="disabled")
        self.status_var.set("Done.")
        self.btn_run.config(state="normal")

    def _clear(self):
        self.entry_n.delete(0, "end")
        self.result_box.config(state="normal")
        self.result_box.delete("1.0", "end")
        self.result_box.config(state="disabled")
        self.status_var.set("Ready")


if __name__ == "__main__":
    app = PrimeFinderApp()
    app.mainloop()
