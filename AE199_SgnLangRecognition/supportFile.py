import cv2
from easyocr import Reader

def preprocess_image(image):
	gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
	# Apply noise reduction (optional)
	#gray = cv2.GaussianBlur(gray, (5, 5), 0)
	# Improve contrast (optional)
	#enhanced_contrast = cv2.equalizeHist(gray)

	# Thresholding for clear separation
	thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]

	# Possible deskewing (adjust parameters as needed)
	# cnts = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
	# cnts = cnts[0] if len(cnts) == 2 else cnts[1]
	# for c in cnts:
	#     rect = cv2.boundingRect(c)
	#     x, y, w, h = rect
	#     angle = cv2.rotatedRectangleAngles(cv2.minAreaRect(c))[0]
	#     rotated = cv2.rotate(thresh[y:y+h, x:x+w], -int(angle))

	return thresh

# Create reader instance, specifying languages if needed
reader = Reader(['en'])  # Add languages as required

def image_text():
	# Read image, preprocess, and perform OCR
	image = cv2.imread('static/img/test.jpg')
	preprocessed_image = preprocess_image(image)
	results = reader.readtext(preprocessed_image)
	#print(results)
	result = ''
	for text in results:
		print(text[1])  # Print recognized text
		result += text[1]
	return(result)
#print(image_text())