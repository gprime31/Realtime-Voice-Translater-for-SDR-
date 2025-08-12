Realtime-Voice-Translater-for-SDR++

Requires Nvidia GPU:

sudo pip3 install openai-whisper sounddevice numpy

sudo apt install ffmpeg

sudo pip3 install googletrans-py

sudo pip3 install typing_extensions

sudo pip3 install --ignore-installed openai-whisper

sudo python3 -m pip install --upgrade typing_extensions

usage:

1.	python3 voice-translate.py

2.	pick '0'

3.	sdr++ network audio 22050 samplerate UDP --> 172.27.130.118 port 7355

4.	nc -l -u -p 7355 | sox -t raw -b 16 -e signed-integer -c 1 -r 22050 - -d  <--- If SDR++ output is stereo, change -c 1 → -c 2 in sox.

5.	<img width="1912" height="1079" alt="2025-08-11_21-12" src="https://github.com/user-attachments/assets/edcf3374-823b-4108-bb59-ac9528daaef3" />

Example Vid: https://www.youtube.com/watch?v=vN5WVLoXrsQ

Requires Nvidia GPU for AI and Pulse Audio for WSL2.
