import tkinter as tk
import json
import threading
import time
from datetime import datetime, timedelta
import requests
import subprocess
import os
# import winsound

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


data = {
    "0": {
        "channel_id": "1120747716675379270",
        "execution_time": "15:59:58",
        "slot_time": "20:00:00"
    },
    "1": {
        "channel_id": "871660033346273310",
        "execution_time": "16:00:58",
        "slot_time": "20:10:00"
    },
    "2": {
        "channel_id": "1120747891556892783",
        "execution_time": "16:01:58",
        "slot_time": "20:20:00"
    },
    "3": {
        "channel_id": "931014584398151680",
        "execution_time": "16:02:58",
        "slot_time": "20:30:00"
    },
    "4": {
        "channel_id": "979602165213560852",
        "execution_time": "16:03:58",
        "slot_time": "20:40:00"
    },
    "5": {
        "channel_id": "1099611138255245362",
        "execution_time": "16:04:58",
        "slot_time": "20:50:00"
    },
    "6": {
        "channel_id": "1120747950310703185",
        "execution_time": "16:05:58",
        "slot_time": "21:00:00"
    },
    "7": {
        "channel_id": "871660106738192395",
        "execution_time": "16:06:58",
        "slot_time": "21:10:00"
    },
    "8": {
        "channel_id": "1120748006921207919",
        "execution_time": "16:07:58",
        "slot_time": "21:20:00"
    },
    "9": {
        "channel_id": "931014658691850312",
        "execution_time": "16:08:58",
        "slot_time": "21:30:00"
    },
    "10": {
        "channel_id": "936436671547838464",
        "execution_time": "16:09:58",
        "slot_time": "21:40:00"
    },
    "11": {
        "channel_id": "1099608890028597318",
        "execution_time": "16:10:58",
        "slot_time": "21:50:00"
    },
    "12": {
        "channel_id": "1120748075586179123",
        "execution_time": "16:11:58",
        "slot_time": "22:00:00"
    },
    "13": {
        "channel_id": "871661544109408287",
        "execution_time": "16:12:58",
        "slot_time": "22:10:00"
    },
    "14": {
        "channel_id": "1120748170159329421",
        "execution_time": "16:13:58",
        "slot_time": "22:20:00"
    },
    "15": {
        "channel_id": "931014715075870830",
        "execution_time": "16:14:58",
        "slot_time": "22:30:00"
    },
    "16": {
        "channel_id": "936436721007083630",
        "execution_time": "16:15:58",
        "slot_time": "22:40:00"
    },
    "17": {
        "channel_id": "1099608995620196372",
        "execution_time": "16:16:58",
        "slot_time": "22:50:00"
    },
    "18": {
        "channel_id": "1120748242733367316",
        "execution_time": "16:17:58",
        "slot_time": "23:00:00"
    },
    "19": {
        "channel_id": "926299147991146637",
        "execution_time": "16:18:58",
        "slot_time": "23:10:00"
    },
    "20": {
        "channel_id": "1120748302305067048",
        "execution_time": "16:19:58",
        "slot_time": "23:20:00"
    },
    "21": {
        "channel_id": "931014770394533919",
        "execution_time": "16:20:58",
        "slot_time": "23:30:00"
    },
    "22": {
        "channel_id": "987204034920341514",
        "execution_time": "16:21:58",
        "slot_time": "23:40:00"
    },
    "23": {
        "channel_id": "1099611246963200020",
        "execution_time": "16:22:58",
        "slot_time": "23:50:00"
    },
    "24": {
        "channel_id": "1120748435658772693",
        "execution_time": "16:23:58",
        "slot_time": "00:00:00"
    },
    "25": {
        "channel_id": "935386195192606760",
        "execution_time": "16:24:58",
        "slot_time": "00:10:00"
    },
    "26": {
        "channel_id": "1120748506810962060",
        "execution_time": "16:25:58",
        "slot_time": "00:20:00"
    },
    "27": {
        "channel_id": "970903197411577887",
        "execution_time": "16:26:58",
        "slot_time": "00:30:00"
    },
    "28": {
        "channel_id": "1099611366488289320",
        "execution_time": "16:27:58",
        "slot_time": "00:40:00"
    },
    "29": {
        "channel_id": "1128513565821780008",
        "execution_time": "16:28:58",
        "slot_time": "00:50:00"
    },
    "30": {
        "channel_id": "1128514391516651611",
        "execution_time": "16:29:58",
        "slot_time": "01:00:00"
    }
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


def sendMessage(channel_id, token):
    headers["authorization"] = token
    url = url = "https://discord.com/api/v9/channels/"+channel_id+"/messages"
    response = requests.request("POST", url, headers=headers, data=payload)
    print("*******************************************************************")
    print(response.text)
    print("*******************************************************************")
    root.update_idletasks()  # Update the tkinter GUI to show the log in real-time
    if response.status_code == 200:
        log_text.insert(
            tk.END, f"Msg Posted at: {time.strftime('%H:%M:%S')}\n")
        log_text.see(tk.END)  # Scrolls the log text to show the latest update
        root.update_idletasks()
        return True
    return False


def sendTestMessage(channel_id, token):
    headers["authorization"] = token
    url = url = "https://discord.com/api/v9/channels/"+channel_id+"/messages"
    response = requests.request("POST", url, headers=headers, data=testPayload)
    root.update_idletasks()  # Update the tkinter GUI to show the log in real-time
    if response.status_code == 200:
        return True
    return False


def slotBooking(selectedSlots, token):

    index = 0

    while True:
        current_time = time.strftime("%H:%M:%S")
        target_time = data[str(index)]["execution_time"]
        next_target_time = (datetime.strptime(
            target_time, "%H:%M:%S") + timedelta(minutes=1)).strftime("%H:%M:%S")

        if selectedSlots[index]:
            
            log_text.insert(
                tk.END, f"{current_time} : Trying To Book Slot for {data[str(index)]['slot_time']}. Please Wait...\n")
            # Scrolls the log text to show the latest update
            log_text.see(tk.END)
            root.update_idletasks()
            
            if current_time >= target_time and current_time <= next_target_time:
                if sendMessage(data[str(index)]["channel_id"], token):
                    log_text.insert(
                        tk.END, f"Booked for : {data[str(index)]['slot_time']}\n")
                    # Scrolls the log text to show the latest update
                    log_text.see(tk.END)
                    root.update_idletasks()
                    speak(f"Booked Slot for {data[str(index)]['slot_time']}")
                    index += 1
            elif current_time > next_target_time:
                log_text.insert(tk.END, "Time Overpassed!!!!!!!\n")
                # Scrolls the log text to show the latest update
                log_text.see(tk.END)
                root.update_idletasks()  # Update the tkinter GUI to show the log in real-time
                index += 1
                log_text.insert(
                    tk.END, "Trying To Book Slot... Please Wait....\n")
                # Scrolls the log text to show the latest update
                log_text.see(tk.END)
                root.update_idletasks()
        else:
            index += 1
            log_text.insert(tk.END, "Trying To Book Slot... Please Wait....\n")
            # Scrolls the log text to show the latest update
            log_text.see(tk.END)
            root.update_idletasks()

        if index == len(selectedSlots):
            speak("Slot Booking Complete")
            log_text.insert(tk.END, "Slot Booking Completed\n")
            # Scrolls the log text to show the latest update
            log_text.see(tk.END)
            root.update_idletasks()
            break

        time.sleep(0.3)


def testLogin(token):
    if sendTestMessage("1118099267421212732", token):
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
            speak("Slot Booking Started")
            log_text.insert(tk.END, "Slot Booking Started\n")
            # Scrolls the log text to show the latest update
            log_text.see(tk.END)
            root.update_idletasks()
            t = threading.Thread(target=slotBooking, args=(
                [slot8pm.get(), slot8_10pm.get(), slot8_20pm.get(), slot8_30pm.get(),
                 slot8_40pm.get(), slot8_50pm.get(), slot9pm.get(), slot9_10pm.get(),
                 slot9_20pm.get(), slot9_30pm.get(), slot9_40pm.get(), slot9_50pm.get(),
                 slot10pm.get(), slot10_10pm.get(), slot10_20pm.get(
                ), slot10_30pm.get(), slot10_40pm.get(), slot10_50pm.get(),
                    slot11pm.get(), slot11_10pm.get(),
                    slot11_20pm.get(), slot11_30pm.get(), slot11_40pm.get(), slot11_50pm.get(),
                    slot12am.get(), slot12_10am.get(),
                    slot12_20am.get(), slot12_30am.get(), slot12_40am.get(), slot12_50am.get(), slot1am.get()], token,))
            t.start()
        else:
            print("Login Failed. Please Update the token...")
            log_text.insert(
                tk.END, "Login Failed. Please Update the token...\n")
            # Scrolls the log text to show the latest update
            log_text.see(tk.END)
            root.update_idletasks()
            speak("Login Failed. Please Update the token...")
    save_token(token)


def exit_button_clicked():
    root.quit()


def speak(text):
    if os.name == "posix":
        subprocess.call(["say", text])
    elif os.name == "nt":
        # winsound.Beep("440","1000")
        pass
    else:
        os.system(f'spd-say {text}')


if __name__ == "__main__":
    root = tk.Tk()
    root.title("T3 Slot Booking")

    # Heading
    heading_label = tk.Label(root, text="T3 Slot Booking", font=("Arial", 16))
    heading_label.pack(pady=10)

    frame = tk.Frame(root)
    frame.pack(padx=10, pady=10)

    # Token Entry
    token_label = tk.Label(frame, text="Enter Token:")
    token_label.pack(side=tk.LEFT)
    token_value = load_token()
    token_entry = tk.Entry(frame, width=100)
    token_entry.insert(tk.END, token_value)  # Autofill the last entered token
    token_entry.pack(side=tk.LEFT)

    # Checkboxes
    timeslot_label = tk.Label(root, text="Select Time Slots:")
    timeslot_label.pack()
    slot8pm = tk.BooleanVar()
    slot8_10pm = tk.BooleanVar()
    slot8_20pm = tk.BooleanVar()
    slot8_30pm = tk.BooleanVar()
    slot8_40pm = tk.BooleanVar()
    slot8_50pm = tk.BooleanVar()
    slot9pm = tk.BooleanVar()
    slot9_10pm = tk.BooleanVar()
    slot9_20pm = tk.BooleanVar()
    slot9_30pm = tk.BooleanVar()
    slot9_40pm = tk.BooleanVar()
    slot9_50pm = tk.BooleanVar()
    slot10pm = tk.BooleanVar()
    slot10_10pm = tk.BooleanVar()
    slot10_20pm = tk.BooleanVar()
    slot10_30pm = tk.BooleanVar()
    slot10_40pm = tk.BooleanVar()
    slot10_50pm = tk.BooleanVar()
    slot11pm = tk.BooleanVar()
    slot11_10pm = tk.BooleanVar()
    slot11_20pm = tk.BooleanVar()
    slot11_30pm = tk.BooleanVar()
    slot11_40pm = tk.BooleanVar()
    slot11_50pm = tk.BooleanVar()
    slot12am = tk.BooleanVar()
    slot12_10am = tk.BooleanVar()
    slot12_20am = tk.BooleanVar()
    slot12_30am = tk.BooleanVar()
    slot12_40am = tk.BooleanVar()
    slot12_50am = tk.BooleanVar()
    slot1am = tk.BooleanVar()

    frame = tk.Frame(root)
    frame.pack(padx=10, pady=10)

    checkbox8pm = tk.Checkbutton(
        frame, text="08:00 PM Slot - Erangel", variable=slot8pm)
    checkbox8_10pm = tk.Checkbutton(
        frame, text="08:10 PM Slot - Erangel", variable=slot8_10pm)
    checkbox8_20pm = tk.Checkbutton(
        frame, text="08:20 PM Slot - Erangel", variable=slot8_20pm)
    checkbox8_30pm = tk.Checkbutton(
        frame, text="08:30 PM Slot - Miramar", variable=slot8_30pm)
    checkbox8_40pm = tk.Checkbutton(
        frame, text="08:40 PM Slot - Erangel", variable=slot8_40pm)
    checkbox8_50pm = tk.Checkbutton(
        frame, text="08:50 PM Slot - Miramar", variable=slot8_50pm)
    checkbox9pm = tk.Checkbutton(
        frame, text="09:00 PM Slot - Erangel", variable=slot9pm)
    checkbox9_10pm = tk.Checkbutton(
        frame, text="09:10 PM Slot - Erangel", variable=slot9_10pm)
    checkbox9_20pm = tk.Checkbutton(
        frame, text="09:20 PM Slot - Erangel", variable=slot9_20pm)
    checkbox9_30pm = tk.Checkbutton(
        frame, text="09:30 PM Slot - Miramar", variable=slot9_30pm)
    checkbox9_40pm = tk.Checkbutton(
        frame, text="09:40 PM Slot - Erangel", variable=slot9_40pm)
    checkbox9_50pm = tk.Checkbutton(
        frame, text="09:50 PM Slot - Miramar", variable=slot9_50pm)
    checkbox10pm = tk.Checkbutton(
        frame, text="10:00 PM Slot - Erangel", variable=slot10pm)
    checkbox10_10pm = tk.Checkbutton(
        frame, text="10:10 PM Slot - Erangel", variable=slot10_10pm)
    checkbox10_20pm = tk.Checkbutton(
        frame, text="10:20 PM Slot - Erangel", variable=slot10_20pm)
    checkbox10_30pm = tk.Checkbutton(
        frame, text="10:30 PM Slot - Miramar", variable=slot10_30pm)
    checkbox10_40pm = tk.Checkbutton(
        frame, text="10:40 PM Slot - Erangel", variable=slot10_40pm)
    checkbox10_50pm = tk.Checkbutton(
        frame, text="10:50 PM Slot - Miramar", variable=slot10_50pm)
    checkbox11pm = tk.Checkbutton(
        frame, text="11:00 PM Slot - Erangel", variable=slot11pm)
    checkbox11_10pm = tk.Checkbutton(
        frame, text="11:10 PM Slot - Erangel", variable=slot11_10pm)
    checkbox11_20pm = tk.Checkbutton(
        frame, text="11:20 PM Slot - Erangel", variable=slot11_20pm)
    checkbox11_30pm = tk.Checkbutton(
        frame, text="11:30 PM Slot - Miramar", variable=slot11_30pm)
    checkbox11_40pm = tk.Checkbutton(
        frame, text="11:40 PM Slot - Erangel", variable=slot11_40pm)
    checkbox11_50pm = tk.Checkbutton(
        frame, text="11:50 PM Slot - Miramar", variable=slot11_50pm)
    checkbox12am = tk.Checkbutton(
        frame, text="12:00 AM Slot - Erangel", variable=slot12am)
    checkbox12_10am = tk.Checkbutton(
        frame, text="12:10 AM Slot - Erangel", variable=slot12_10am)
    checkbox12_20am = tk.Checkbutton(
        frame, text="12:20 AM Slot - Erangel", variable=slot12_20am)
    checkbox12_30am = tk.Checkbutton(
        frame, text="12:30 AM Slot - Miramar", variable=slot12_30am)
    checkbox12_40am = tk.Checkbutton(
        frame, text="12:40 AM Slot - Erangel", variable=slot12_40am)
    checkbox12_50am = tk.Checkbutton(
        frame, text="12:50 AM Slot - Miramar", variable=slot12_50am)
    checkbox1am = tk.Checkbutton(
        frame, text="01:00 AM Slot - Erangel", variable=slot1am)

    checkbox8pm.grid(row=0, column=0, sticky='w')
    checkbox8_10pm.grid(row=0, column=1, sticky='w')
    checkbox8_20pm.grid(row=0, column=2, sticky='w')
    checkbox8_30pm.grid(row=0, column=3, sticky='w')
    checkbox8_40pm.grid(row=0, column=4, sticky='w')
    checkbox8_50pm.grid(row=0, column=5, sticky='w')
    checkbox9pm.grid(row=1, column=0, sticky='w')
    checkbox9_10pm.grid(row=1, column=1, sticky='w')
    checkbox9_20pm.grid(row=1, column=2, sticky='w')
    checkbox9_30pm.grid(row=1, column=3, sticky='w')
    checkbox9_40pm.grid(row=1, column=4, sticky='w')
    checkbox9_50pm.grid(row=1, column=5, sticky='w')
    checkbox10pm.grid(row=2, column=0, sticky='w')
    checkbox10_10pm.grid(row=2, column=1, sticky='w')
    checkbox10_20pm.grid(row=2, column=2, sticky='w')
    checkbox10_30pm.grid(row=2, column=3, sticky='w')
    checkbox10_40pm.grid(row=2, column=4, sticky='w')
    checkbox10_50pm.grid(row=2, column=5, sticky='w')
    checkbox11pm.grid(row=3, column=0, sticky='w')
    checkbox11_10pm.grid(row=3, column=1, sticky='w')
    checkbox11_20pm.grid(row=3, column=2, sticky='w')
    checkbox11_30pm.grid(row=3, column=3, sticky='w')
    checkbox11_40pm.grid(row=3, column=4, sticky='w')
    checkbox11_50pm.grid(row=3, column=5, sticky='w')
    checkbox12am.grid(row=4, column=0, sticky='w')
    checkbox12_10am.grid(row=4, column=1, sticky='w')
    checkbox12_20am.grid(row=4, column=2, sticky='w')
    checkbox12_30am.grid(row=4, column=3, sticky='w')
    checkbox12_40am.grid(row=4, column=4, sticky='w')
    checkbox12_50am.grid(row=4, column=5, sticky='w')
    checkbox1am.grid(row=5, column=0, sticky='w')

    # Run Button
    run_button = tk.Button(root, text="Book Slot", command=run_button_clicked)
    run_button.pack(pady=10)

    # Exit Button
    exit_button = tk.Button(root, text="Exit", command=exit_button_clicked)
    exit_button.pack()

    # Log Area
    log_text = tk.Text(root, height=10, width=100)
    log_text.pack(padx=10, pady=10)
    root.mainloop()
