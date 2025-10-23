#!/usr/bin/env python3
import os
import rospy
from std_msgs.msg import String
from gtts import gTTS
from pydub import AudioSegment
from pydub.playback import play

def text_to_speech(text):
    if not text.strip():
        rospy.logwarn("Received empty text, ignoring.")
        return
    try:
        tts = gTTS(text=text, lang='th')
        temp_mp3 = "/tmp/temp.mp3"
        output_wav = "/tmp/output.wav"
        tts.save(temp_mp3) # Save as MP3

        # Convert MP3 to WAV
        audio = AudioSegment.from_mp3(temp_mp3)
        audio.export(output_wav, format="wav")
        os.remove(temp_mp3) # Clean up

        rospy.loginfo("Audio generated successfully.")
        play_audio(output_wav)
    except Exception as e:
        rospy.logerr(f"Failed to generate audio: {e}")

def play_audio(wav_file):
    try:
        audio = AudioSegment.from_wav(wav_file)
        play(audio)
        rospy.loginfo("Playing audio...")
    except Exception as e:
        rospy.logerr(f"Failed to play audio: {e}")

def callback(msg):
    rospy.loginfo(f"Received text: {msg.data}")
    text_to_speech(msg.data)

def tts_node():
    rospy.init_node('tts', anonymous=True)
    rospy.Subscriber("word", String, callback)
    rospy.loginfo("TTS node started, waiting for messages on /word...")
    rospy.spin()

if __name__ == "__main__":
    tts_node()
