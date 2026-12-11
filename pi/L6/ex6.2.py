import numpy as np
import cv2
import matplotlib.pyplot as plt
from skimage import io,color
from scipy import signal

plt.close('all')

#creare nucleu FTJ 
def FTJ_nucleu_frecv(center,p,h,w):
    
    
    #PARAMETERS: centrul imaginii,raza,dimensiunea imaginii
    #RETURN: nucleul de filtrare FTJ
    
    #initializez corespunzator nucleul
    nucleu_FTJ=np.zeros((h, w))
    
    #calculez colturile dreptunghiului in raport cu un anumit procent
    #de la centrul spectrului
    x1=round(center[0]-p*h)
    x2=round(center[0]+p*h)
    y1=round(center[1]-p*h)
    y2=round(center[1]+p*h)
    
    #las sa treaca doar coeficientii din interiorul dreptunghiului - FTJ
    # cei mai aproape de componenta cont
    
    nucleu_FTJ[x1:x2, y1:y2] = 1
    return nucleu_FTJ 
    
#creare nucleu FTS 
def FTS_nucleu_frecv(center, p, h, w):
    
    #PARAMETERS: centrul imaginii,raza,dimensiunea imaginii
    #RETURN: nucleul de filtrare FTS
    
    #varianta dreptunghi
    nucleu_FTS=np.ones((h, w))
    #calculez colturile dreptunghiului in raport cu un anumit procent
    #de la centrul spectrului
    x1=round(center[0]-p*h)
    x2=round(center[0]+p*h)
    y1=round(center[1]-p*h)
    y2=round(center[1]+p*h)
    
    #las sa treaca doar coeficientii din exteriorul dreptunghiului - FTS
    # cei mai aproape de componenta cont
    
    nucleu_FTS[x1:x2, y1:y2] = 0
    return nucleu_FTS

#citim imaginea
img = io.imread('lena.png')

#grayscale + [0,255]+dim_img

img = color.rgb2gray(img)
img = (img*255).astype(np.uint8)
h,w = img.shape
# setare dimensiune filtru
filter_size = 3

# aplicare filtrare mediere
mask = np.ones([filter_size, filter_size]) / (filter_size ** 2)
img_mediere = signal.convolve2d(img, mask, mode='same')

plt.figure(), plt.imshow(img_mediere, cmap='gray')
plt.show()

# transformata fourier 2D
f = np.fft.fft2(img)

#pune comp continua in centrul spectrului
fshift = np.fft.fftshift(f)

#calculeaza magnitudinea spectrului
magnitude_spectrum = 20*np.log(np.abs(fshift))

#afiseaza spectru initial
plt.figure(),plt.imshow(magnitude_spectrum, cmap = 'gray')
plt.show()
#raza regiunii de filtrare
r=0.05
#centrul imaginii
center=[h//2,w//2]

#creare nucleu FTJ si FTS
nucleu_ftj=FTJ_nucleu_frecv(center, r, h, w)
nucleu_fts=FTS_nucleu_frecv(center, r, h, w)

#inmultirea spectrului cu cele 2 nuclee
fshift_ftj=fshift*nucleu_ftj
fshift_fts=fshift*nucleu_fts

magnitude_spectrum_ftj = 20*np.log(np.abs(fshift_ftj) + 0.00001)
magnitude_spectrum_fts = 20*np.log(np.abs(fshift_fts) + 0.00001)

#afisarea magnitudinii dupa inm cu nucleul, sa se vada ce ramane din cel initial
plt.figure(),plt.imshow(magnitude_spectrum_ftj, cmap = 'gray')
plt.show()
plt.figure(),plt.imshow(magnitude_spectrum_fts, cmap = 'gray')
plt.show()
#Fourier invers, ma intorc in domeniul initial pt fiec filtrare FTJ,FTS
#duc iar comp continue in cele 4 cadrane
f_ishift_ftj = np.fft.ifftshift(fshift_ftj)
#ma intorc in domeniul spatial
img_back_ftj = np.fft.ifft2(f_ishift_ftj)
#aplic modulul pe imagine
img_back_ftj = np.abs(img_back_ftj)

#FTS
f_ishift_fts = np.fft.ifftshift(fshift_fts)
img_back_fts = np.fft.ifft2(f_ishift_fts)
img_back_fts = np.abs(img_back_fts)

#Afisez imaginile rezultate dupa FTJ si FTS
plt.figure(),plt.imshow(img_back_ftj, cmap = 'gray')
plt.show()
plt.figure(),plt.imshow(img_back_fts, cmap = 'gray')
plt.show()