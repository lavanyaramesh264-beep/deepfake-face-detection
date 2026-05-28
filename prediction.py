from tensorflow.keras.models import load_model
import numpy as np
import cv2
# from lib_file import lib_path

class_names = {
    0: 'Fake',
    1: 'Real',
 }

model = load_model("models/DenseNet201_model.h5")


def single_pic_prediction(image_name):
    img_path = "static/" + image_name
    img = cv2.imread(img_path,0)
    gabor_1 = cv2.getGaborKernel((18, 18), 1.5, np.pi/4, 5.0, 1.5, 0, ktype=cv2.CV_32F)
    filtered_img_1 = cv2.filter2D(img, cv2.CV_8UC3, gabor_1)
    gabor_2 = cv2.getGaborKernel((18, 18), 1.5, np.pi/4, 5.0, 1.5, 0, ktype=cv2.CV_32F)
    filtered_img_2 = cv2.filter2D(filtered_img_1, cv2.CV_8UC3, gabor_2)
    out_path = "static/" + "gabor_" + image_name
    cv2.imwrite(out_path, filtered_img_2)
    img = cv2.imread(out_path,1)
    resized_img = np.array(cv2.resize(img, (128, 128)))
    images = np.ndarray((1, 128, 128, 3), dtype=np.float32)
    images[0] = np.reshape(a=resized_img, newshape=(128, 128, 3))
    np.savez(file='user_input/test', x=images)

    data = np.load('user_input/test.npz')
    img = data['x'] / 255

    results = model.predict(img)
    for i in results:
        print(i)
    single_result = results[0]

    most_likely_class_index = int(np.argmax(single_result))
    class_likelihood = single_result[most_likely_class_index]
    class_label = class_names[most_likely_class_index]
    return class_label, out_path
