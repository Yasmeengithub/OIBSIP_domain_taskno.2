import socket
import threading
import tkinter as tk
from tkinter import simpledialog, scrolledtext, messagebox

HOST = '127.0.0.1'
PORT = 5555

# ---------------- LOGIN POPUP ---------------- #

root = tk.Tk()

# Bring popup to front
root.attributes('-topmost', True)

# Hide empty window
root.withdraw()

# Update window
root.update()

username = simpledialog.askstring(
    "Login",
    "Enter Username",
    parent=root
)

if username is None:
    exit()

# ---------------- CHAT CLIENT ---------------- #

class ChatClient:

    def __init__(self):

        self.window = tk.Tk()

        self.window.title("Advanced Chat Application")

        self.window.geometry("600x500")

        # Chat Area
        self.chat_area = scrolledtext.ScrolledText(
            self.window,
            wrap=tk.WORD,
            width=70,
            height=20,
            font=("Arial", 12)
        )

        self.chat_area.pack(padx=10, pady=10)

        # Message Entry
        self.msg_entry = tk.Entry(
            self.window,
            width=40,
            font=("Arial", 12)
        )

        self.msg_entry.pack(
            side=tk.LEFT,
            padx=10,
            pady=10
        )

        # Send Button
        self.send_button = tk.Button(
            self.window,
            text="Send",
            width=10,
            command=self.send_message
        )

        self.send_button.pack(
            side=tk.LEFT,
            padx=5
        )

        # Socket Connection
        self.client = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        try:

            self.client.connect((HOST, PORT))

        except:

            messagebox.showerror(
                "Error",
                "Cannot connect to server"
            )

            exit()

        # Start receive thread
        receive_thread = threading.Thread(
            target=self.receive_messages
        )

        receive_thread.start()

        # Window close event
        self.window.protocol(
            "WM_DELETE_WINDOW",
            self.stop
        )

        self.window.mainloop()

    # Send Message
    def send_message(self):

        message = f"{username}: {self.msg_entry.get()}"

        self.client.send(message.encode())

        self.msg_entry.delete(0, tk.END)

    # Receive Messages
    def receive_messages(self):

        while True:

            try:

                message = self.client.recv(1024).decode()

                if message == "USERNAME":

                    self.client.send(
                        username.encode()
                    )

                else:

                    self.chat_area.insert(
                        tk.END,
                        message + "\n"
                    )

                    self.chat_area.yview(tk.END)

            except:

                self.client.close()

                break

    # Close Application
    def stop(self):

        self.client.close()

        self.window.destroy()


# ---------------- START APPLICATION ---------------- #

ChatClient()