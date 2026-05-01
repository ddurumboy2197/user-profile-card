import tkinter as tk

class UserProfileCard:
    def __init__(self, root):
        self.root = root
        self.root.title("User Profile Card")
        self.root.geometry("300x200")

        self.avatar = tk.Label(self.root, text="Avatar", bg="gray", width=20, height=5)
        self.avatar.pack(pady=10)

        self.name = tk.Label(self.root, text="John Doe", font=("Arial", 14))
        self.name.pack(pady=10)

        self.status = tk.Label(self.root, text="Online", bg="green", fg="white", width=20, height=2)
        self.status.pack(pady=10)

if __name__ == "__main__":
    root = tk.Tk()
    app = UserProfileCard(root)
    root.mainloop()
