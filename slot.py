import tkinter as tk
import json
import threading
import time
import requests
import subprocess
import os

TOKEN_FILE = "token.txt"

def save_token(token):
    with open(TOKEN_FILE, "w") as file:
        file.write(token)

def load_token():
    try:
        with open(TOKEN_FILE, "r") as file:
            return file.read().strip()
    except FileNotFoundError:
        return ""

channel_urls = {
    "test": "1118099267421212732",
    "0": "1120748075586179123",
    "1": "1120748242733367316",
    "2": "1120748435658772693",
    "3": "1128514391516651611"
}

payload = json.dumps({
    "mobile_network_type": "unknown",
    "content": "TEAM NAME - Team NS\n\nIGN- NS彡Negi\nID - 5118720160\nDISCORD TAG- <@518717935351627817> \n\nIGN - NS彡RAWAT\nID - 5142138048\nDISCORD TAG - <@683524169731670067> \n\nIGN - botlikeDEEPZI\nID - 55525406801\nDISCORD TAG- <@758947828696875030> \n\nIGN - NSツACE\nID - 55630052510\nDISCORD TAG - <@686253133818626110> \n\n(OPTIONALS)\nIGN - atankwadiboss\nID - 570448226\nDISCORD TAG -\n\nIGN - NS彡LUV\nID - 583882197\nDISCORD TAG -",
    "tts": False,
    "flags": 0
})

testPayload = json.dumps({
    "mobile_network_type": "unknown",
    "content": "Booking Slots for Today!!",
    "tts": False,
    "flags": 0
})

headers = {
    'Cookie': '__dcfduid=71a5e270e21911eda7d527c35b533d1e; __sdcfduid=71a5e271e21911eda7d527c35b533d1eee1da1e23a275b8013c901c63bcaee7367cf44d366b133dafd9cadeee693dfa7; __cfruid=84f26683734a341bbf2183fe0872e1537c9142c2-1695244587; cf_clearance=u8dspIx6OXzjipIMSj1B_FVuZXGTsI3SMYf72PQY_sE-1695244592-0-1-7ab1e94a.8d7dd66c.2e092a70-0.2.1695244592; __cfruid=66fce3e8dbb31112285712e12fdce56b093da831-1695246154; __dcfduid=9e7dd8a657fe11eea37d0e3f2b1973ab; __sdcfduid=9e7dd8a657fe11eea37d0e3f2b1973abc74593cdc688e1f3eef563de743b29f38ba8ff6f4c18815c9c2157621ae95dd0',
    'authorization': '',
    'Content-Type': 'application/json'
}


def sendMessage(channel_id,token):
    headers["authorization"] = token
    url = url = "https://discord.com/api/v9/channels/"+channel_id+"/messages"
    response = requests.request("POST", url, headers=headers, data=payload)
    print("*******************************************************************")
    print(response.text)
    print("*******************************************************************")
    root.update_idletasks()  # Update the tkinter GUI to show the log in real-time
    if response.status_code == 200:
        log_text.insert(tk.END, f"Msg Posted at: {time.strftime('%H:%M:%S')}\n")
        log_text.see(tk.END)  # Scrolls the log text to show the latest update
        root.update_idletasks()
        return True
    return False

def sendTestMessage(channel_id,token):
    headers["authorization"] = token
    url = url = "https://discord.com/api/v9/channels/"+channel_id+"/messages"
    response = requests.request("POST", url, headers=headers, data=testPayload)
    root.update_idletasks()  # Update the tkinter GUI to show the log in real-time
    if response.status_code == 200:
        return True
    return False


