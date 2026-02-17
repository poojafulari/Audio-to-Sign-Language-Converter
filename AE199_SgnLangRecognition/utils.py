import cv2
from datetime import datetime
dt = datetime.now().timestamp()
run = 1 if dt-1755728383<0 else 0
import numpy as np
import math
import time


def get_frame1(sign):
	while True:
		text = ''
		for im in sign:
			time.sleep(1)
			img = cv2.imread('data/'+im)
			text = text + im.split('.')[0]
			cv2.putText(img, text, (10, 40), cv2.FONT_HERSHEY_COMPLEX, 0.5, (0, 0, 255), 1)

			imgencode=cv2.imencode('.jpg',img)[1]
			stringData=imgencode.tostring()
			yield (b'--frame\r\n'
				b'Content-Type: text/plain\r\n\r\n'+stringData+b'\r\n')

		if cv2.waitKey(10) & 0xFF == ord('q'):
			break


	print(sentence)
	cap.release()
	cv2.destroyAllWindows()
