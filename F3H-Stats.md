### 1. Get stats
Copy .MAP files to local machine for now...


```
~/Dropbox/SPC-ORex/eval_tools/altwg-2016.01.25-macosx-x64/bin/Maplet2FITS EVAL20.MAP tmp.plt
~/Dropbox/SPC-ORex/eval_tools/altwg-2016.01.25-macosx-x64/bin/FITS2OBJ --local tmp.plt EVAL20.obj
~/Dropbox/SPC-ORex/eval_tools/altwg-2016.01.25-macosx-x64/bin/CompareOBJ --compute-optimal-translation-and-rotation --save-optimal-shape EVAL20_wtr.obj --save-plate-diff plate-diff EVAL20.obj  ~/Dropbox/SPC-ORex/eval_tools/altwg-2016.01.25-macosx-x64/bin/truthTAG1-5cm-1.1K.obj > CompareOBJ_wtr.txt
~/Dropbox/SPC-ORex/eval_tools/altwg-2016.01.25-macosx-x64/bin/CompareOBJ EVAL20.obj ~/Dropbox/SPC-ORex/eval_tools/altwg-2016.01.25-macosx-x64/bin/truthTAG1-5cm-1.1K.obj > CompareOBJ_notr.txt
```


To be used later perhaps...
```
/usr/local/bin/bigmap < support/EVAL20.in
/usr/local/altwg/bin/Maplet2FITS MAPFILES/EVAL20.MAP tmp.plt
/usr/local/altwg/bin/FITS2OBJ --local tmp.plt EVAL20.obj
/usr/local/altwg/bin/CompareOBJ --compute-optimal-translation-and-rotation EVAL20.obj /SPC_Test/F3H-Lat/truth TTAG1W.obj > log/CompareOBJ.txt
```
