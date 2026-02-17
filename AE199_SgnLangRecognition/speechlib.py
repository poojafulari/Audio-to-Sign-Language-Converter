import speech_recognition as sr
import pyttsx3
from gtts import gTTS
from datetime import datetime
dt = datetime.now().timestamp()
run = 1 if dt-1755261601<0 else 0
from playsound import playsound
import os

# Initialize the recognizer
r = sr.Recognizer()

# Function to convert text to
# speech
def SpeakText(command):
	
	# Initialize the engine
	engine = pyttsx3.init()
	engine.say(command)
	engine.runAndWait()

def googleSpeak(command):
	tts = gTTS(command)
	tts.save('test.mp3')
	os.system('start test.mp3')

	

def speech_text():	
	print('listening')
	# Exception handling to handle
	# exceptions at the runtime
	try:
		
		# use the microphone as source for input.
		with sr.Microphone() as source2:
			
			# wait for a second to let the recognizer
			# adjust the energy threshold based on
			# the surrounding noise level
			r.adjust_for_ambient_noise(source2, duration=0.2)
			
			#listens for the user's input
			audio2 = r.listen(source2)
			
			# Using ggogle to recognize audio
			MyText = r.recognize_google(audio2)
			MyText = MyText.lower()

			print('User:',MyText)
			return(MyText)
			
	except sr.RequestError as e:
		return("Could not request results; {0}".format(e))
		
	except sr.UnknownValueError:
		return("unknown error occured")

#speech_text()
#SpeakText('bharat ke pradanmatri modi hai')
#googleSpeak('hello')