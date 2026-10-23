# Normalized Cross-Correlation Script
** For use with showmap PGM images **
### By TC
For usage see [Normalized Cross-Correlation](Normalized-Cross-Correlation)

```

Header='''
'''







import re
import sys
import numpy as np
from struct import unpack
from scipy.ndimage import convolve
from scipy.fftpack import fftn, ifftn
from matplotlib import pyplot as plt

version = '1.5A.2'

opt = sys.argv
out = 'false'

if len(opt) == 1:
    print('You forgot to specify the files to compare!')
    im1,im2 = raw_input('Please enter the filenames now: \n').split()
elif len(opt) == 3 and opt[1][0] != '-':
    im1 = opt[1]
    im2 = opt[2]
elif opt[1][0] == '-':
    if opt[1][1] == 'v':
        sys.exit('Version: '+version)
    elif opt[1][1] == 'h':
        sys.exit(Header)
    elif opt[1][1] == 'o':
        out = 'true'
        if len(opt) == 4:
            efile = 'corrOut.png'
            im1 = opt[2]
            im2 = opt[3]
        elif len(opt) == 5:
            efile = opt[2]
            im1 = opt[3]
            im2 = opt[4]
else:
    sys.exit('Try again :(')

if im1[-4:] and im2[-4:] == '.MAP':
    dataType = 'map'  
elif im1[-4:] and im2[-4:] == '.pgm':
    dataType = 'pgm'

print('mpXcorr.py version: '+version)
print('Image to search for: '+im1)
print('Image to search in: '+im2)

if out == 'false':
    print('\n')
else:
    print('Output figure file: '+efile+'\n')


class normX(object):


    def __init__(self,img):
        self.img = img


    def __call__(self,a):
        if a.ndim != self.img.ndim:
            raise Exception('Search area must have the same '\
                    'dimensions as the template')

        return norm_xcorr(self.img,a)


def norm_xcorr(t,a):
    if t.size <= 2:
        raise Exception('Image is too small.')

    std_t = np.std(t)
    mean_t = np.mean(t)

    if std_t == 0:
        raise Exception('The image is blank.')

    t = np.float64(t)
    a = np.float64(a)

    outdim = np.array([a.shape[i]+t.shape[i]-1 for i in xrange(a.ndim)])

    spattime, ffttime = get_time(t,a,outdim)
    if spattime < ffttime:
        method = 'spatial'
    else:
        method = 'fourier'

    if method == 'fourier':
        af = fftn(a,shape=outdim)   # Fast Fourier transform of search image
        tf = fftn(nflip(t),shape=outdim)   # Fast Fourier transform of search template

        xcorr = np.real(ifftn(tf*af))   # Inverse FFT of the convolution of search tempalte and search image

    else:
        xcorr = convolve(a,t,mode='constant',cval=0) # 2D convolution of search image and template (rarely used)

    ls_a = lsum(a,t.shape)   # Running sum of search image
    ls2_a = lsum(a**2,t.shape)   # Running sum of the square of search image

    xcorr = padArray(xcorr,ls_a.shape)

    ls_diff = ls2_a-(ls_a**2)/t.size
    ls_diff = np.where(ls_diff < 0,0,ls_diff) # Replace negatives by zero
    sigma_a = np.sqrt(ls_diff)

    sigma_t = np.sqrt(t.size-1.)*std_t

    den = sigma_t*sigma_a

    num = (xcorr - ls_a*mean_t)

    tol = np.sqrt(np.finfo(den.dtype).eps) # Define zero tolerance as sqrt of machine epsilon
    with np.errstate(divide='ignore'):
        nxcorr = np.where(den < tol,0,num/den) # Normalized correlation (make zero when below tolerance)


    nxcorr = padArray(nxcorr,a.shape)

    return nxcorr

def lsum(a,tsh):
    a = pad(a,tsh)

    def shiftdiff(a,tsh,shiftdim):
        ind1 = [slice(None,None),]*a.ndim
        ind2 = [slice(None,None),]*a.ndim
        ind1[shiftdim] = slice(tsh[shiftdim],a.shape[shiftdim]-1)
        ind2[shiftdim] = slice(0,a.shape[shiftdim]-tsh[shiftdim]-1)
        return a[ind1] - a[ind2]

    for i in xrange(a.ndim):
        a = np.cumsum(a,i)
        a = shiftdiff(a,tsh,i)
    return a

def get_time(t,a,outdim):
    k_conv = 1.21667E-09
    k_fft = 2.65125E-08

    convtime = k_conv*(t.size*a.size)

    ffttime = 3*k_fft*(np.prod(outdim)*np.log(np.prod(outdim)))

    return convtime,ffttime

def pad(a,sh=None,padval=0):
    if sh == None:
        sh = np.ones(a.ndim)
    elif np.isscalar(sh):
        sh = (sh,)*a.ndim

    padsize = [a.shape[i]+2*sh[i] for i in xrange(a.ndim)]
    b = np.ones(padsize,a.dtype)*padval

    ind = [slice(np.floor(sh[i]),a.shape[i]+np.floor(sh[i])) for i in xrange(a.ndim)]

    b[ind] = a
    return b

def padArray(a,target,padval=0):
    b = np.ones(target,a.dtype)*padval

    aind = [slice(None,None)]*a.ndim
    bind = [slice(None,None)]*a.ndim

    for i in xrange(a.ndim):
        if a.shape[i] > target[i]:
            diff = (a.shape[i]-target[i])/2.
            aind[i] = slice(np.floor(diff),a.shape[i]-np.ceil(diff))
        elif a.shape[i] < target[i]:
            diff = (target[i]-a.shape[i])/2.
            bind[i] = slice(np.floor(diff),target[i]-np.ceil(diff))
    
    b[bind] = a[aind]

    return b

def nflip(a):
    ind = (slice(None,None,-1),)*a.ndim
    return a[ind]

def readPGM(file):
    f = open(file, 'r')
    pixels = f.read()
    f.close()

    try:
        header, width, height, maxval = re.search(
            b"(^P5\s(?:\s*#.*[\r\n])*"
            b"(\d+)\s(?:\s*#.*[\r\n])*"
            b"(\d+)\s(?:\s*#.*[\r\n])*"
            b"(\d+)\s(?:\s*#.*[\r\n]\s)*)", pixels).groups()
    except AttributeError:
        raise ValueError("Not a raw PGM file!")
    return np.frombuffer(pixels,
                            dtype = 'u1' if int(maxval) < 256 else '< u2',
                            count = int(width)*int(height),
                            offset = len(header)
                            ).reshape((int(height), int(width)))

def readMAP(file):
    g = open(file,'rb')
    text = g.read()
    g.close()

    mapHead = text[0:72]
    mapData = text[72::]

    scale = unpack('>f', mapHead[6:10])[0]
    qsz = unpack('<H', mapHead[10:12])[0]
    hscale = unpack('>f', mapHead[63:67])[0]

    heights = []
    for i in range(0,len(mapData),3):
        heights.append(scale*hscale*unpack('>h', mapData[i:i+2])[0])

    HT = [heights[i:i+2*qsz+1] for i in range(0,len(heights),2*qsz+1)]

    if all(i == 0 for i in HT[-1]):   # all(i == 0 and j == 0 for i,j in zip(HT[-1],ALB[-1])):
        del HT[-1]

    MP = np.array(HT[:])   # np.array([HT[:],ALB[:]])

    return MP


if dataType == 'map':
    temp = readMAP(im1)
    reg = readMAP(im2)
elif dataType == 'pgm':
    temp = readPGM(im1)
    if not temp[:,0].any() and not temp[:,-1].any():
        temp = temp[:,1:-2]
    reg = readPGM(im2)

if temp.size >= reg.size:
    print('ERROR: Image must be smaller than search area.')
    print('Template size: '+str(temp.shape))
    ans = raw_input('Would you like to sub-sample search template? (y/n) \n')

    while ans != 'y' and ans != 'n':
        ans = raw_input('Would you like to sub-sample search template? (y/n) \n')
    if ans == 'y':
        x1,x2,y1,y2 = raw_input('Enter px/ln box (min 50px x 50px) to use as x1 x2 y1 y2: \n').split()
        x1 = int(x1)
        x2 = int(x2)
        y1 = int(y1)
        y2 = int(y2)
        temp = temp[y1:y2+1,x1:x2+1]
    if ans == 'n':
        sys.exit('Choose a smaller image.')

A = normX(temp)
ncc = A(reg) 
nccloc = np.nonzero(ncc == ncc.max())

x = int(nccloc[0])
y = int(nccloc[1])

expx = int(float(reg.shape[0])/2)
expy = int(float(reg.shape[1])/2)

dx = x-expx
dy = y-expy


axes = '\n.----> +y \n| \n| \nv \n+x'

print('Found match in search area at px/ln: '+str(y)+' '+str(x))
print('Max correlation value: '+str(ncc.max()))
print('Template moved dx = '+str(dx)+' dy = '+str(dy)+ \
      ' pixels from center of search area. '+axes)

if out == 'true':
    fig = plt.figure()

    ax1 = plt.subplot(2,2,1)
    ax1.imshow(reg,plt.cm.gray,interpolation='nearest')
    ax1.set_title('Search Image')

    ax2 = plt.subplot(2,2,2)
    ax2.imshow(padArray(temp,reg.shape,255),plt.cm.gray,interpolation='nearest')
    ax2.axis('off')
    ax2.set_title('Search Template')

    ax3 = plt.subplot(2,2,3)
    ax3.hold(True)
    im = ax3.imshow(ncc,vmin=0.2,vmax=1,interpolation='nearest')
    ax3.plot(y,x,'rs',ms=6,fillstyle='none')       # Box around correlation peak
    ax3.set_title('Normalized Cross-Correlation')
    plt.xlim(0,reg.shape[1])
    plt.ylim(reg.shape[0],0)

    cax = fig.add_axes([0.9, 0.1, 0.03, 0.8])
    fig.colorbar(im,cax=cax)

    plt.savefig(efile)

```
