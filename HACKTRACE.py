import tkinter as tk
from tkinter import messagebox
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
QUIZ_DIR = BASE_DIR / "quiz"
CTF_DIR = BASE_DIR / "ctf"


def run_bash_script(script_path, user_input):
    """Run a trusted project Bash script with input passed as a separate argument."""
    try:
        result = subprocess.run(
            ["bash", str(script_path), user_input],
            cwd=BASE_DIR,
            text=True,
            capture_output=True,
            timeout=5,
            check=False,
        )
    except FileNotFoundError as exc:
        raise RuntimeError(
            "Bash was not found. On Windows, install Git for Windows (Git Bash) "
            "or enable WSL, and make sure 'bash' is available on PATH."
        ) from exc
    except subprocess.TimeoutExpired as exc:
        raise RuntimeError("The validation script timed out.") from exc

    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "The validation script failed.")
    return result.stdout.strip()


questions = [
    ("What does IP stand for?", "q1.sh"),
    ("Which device connects multiple networks?", "q2.sh"),
    ("Which Linux command shows network info?", "q3.sh"),
    ("Which layer handles routing in OSI?", "q4.sh"),
    ("Which protocol converts domain to IP?", "q5.sh"),
]

root = tk.Tk()
root.title("HACKTRACE - Networking & CTF")
root.geometry("650x450")


def clear():
    for widget in root.winfo_children():
        widget.destroy()


def login_screen():
    clear()
    tk.Label(root, text="HACKTRACE", font=("Arial", 28)).pack(pady=20)
    tk.Label(root, text="Enter Username", font=("Arial", 16)).pack()

    entry = tk.Entry(root, font=("Arial", 14))
    entry.pack(pady=10)

    def login():
        if entry.get().strip():
            main_menu()
        else:
            messagebox.showerror("Error", "Enter a valid username")

    tk.Button(root, text="Login", command=login, width=20, height=2).pack(pady=20)


def main_menu():
    clear()
    tk.Label(root, text="Main Menu", font=("Arial", 26)).pack(pady=20)
    tk.Button(
        root,
        text="Start Networking Basics",
        width=30,
        height=2,
        command=network_theory,
    ).pack(pady=15)


def network_theory():
    clear()
    theory = """
NETWORKING BASICS

• IP Address – Unique identifier of a device.
• Router – Connects multiple networks.
• DNS – Converts domain into IP address.
• OSI Model – 7-layer networking model.
• ifconfig/ip – Network configuration tools.
"""
    tk.Label(root, text="Networking Basics", font=("Arial", 22)).pack(pady=10)
    tk.Label(root, text=theory, font=("Arial", 14), justify="left").pack(pady=10)
    tk.Button(root, text="Start Quiz", command=start_quiz, width=20, height=2).pack(pady=20)


def start_quiz():
    clear()
    index = {"i": 0}
    score = {"value": 0}

    question_label = tk.Label(root, text="", font=("Arial", 16), wraplength=600)
    question_label.pack(pady=20)
    answer_entry = tk.Entry(root, font=("Arial", 14))
    answer_entry.pack(pady=10)
    result_label = tk.Label(root, text="", font=("Arial", 14))
    result_label.pack(pady=10)
    submit_button = tk.Button(root, text="Submit")
    submit_button.pack(pady=20)

    def ask_question():
        if index["i"] < len(questions):
            question, _ = questions[index["i"]]
            question_label.config(text=f"Q{index['i'] + 1}: {question}")
            answer_entry.delete(0, tk.END)
            answer_entry.focus_set()
            submit_button.config(state=tk.NORMAL)
        else:
            finish_quiz()

    def check_answer():
        if index["i"] >= len(questions):
            return

        submit_button.config(state=tk.DISABLED)
        answer = answer_entry.get().strip()
        script = QUIZ_DIR / questions[index["i"]][1]

        try:
            output = run_bash_script(script, answer)
        except RuntimeError as exc:
            messagebox.showerror("Quiz Error", str(exc))
            submit_button.config(state=tk.NORMAL)
            return

        if output == "Correct":
            score["value"] += 20
            result_label.config(text="Correct ✓", fg="green")
        else:
            result_label.config(text="Incorrect ✗", fg="red")

        index["i"] += 1
        root.after(1200, ask_question)

    def finish_quiz():
        if score["value"] >= 60:
            basic_networking_completed_page(score["value"])
        else:
            messagebox.showerror(
                "Quiz Failed",
                f"Score: {score['value']}\nYou need 60+ to pass.",
            )
            main_menu()

    submit_button.config(command=check_answer)
    ask_question()


def basic_networking_completed_page(score):
    clear()
    tk.Label(
        root,
        text="🎉 BASIC NETWORKING COMPLETED 🎉",
        font=("Arial", 22),
        fg="green",
    ).pack(pady=20)
    tk.Label(
        root,
        text=f"You scored {score}/100\n\nYou are now ready for the CTF Challenge!",
        font=("Arial", 16),
    ).pack(pady=20)
    tk.Button(
        root, text="Start CTF Challenge", width=25, height=2, command=start_ctf
    ).pack(pady=20)
    tk.Button(root, text="Back to Menu", width=20, command=main_menu).pack(pady=10)


def start_ctf():
    clear()
    tk.Label(root, text="CTF Challenge 1", font=("Arial", 22)).pack(pady=20)
    tk.Label(root, text="Enter the flag:", font=("Arial", 16)).pack()
    entry = tk.Entry(root, font=("Arial", 14))
    entry.pack(pady=10)
    result_label = tk.Label(root, text="", font=("Arial", 14))
    result_label.pack(pady=10)

    def check_flag():
        flag = entry.get().strip()
        script = CTF_DIR / "challenge1.sh"
        try:
            output = run_bash_script(script, flag)
        except RuntimeError as exc:
            messagebox.showerror("CTF Error", str(exc))
            return

        if output == "Correct":
            messagebox.showinfo("Congratulations!", "🎉 You captured the flag!")
            main_menu()
        else:
            result_label.config(text="Wrong flag! Try again.", fg="red")

    tk.Button(root, text="Submit Flag", command=check_flag, width=20, height=2).pack(pady=20)


login_screen()
root.mainloop()
