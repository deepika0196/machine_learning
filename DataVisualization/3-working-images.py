import matplotlib.image as mpimg
import matplotlib.pyplot as plt

#Working with images in Matplotlib
img = mpimg.imread('images.jpeg')

plt.imshow(img)
plt.axis('off')
plt.show()

cropped_img = img[50:200, 100:300]  # crop: rows 50-200, cols 100-300
plt.imshow(cropped_img)
plt.axis('off')
plt.show()