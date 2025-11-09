import tkinter as tk
from tkinter import messagebox

# --- Settings you can change safely ---
DELAY_MS = 200         # milliseconds between new windows
MAX_WINDOWS = 500      # safety cap (set to a reasonable number)
# --------------------------------------

class PrankApp:
    def __init__(self, root):
        self.root = root
        root.title("Prank controller")
        root.geometry("320x140")

        self.count = 0
        self.running = False

        tk.Label(root, text="Controlled popup prank").pack(pady=(8,0))
        self.status = tk.Label(root, text=f"Created: {self.count}")
        self.status.pack()

        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)

        self.start_btn = tk.Button(btn_frame, text="Start", command=self.start)
        self.start_btn.grid(row=0, column=0, padx=6)

        self.stop_btn = tk.Button(btn_frame, text="Stop", command=self.stop, state="disabled")
        self.stop_btn.grid(row=0, column=1, padx=6)

        self.warn_btn = tk.Button(root, text="Safety info", command=self.safety_info)
        self.warn_btn.pack(pady=(4,0))

    def safety_info(self):
        messagebox.showinfo("Safety", "This demo creates many windows. Use only on your own machine, "
                            "keep the max small, and press Stop to cancel.")

    def start(self):
        if self.running:
            return
        self.running = True
        self.start_btn.config(state="disabled")
        self.stop_btn.config(state="normal")
        self.count = 0
        self.spawn_loop()

    def stop(self):
        self.running = False
        self.start_btn.config(state="normal")
        self.stop_btn.config(state="disabled")

    def spawn_loop(self):
        if not self.running:
            return
        if self.count >= MAX_WINDOWS:
            # reached safety cap — stop automatically
            messagebox.showinfo("Stopped", f"Reached the safety cap of {MAX_WINDOWS} windows.")
            self.stop()
            return

        self.create_popup()
        self.count += 1
        self.status.config(text=f"Created: {self.count}")

        # schedule next spawn
        self.root.after(DELAY_MS, self.spawn_loop)

    def create_popup(self):
        top = tk.Toplevel(self.root)
        top.title(f"Gotcha! #{self.count+1}")
        # small size and offset so they scatter on the screen
        w, h = 220, 90
        x = 50 + (self.count * 25) % 800
        y = 50 + (self.count * 20) % 600
        top.geometry(f"{w}x{h}+{x}+{y}")
        # content
        tk.Label(top, text="hi my name is adam\nthis is a message box", justify="center").pack(expand=True)
        # quick close button for each popup
        tk.Button(top, text="Close", command=top.destroy).pack(pady=(0,6))
        # Make sure closing main window also closes these
        top.transient(self.root)

if __name__ == "__main__":
    root = tk.Tk()
    app = PrankApp(root)
    root.mainloop()
