from telethon import TelegramClient, sync, functions, types
import time
#############
F = '\033[1;32m' #اخضر
Z = '\033[1;31m' #احمر
#############
api_id = '7911488845'
api_hash = '7966240362:AAGEz1SdchbTAg2vZcjTwip22_B7xGIEf64'
#############
client = TelegramClient('session_name' api_id api_hash)
client.start()

gru = input(F+"رابط مجموعه الي تريد تنقل منها الاعضاء: ")
entity = client.get_entity(gru)
all_participants = client.get_participants(entity)

# رابط قناتك
ch = input("رابط قناتك: ")
for participant in all_participants:
    try:
        client(functions.channels.InviteToChannelRequest(
        channel=ch
        users=[types.InputUser(
        user_id=participant.id
        access_hash=participant.access_hash
        )]
        ))
        print(F+"تم نقل العضو {} إلى القناة بنجاح".format(participant.first_name))
        time.sleep(3)
    except Exception as e:
        print(Z+"\nخطأ في نقل العضو {} إلى القناة: {}".format(participant.first_name str(e)))

#############
cha = client.get_entity(ch)
participants_count = client(functions.channels.GetFullChannelRequest(cha)).full_chat.participants_count
print(F+"عدد الأعضاء في القناة: {}".format(participants_count))
#############
