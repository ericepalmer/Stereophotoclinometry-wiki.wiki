[Test_Files](Test_Files)



# Overview
3.5 Shows the image and imbeds all (or just one) landmark on it.

Output should be exact


# Input
```
FC21A0026849
n
n
```

# Output
It created the image file TEMPFILE.pgm.  It has rendered the maplets to form a camera-view image.  No landmarks were selected to be displayed.


```
 ~/bin/e.display 

 input picnm
FC21A0026849

 Show single landmark? (y/n)
n

 gc TEMPFILE.pgm

 Size =         1024        1024

cp TEMPFILE.pgm ./Display/FC21A0026849R.pgm

 Current T1/KS:            6   KS =           64  MAX =         8632
 Update T1? (y/n)
n
```

![](files/do_display/display_img.jpg)
