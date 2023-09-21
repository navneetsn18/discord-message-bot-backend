import requests
import json
import time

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

headers = {
  'Cookie': '__dcfduid=71a5e270e21911eda7d527c35b533d1e; __sdcfduid=71a5e271e21911eda7d527c35b533d1eee1da1e23a275b8013c901c63bcaee7367cf44d366b133dafd9cadeee693dfa7; __cfruid=84f26683734a341bbf2183fe0872e1537c9142c2-1695244587; cf_clearance=u8dspIx6OXzjipIMSj1B_FVuZXGTsI3SMYf72PQY_sE-1695244592-0-1-7ab1e94a.8d7dd66c.2e092a70-0.2.1695244592; __cfruid=66fce3e8dbb31112285712e12fdce56b093da831-1695246154; __dcfduid=9e7dd8a657fe11eea37d0e3f2b1973ab; __sdcfduid=9e7dd8a657fe11eea37d0e3f2b1973abc74593cdc688e1f3eef563de743b29f38ba8ff6f4c18815c9c2157621ae95dd0',
  'authorization': 'NzU4OTQ3ODI4Njk2ODc1MDMw.G46Ixn.RFc45T3EbeaeYyid2WJsKSPfxw6sqracsOteZw',
  'Content-Type': 'application/json'
}

def sendMessage(channel_id):
    url = url = "https://discord.com/api/v9/channels/"+channel_id+"/messages"
    response = requests.request("POST", url, headers=headers, data=payload)
    print("*******************************************************************")
    print(response.text)
    print("*******************************************************************")
    if response.status_code == 200:
        print("Msg Posted at: ", time.strftime("%H:%M:%S"))
        return True
    return False

print("App Started.....")
if __name__=="__main__":
    
    execution_times = ["16:11:50", "16:17:50", "16:23:50", "16:29:50", "16:32:50"] 
    index = 0

    while True:
        current_time = time.strftime("%H:%M:%S")
        target_time = execution_times[index]
        next_target_time = execution_times[index+1]

        if current_time >= target_time and current_time<= next_target_time:
            if sendMessage(channel_urls.get(str(index))):
                index += 1
        else:
            print("Time Overpassed!!!!!!!")
            index+=1

        if index == 4:
            break

        time.sleep(2)

print("Execution Complete.....")
