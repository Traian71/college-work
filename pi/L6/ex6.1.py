import numpy as np
import cv2
import matplotlib.pyplot as plt
from skimage import io,color
from scipy import signal

def creeaza_semnal(h, w, list):
    
    #PARAMETERS: dim img,lista de componente spectrale(a,b)
    #RETURN: imaginea creata(sin(a,b))
    
    #initializare cu zerouri
    img=np.zeros([h,w])
    
    #creez imaginea hxw
    for i in range(h):
        for j in range(w):
            
            img[i,j]=np.sin(2*np.pi*(list[0]*i + list[1]))
            
            
    return img

def variaza_param_semnal(h, w, list):  
    
    #PARAMETERS: dim img,lista de componente spectrale(a,b)
    #RETURN: nu are return vreau sa vad doar ploturile cu spectrul pt toate cazurile
    
    #pentru fiecare pereche a,b vreau sa creez imaginea
    for i in range(len(list)):
        
        #creez imaginea pentru perechea curenta a,b
        img=creeaza_semnal(h, w, list[i])
        #calculez DFT si fac shiftarea care centru
        f = np.fft.fft2(img)
        fshift = np.fft.fftshift(f)
        
        #calculez magnitudinea spectrului pt DFT
        #adun un 0.00001 sa nu cumva sa am coeficienti nuli pt care log imi da -inf
        magnitude_spectrum = 20*np.log(np.abs(fshift)+0.00001)
        
        #plotez imaginea creata si spectrul aferent
        plt.figure(),plt.imshow(img ,cmap='gray')
        plt.figure(),plt.imshow(magnitude_spectrum ,cmap='gray')
        
def img_de_test(h,w,r):
    
    #PARAMETERS: dim img,raza
    #RETURN: nu are return vreau sa vad doar ploturile cu spectrul pt toate cazurile
    
    #vreau sa creez cate un patratel alb in centrul imaginii pt fiecare raza
    for raza in r:
        
        #init img cu zerouri
        img_test=np.zeros((h, w))
        #fac un slice in jurul centrului folosindu-ma de raza data ca parametru
        #inlocuiesc zona cu 1 sa am un patrat alb
        img_test[h//2 - raza : h//2 + raza,
                 w//2 - raza : h//2 + raza]=1
        
        #DFT+DFT shiftat+magnitudine
        f = np.fft.fft2(img_test)
        fshift = np.fft.fftshift(f)
        magnitude_spectrum = 20*np.log(np.abs(fshift)+0.00001)
        
        #plotez imaginea cu fiecare patratel si spectrul
        plt.figure(),plt.imshow(img_test ,cmap='gray')
        plt.figure(),plt.imshow(magnitude_spectrum ,cmap='gray')
    
       
h,w=128,128

#pun in lista cate un tuplu sau lista pentru fiecare pereche (a,b)
#deci o sa am o lista de tupluri sau o lista de liste
list=[(0, 4/128), (0, 8/128), (0,16/128), (4/128, 0), (8/128, 0), (16/128, 0), (4/128, 8/128), (8/128, 4/128), (16/128, 32/128)]
r=[0,5,10,30,50]

#apeleaza functiile prin care putem vizualiza spectrele
variaza_param_semnal(h, w, list)
img_de_test(h, w, r)