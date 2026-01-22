from gtts import gTTS

try :

    file_path = input("pls enter the full file path example /Users/example_user/Desktop/string.txt ")
    with open(file_path,mode = "r") as i :
        file = i.read()
        tts = gTTS(text=file, lang="tr")
        path = input("Please enter where to save your text-to-speech MP3 file.,You must write the full path"
                     "example /Users/example_user/Desktop/dubbingg.mp3")
        tts.save(path)
except :
    print("file not found")