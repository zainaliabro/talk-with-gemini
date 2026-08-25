
import tkinter as tk
import google.generativeai as genai
# import pyttsx3
import subprocess


# =========================
# Gemini API
# =========================

genai.configure(api_key="dont copy my gemini key, create your own gemini key")

model = genai.GenerativeModel("gemini-3.6-flash")


# =========================
# Text to Speech
# =========================

# engine = pyttsx3.init()

# engine.setProperty("rate", 150)
# engine.setProperty("volume", 1.0)


# =========================
# Main Window
# =========================

root = tk.Tk()

root.title("Translator")
root.geometry("750x650")
root.configure(bg="#F1F5F9")


# =========================
# Main Chat Box
# =========================

chat_box = tk.Frame(
    root,
    bg="#FFFFFF",
    bd=0,
    relief="flat",
    highlightthickness=1,
    highlightbackground="#D7E0EA"
)

chat_box.pack(
    padx=35,
    pady=30,
    fill="both",
    expand=True
)


# =========================
# Animated Heading
# =========================

heading = tk.Label(
    chat_box,
    text="",
    font=("Segoe UI", 28, "bold"),
    bg="#FFFFFF",
    fg="#2563EB"
)

heading.pack(pady=(28, 25))


heading_text = "Translator"
heading_index = 0


def animate_heading():

    global heading_index

    if heading_index < len(heading_text):

        heading.config(
            text=heading_text[:heading_index + 1]
        )

        heading_index += 1

        root.after(150, animate_heading)


animate_heading()


# =========================
# Urdu Input
# =========================

input_frame = tk.Frame(
    chat_box,
    bg="#F8FAFC",
    bd=0,
    highlightthickness=1,
    highlightbackground="#D9E2EC"
)

input_frame.pack(
    pady=15,
    padx=35,
    fill="x"
)


urdu_label = tk.Label(
    input_frame,
    text="Enter Urdu Text",
    font=("Segoe UI", 13, "bold"),
    bg="#F8FAFC",
    fg="#1E293B"
)

urdu_label.pack(
    side="left",
    padx=(18, 15)
)


urdu_input = tk.Entry(
    input_frame,
    font=("Segoe UI", 14),
    width=35,
    bd=0,
    relief="flat",
    bg="#F8FAFC",
    fg="#1E293B",
    insertbackground="#2563EB"
)

urdu_input.pack(
    side="left",
    ipady=9
)


# =========================
# Translate Function
# =========================

def translate_text():

    urdu_text = urdu_input.get().strip()

    if urdu_text == "":
        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, "Please enter Urdu text.")

    else:

        response = model.generate_content(
            "Translate the following Urdu or Roman Urdu text into English. "
            "Give ONLY the English translation. "
            "Do not give any explanation. "
            "Do not add headings. "
            "Do not use # or * symbols. "
            "Do not add quotation marks. "
            "Only return the translated English sentence:\n\n"
            + urdu_text
        )

        english_text = response.text.strip()

        english_text = english_text.replace("#", "")
        english_text = english_text.replace("*", "")
        english_text = english_text.replace('"', "")

        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, english_text)


# =========================
# Translate Button
# =========================

translate_button = tk.Button(
    chat_box,
    text="Translate",
    font=("Segoe UI", 13, "bold"),
    bg="#2563EB",
    fg="white",
    activebackground="#1D4ED8",
    activeforeground="white",
    width=15,
    cursor="hand2",
    bd=0,
    relief="flat",
    padx=5,
    pady=8,
    command=translate_text
)

translate_button.pack(
    anchor="e",
    padx=45,
    pady=12
)


# =========================
# Output Heading
# =========================

output_label = tk.Label(
    chat_box,
    text="Output",
    font=("Segoe UI", 20, "bold"),
    bg="#FFFFFF",
    fg="#0F172A"
)

output_label.pack(
    anchor="w",
    padx=40,
    pady=(18, 5)
)


convert_label = tk.Label(
    chat_box,
    text="Convert in English",
    font=("Segoe UI", 13),
    bg="#FFFFFF",
    fg="#64748B"
)

convert_label.pack(
    anchor="w",
    padx=40,
    pady=(0, 8)
)


# =========================
# Output Box
# =========================

output_box = tk.Text(
    chat_box,
    font=("Segoe UI", 14),
    height=6,
    width=55,
    bd=0,
    relief="flat",
    wrap="word",
    bg="#F8FAFC",
    fg="#1E293B",
    insertbackground="#2563EB",
    padx=15,
    pady=12,
    highlightthickness=1,
    highlightbackground="#D9E2EC"
)

output_box.pack(
    padx=40,
    pady=5,
    fill="both",
    expand=True
)


# =========================
# Voice Function
# =========================


# def speak_text():

#     english_text = output_box.get("1.0", tk.END).strip()

#     if english_text != "":

#         engine = pyttsx3.init()

#         engine.setProperty("rate", 150)
#         engine.setProperty("volume", 1.0)

#         engine.say(english_text)
#         engine.runAndWait()

#         engine.stop()

#         del engine


def speak_text():

    english_text = output_box.get("1.0", tk.END).strip()

    if english_text != "":

        english_text = english_text.replace('"', '')
        english_text = english_text.replace("'", "''")

        command = f'''
        Add-Type -AssemblyName System.Speech
        $speech = New-Object System.Speech.Synthesis.SpeechSynthesizer
        $speech.Rate = 0
        $speech.Volume = 100
        $speech.Speak("{english_text}")
        $speech.Dispose()
        '''

        subprocess.Popen(
            ["powershell", "-Command", command]
        )


# =========================
# Voice Button
# =========================

voice_button = tk.Button(
    chat_box,
    text="🔊 Voice",
    font=("Segoe UI", 12, "bold"),
    bg="#0F172A",
    fg="white",
    activebackground="#1E293B",
    activeforeground="white",
    width=12,
    cursor="hand2",
    bd=0,
    relief="flat",
    padx=5,
    pady=7,
    command=speak_text
)

voice_button.pack(
    anchor="e",
    padx=40,
    pady=15
)


# =========================
# Run Application
# =========================

root.mainloop()
