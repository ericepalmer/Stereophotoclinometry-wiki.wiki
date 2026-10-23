Describe res_lithos_auto_correlate here.

Date:  14 Dec 2016

```

cat 4.6/results.txt 

CSPLOT.TXT                                                    <
CSPLOT.ppm                                                    <
Only in checkLogDir: CSPLOT.TXT
Only in checkLogDir: CSPLOT.ppm
Files checkLogDir/FC21A0009235.SUM and output/4.6-check/FC21A0009235.SUM differ
Files checkLogDir/FC21A0009243.SUM and output/4.6-check/FC21A0009243.SUM differ
Files checkLogDir/FC21A0009602.SUM and output/4.6-check/FC21A0009602.SUM differ
Files checkLogDir/FC21A0009603.SUM and output/4.6-check/FC21A0009603.SUM differ
Files checkLogDir/FC21A0010440.SUM and output/4.6-check/FC21A0010440.SUM differ
Files checkLogDir/FC21A0010441.SUM and output/4.6-check/FC21A0010441.SUM differ
Files checkLogDir/FC21A0011105.SUM and output/4.6-check/FC21A0011105.SUM differ
Files checkLogDir/FC21A0012358.SUM and output/4.6-check/FC21A0012358.SUM differ
Files checkLogDir/FC21A0012359.SUM and output/4.6-check/FC21A0012359.SUM differ
Files checkLogDir/FC21A0014662.SUM and output/4.6-check/FC21A0014662.SUM differ
Files checkLogDir/FC21A0014663.SUM and output/4.6-check/FC21A0014663.SUM differ
Files checkLogDir/FC21A0016638.SUM and output/4.6-check/FC21A0016638.SUM differ
Files checkLogDir/FC21A0016639.SUM and output/4.6-check/FC21A0016639.SUM differ
Files checkLogDir/FC21A0026849.SUM and output/4.6-check/FC21A0026849.SUM differ
Files checkLogDir/LMRK_DISPLAY0.pgm and output/4.6-check/LMRK_DISPLAY0.pgm differ
Files checkLogDir/LMRK_DISPLAY1.pgm and output/4.6-check/LMRK_DISPLAY1.pgm differ
Files checkLogDir/TEST01.LMK and output/4.6-check/TEST01.LMK differ
Files checkLogDir/fullRun.log and output/4.6-check/fullRun.log differ
Files checkLogDir/log.txt and output/4.6-check/log.txt differ
Files checkLogDir/out-rsync.txt and output/4.6-check/out-rsync.txt differ
Files checkLogDir/runLog.txt and output/4.6-check/runLog.txt differ
Files checkLogDir/tmpl.pgm and output/4.6-check/tmpl.pgm differ




```



```
diff -b -y --suppress-common-lines 4.6/TEST01.LMK ../output/4.6-check/TEST01.LMK 
FC21A0009235     -4.51    162.66                              | FC21A0009235     -4.51    162.65  
FC21A0009243    141.86    646.51                              | FC21A0009243    141.85    646.51  
FC21A0009602     22.51    420.45                              | FC21A0009602     22.51    420.44  
FC21A0009603    117.63    879.58                              | FC21A0009603    117.64    879.57  
FC21A0010440    955.19     48.83                              | FC21A0010440    955.20     48.82  
FC21A0010441   1020.27    565.60                              | FC21A0010441   1020.28    565.59  
FC21A0011105    349.51   1033.40                              | FC21A0011105    349.51   1033.43  
FC21A0012358    314.52    543.63                              | FC21A0012358    314.51    543.63  
FC21A0012359    468.25    989.16                              | FC21A0012359    468.25    989.17  
FC21A0014662    839.70    389.40                              | FC21A0014662    839.71    389.38  
FC21A0014663    884.38    872.71                              | FC21A0014663    884.39    872.70  
FC21A0016638    109.76    329.45                              | FC21A0016638    109.77    329.44  
FC21A0016639    162.62    854.03                              | FC21A0016639    162.63    854.02  
FC21A0026849    880.67    554.41                              | FC21A0026849    880.67    554.40  

```
