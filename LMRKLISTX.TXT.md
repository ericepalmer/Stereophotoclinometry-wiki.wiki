# LMRKLISTX.TXT
## Description
This input file is output by [make_lmrklistX](make_lmrklistX). **LMRKLISTX.TXT** summarizes the following landmark information (in column order):
- lmrk name
- Q size
- number of images containing the lmrk
- VLM - lmrk position vector from the center of the body to the center of the lmrk
- scale (km)

[lithosP](lithosP) uses **LMRKLISTX.TXT** to quickly determine what landmark files need to be used for the overlap computation.

Here is a sample **LMRKLISTX.TXT** file:

```
EE0001   49  355   -0.789971D-02    0.260998D+00   -0.115266D-01    0.350000D-03
EE0002   49  360   -0.203250D-01    0.262210D+00   -0.116002D-01    0.350000D-03
EE0003   49  320   -0.328776D-01    0.260667D+00   -0.112363D-01    0.350000D-03
EE0004   49  298   -0.454681D-01    0.259987D+00   -0.111565D-01    0.350000D-03
EE0005   49  356   -0.782921D-02    0.261745D+00   -0.242790D-01    0.350000D-03
EE0006   49  359   -0.203874D-01    0.261724D+00   -0.242330D-01    0.350000D-03
EE0007   49  360   -0.328300D-01    0.262109D+00   -0.243155D-01    0.350000D-03
EE0008   49  360   -0.453950D-01    0.261565D+00   -0.241885D-01    0.350000D-03
EE0009   49  293   -0.787332D-02    0.258487D+00   -0.364896D-01    0.350000D-03
EE0010   49  358   -0.202152D-01    0.260056D+00   -0.365461D-01    0.350000D-03
EE0011   49  357   -0.328579D-01    0.261480D+00   -0.369930D-01    0.350000D-03
EE0012   49  360   -0.453167D-01    0.261334D+00   -0.369408D-01    0.350000D-03
EE0013   49  150   -0.100607D-01    0.261914D+00   -0.139179D-01    0.180000D-03
EE0014   49  165   -0.170069D-01    0.262132D+00   -0.138891D-01    0.180000D-03
EE0015   49  150   -0.239728D-01    0.262338D+00   -0.138081D-01    0.180000D-03
END
```

----------
*(Compiled by DL)*

CategoryFiles  CategoryInputFiles
