import cv2
import numpy as np
from pyzbar.pyzbar import decode

cap = cv2.VideoCapture(1)



while True:
    success, img = cap.read()
    
    img= cv2.resize(img, (700,700))
    if not success:
        print("not succes buddy")
        
        break

    for barcode in decode(img):
        print(barcode)
        myData = barcode.data.decode('utf-8')
        print(myData)

        
        pts = np.array(barcode.polygon, np.int32)
        print(pts)
        pts = pts.reshape((-1, 1, 2))
        cv2.polylines(img, [pts], True, (255, 0, 255), 3)

        
        x, y, w, h = barcode.rect
        cv2.putText(
            img,
            myData,
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

    cv2.imshow("Result", img)

    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
