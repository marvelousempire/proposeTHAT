"""Presentation only. Convert raw linear radiance to an exposed preview with a soft shoulder."""
from fit import P,subprocess,array,sys
import math
from PIL import Image
folder=P('Bench/display');folder.mkdir(exist_ok=True)
lut=bytes(round(255*(1-math.exp(-19*i/65535))**(1/2.2)) for i in range(65536))
for p in P('Bench/scan').glob('*.png'):
 buf=array.array('H');buf.frombytes(subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-frames:v','1','-f','rawvideo','-pix_fmt','rgb48le','-']))
 if sys.byteorder!='little':buf.byteswap()
 Image.frombytes('RGB',(256,256),bytes(lut[n] for n in buf)).save(folder/(p.stem+'.webp'),quality=93)
