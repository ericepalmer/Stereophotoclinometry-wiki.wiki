Describe res_lithos_build_terrain here.

```

rsync -vnah --delete --exclude=CSPLOT.* --exclude=INIT_LITHOS | rsync -vnah --delete --exclude=bob worng/ Vesta-land
TMPLIST.TXT                                                   <
Files checkLogDir/LMRK_DISPLAY0.pgm and output/4.18-check/LMRK_DISPLAY0.pgm differ
Files checkLogDir/LMRK_DISPLAY1.pgm and output/4.18-check/LMRK_DISPLAY1.pgm differ
Files checkLogDir/TEST01.LMK and output/4.18-check/TEST01.LMK differ
Files checkLogDir/TEST01.MAP and output/4.18-check/TEST01.MAP differ
Only in checkLogDir: TMPLIST.TXT
Files checkLogDir/fullRun.log and output/4.18-check/fullRun.log differ
Files checkLogDir/log.txt and output/4.18-check/log.txt differ
Files checkLogDir/out-rsync.txt and output/4.18-check/out-rsync.txt differ
Files checkLogDir/runLog.txt and output/4.18-check/runLog.txt differ
Files checkLogDir/seeds.pgm and output/4.18-check/seeds.pgm differ
Files checkLogDir/slope.pgm and output/4.18-check/slope.pgm differ



```


```
 diff -b results/4.18/TEST01.LMK output/4.18-check/TEST01.LMK 
5c5
<    -0.2585497667D+03   -0.4933951219D+02    0.4844794534D+02   VLM              
---
>    -0.2585460114D+03   -0.4933892479D+02    0.4844655332D+02   VLM    
```
