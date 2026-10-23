Describe res_lithos_exclude_by_correlation here.

Date:  14 Dec 2016

```
cat 4.7/results.txt 

CSPLOT.TXT                                                    <
CSPLOT.ppm                                                    <
Only in checkLogDir: CSPLOT.TXT
Only in checkLogDir: CSPLOT.ppm
Files checkLogDir/FC21A0009235.SUM and output/4.7-check/FC21A0009235.SUM differ
Files checkLogDir/FC21A0009243.SUM and output/4.7-check/FC21A0009243.SUM differ
Files checkLogDir/FC21A0009602.SUM and output/4.7-check/FC21A0009602.SUM differ
Files checkLogDir/FC21A0009603.SUM and output/4.7-check/FC21A0009603.SUM differ
Files checkLogDir/FC21A0011103.SUM and output/4.7-check/FC21A0011103.SUM differ
Files checkLogDir/FC21A0011105.SUM and output/4.7-check/FC21A0011105.SUM differ
Files checkLogDir/FC21A0014662.SUM and output/4.7-check/FC21A0014662.SUM differ
Files checkLogDir/FC21A0014663.SUM and output/4.7-check/FC21A0014663.SUM differ
Files checkLogDir/FC21A0016638.SUM and output/4.7-check/FC21A0016638.SUM differ
Files checkLogDir/FC21A0016639.SUM and output/4.7-check/FC21A0016639.SUM differ
Files checkLogDir/FC21A0026849.SUM and output/4.7-check/FC21A0026849.SUM differ
Files checkLogDir/LMRK_DISPLAY0.pgm and output/4.7-check/LMRK_DISPLAY0.pgm differ
Files checkLogDir/LMRK_DISPLAY1.pgm and output/4.7-check/LMRK_DISPLAY1.pgm differ
Files checkLogDir/TEST01.LMK and output/4.7-check/TEST01.LMK differ
Files checkLogDir/fullRun.log and output/4.7-check/fullRun.log differ
Files checkLogDir/log.txt and output/4.7-check/log.txt differ
Files checkLogDir/out-rsync.txt and output/4.7-check/out-rsync.txt differ
Files checkLogDir/runLog.txt and output/4.7-check/runLog.txt differ
Files checkLogDir/tmpl.pgm and output/4.7-check/tmpl.pgm differ


```

```
 diff -b -y --suppress-common-lines 4.7/TEST01.LMK ../output/4.7-check/TEST01.LMK 
FC21A0009243    141.79    646.53                              | FC21A0009235     -4.75    162.69  
FC21A0009603    117.81    879.11                              | FC21A0009243    141.79    646.52  
FC21A0011103     97.40    373.84                              | FC21A0009602     22.70    419.85  
                                                              > FC21A0009603    117.81    879.10  
                                                              > FC21A0011103     97.41    373.84  
FC21A0011105    349.68   1033.72                              | FC21A0011105    349.69   1033.71  
FC21A0014662    839.83    389.23                              | FC21A0014662    839.83    389.22  
FC21A0014663    884.65    872.71                              | FC21A0014663    884.65    872.70  
FC21A0016638    109.62    329.58                              | FC21A0016638    109.61    329.58  
FC21A0016639    162.50    854.26                              | FC21A0016639    162.49    854.25  
FC21A0026849    880.70    554.22                              | FC21A0026849    880.69    554.21  

```
