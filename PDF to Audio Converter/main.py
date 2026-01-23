import argparse
import pymupdf
from network import check_internet_connection
from gtts import gTTS
import pyttsx3
import os

def pdfToText(filePath):
    doc=pymupdf.open(filePath)
    text=""
    for page in doc:
        pagetext=page.get_text()
        text+=" "
        text+=pagetext

    return text

def main(args):
    text = pdfToText(args.file_path)
    networkstatus = check_internet_connection()
    base_name = os.path.splitext(os.path.basename(args.file_path))[0]
    output_filename = f"{base_name}_audio.mp3"
    if networkstatus:
        try:
            language="en"
            speech = gTTS(text=text, lang=language, slow=False)
            speech.save(output_filename)
            print("gTTS")
        except:
            networkstatus=False

    if networkstatus==False:
        engine = pyttsx3.init()
        engine.setProperty('rate', 150)
        engine.setProperty('volume', 0.9)
        engine.save_to_file(text, output_filename)
        engine.runAndWait()
        print("pyttsx3")

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument("--file_path",required=True)
    args=parser.parse_args()
    main(args)
