[Test_Files](Test_Files)

# Overview
2.3 Allows whole-image alignment, which would be used before making landmarks.

Output may be exact (diff)


# Input
align with picture
```
/usr/local/bin2/REGISTER
FC21A0014662
p
```


align with bigmap
```
/usr/local/bin2/REGISTER
FC21A16870
p
```


align with shapefile
```
/usr/local/bin2/REGISTER
FC21A23451
p
```

# Output
Output will include updated SUMFILES with the improved locations.  Additionally, especially for interum processing, the runLog.txt has the output, which includes residuals as well as offsets from autocorrelate.  

For the last one, shape model, the resolution of the shape model is too low to be useful (no auto correlate), but I did end the run with that selected.  Thus, it generates TEMPEFILE.pgm/ppm that shows it worked (partially) for testing.

Output must show that the position of the image moved (and correctly according to instructions)
```
/Users/epalmer/Work/osiris$ diff Vesta-partial/SUMFILES/FC21A0023451.SUM output/2.3/2.3-check/FC21A0023451.SUM
5,8c5,8
<     0.4675316063D+03    0.7650238938D+02   -0.8860865402D+02   SCOBJ            
<     0.3331488499D-01   -0.8781311273D+00   -0.4772586737D+00   CX               
<    -0.2747849082D+00    0.4510732595D+00   -0.8491325979D+00   CY               
<     0.9609283910D+00    0.1594322357D+00   -0.2262697274D+00   CZ               
---
>     0.4635744688D+03    0.7549862878D+02   -0.1061096674D+03   SCOBJ            
>     0.3378483802D-01   -0.8780531137D+00   -0.4773691592D+00   CX               
>    -0.2739873399D+00    0.4512056611D+00   -0.8493199568D+00   CY               
>     0.9611396997D+00    0.1594872432D+00   -0.2253315267D+00   CZ               
15,16c15,16
< LIMB FITS
< END FILE
---
> LIMB FITS                                                                       
> END FILE                                                                        
```

Final comp for image FC21A0023451:
![](files/do_register/2.3-end.jpg)

Original comp for image FC21A0023451:
![](files/do_register/2.3-end.jpg)
