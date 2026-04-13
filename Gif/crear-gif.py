import imageio.v3 as iio
Oddy=["oddy1.png","oddy2.png","oddy3.png"]
imagenes=[]
for oddy in Oddy:
    imagenes.append(iio.imread(oddy))   
iio.imwrite("oddy.gif",imagenes,duration=500,loop=0)
    