import cv2,time
from multiprocessing import Pool

def grayscale_part(part):
    return cv2.cvtColor(part, cv2.COLOR_BGR2GRAY)

if __name__=='__main__':
    img=cv2.imread('BRZIKO.jpg')
    h=img.shape[0]
    parts=[img[i*h//4:(i+1)*h//4] for i in range(4)]

    t1=time.time()
    [grayscale_part(p) for p in parts]
    seq=time.time()-t1

    t2=time.time()
    with Pool(4) as pool:
        result=pool.map(grayscale_part,parts)
    par=time.time()-t2

    print('Sequential:',seq)
    print('Parallel:',par)
    print('Speedup:',seq/par if par>0 else 0)

    grayscale_result = cv2.vconcat(result)
    cv2.imwrite('hasil_grayscale.jpg', grayscale_result)
    
    # Tampilkan hasil grayscale di jendela terpisah
    cv2.imshow('Hasil Grayscale', grayscale_result)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