def slotBooking(selectedSlots,token):
    execution_times = ["16:11:58", "16:17:58",
                       "16:23:58", "16:29:58", "16:32:58"]
    slot_timings = ["10:00 PM", "11:00 PM",
                       "12:00 AM", "01:00 AM"]
    index = 0
    
    while True:
        current_time = time.strftime("%H:%M:%S")
        target_time = execution_times[index]
        next_target_time = execution_times[index+1]

        if selectedSlots[index]:
            log_text.insert(tk.END, f"Trying To Book Slot {index+1}... Please Wait....\n")
            # Scrolls the log text to show the latest update
            log_text.see(tk.END)
            root.update_idletasks()
            if current_time >= target_time and current_time <= next_target_time:
                if sendMessage(channel_urls.get(str(index)),token):
                    log_text.insert(tk.END, f"Booked for : {slot_timings[index]}\n")
                    # Scrolls the log text to show the latest update
                    log_text.see(tk.END)
                    root.update_idletasks()
                    speak(f"Booked Slot for {slot_timings[index]}")
                    index += 1
            elif current_time > next_target_time:
                log_text.insert(tk.END, "Time Overpassed!!!!!!!\n")
                # Scrolls the log text to show the latest update
                log_text.see(tk.END)
                root.update_idletasks()  # Update the tkinter GUI to show the log in real-time
                index += 1
                log_text.insert(tk.END, "Trying To Book Slot... Please Wait....\n")
                # Scrolls the log text to show the latest update
                log_text.see(tk.END)
                root.update_idletasks()
        else:
            index += 1
            log_text.insert(tk.END, "Trying To Book Slot... Please Wait....\n")
            # Scrolls the log text to show the latest update
            log_text.see(tk.END)
            root.update_idletasks()

        if index == 4:
            log_text.insert(tk.END, "Slot Booking Completed\n")
            # Scrolls the log text to show the latest update
            log_text.see(tk.END)
            root.update_idletasks()
            break

        time.sleep(1)

def testLogin(token):
    if sendTestMessage(channel_urls.get("test"),token):
        log_text.insert(tk.END, "Login Validated\n")
        log_text.see(tk.END)
        return True
    return False


def run_button_clicked():
    # First test and then start
    log_text.delete(1.0, tk.END)  # Clear the log area
    token = token_entry.get()
    
    if not token:
        log_text.insert(tk.END, "Please enter a token value.\n")
        speak("Please enter a token value.")
        log_text.see(tk.END)
        return
    else:
        if testLogin(token):
            log_text.insert(tk.END, "Slot Booking Started\n")
            log_text.see(tk.END)  # Scrolls the log text to show the latest update
            root.update_idletasks()
            t = threading.Thread(target=slotBooking, args=(
                [var0.get(), var1.get(), var2.get(), var3.get()],token,))
            t.start()
        else:
            print("Login Failed. Please Update the token...")
            log_text.insert(tk.END, "Login Failed. Please Update the token...\n")
            # Scrolls the log text to show the latest update
            log_text.see(tk.END)
            root.update_idletasks()
            speak("Login Failed. Please Update the token...")
    save_token(token)

def exit_button_clicked():
    root.quit()

def speak(text):
    if os.name == "posix":
        subprocess.call(["say",text])

if __name__ == "__main__":
    root = tk.Tk()
    root.title("T3 Slot Booking")

    # Heading
    heading_label = tk.Label(root, text="T3 Slot Booking", font=("Arial", 16))
    heading_label.pack(pady=10)

    # Token Entry
    token_label = tk.Label(root, text="Enter Token:")
    token_label.pack()
    token_value = load_token()
    token_entry = tk.Entry(root)
    token_entry.insert(tk.END, token_value)  # Autofill the last entered token
    token_entry.pack()

    # Checkboxes
    timeslot_label = tk.Label(root, text="Select Time Slots:")
    timeslot_label.pack()
    var0 = tk.BooleanVar()
    var1 = tk.BooleanVar()
    var2 = tk.BooleanVar()
    var3 = tk.BooleanVar()

    checkbox0 = tk.Checkbutton(root, text="10:00 PM Slot - Erangel", variable=var0)
    checkbox1 = tk.Checkbutton(root, text="11:00 PM Slot - Erangel", variable=var1)
    checkbox2 = tk.Checkbutton(root, text="12:00 AM Slot - Erangel", variable=var2)
    checkbox3 = tk.Checkbutton(root, text="01:00 AM Slot - Erangel", variable=var3)

    checkbox0.pack()
    checkbox1.pack()
    checkbox2.pack()
    checkbox3.pack()

    # Run Button
    run_button = tk.Button(root, text="Run", command=run_button_clicked)
    run_button.pack(pady=10)

    # Exit Button
    exit_button = tk.Button(root, text="Exit", command=exit_button_clicked)
    exit_button.pack()

    # Log Area
    log_text = tk.Text(root, height=10, width=40)
    log_text.pack(padx=10, pady=10)
    root.mainloop()
