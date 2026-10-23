# TESTFILES
## Description
This directory stores output display files for user inspection during batch processing.

The following table explains which script-makers and run scripts use the **TESTFILES/** directory and the display files stored in the directory by their display file source programs:

**Table 00: Listing of Scripts Using the TESTFILES Directory**

| Script-Maker | Run Script | Display File | Display File Source | Batch Processing Description |
| --- | --- | --- | --- | --- |
| [make_scriptA](make_scriptA) | run_script.b | LMRK_DISPLAY1.pgm for each image | [autoregister](autoregister-alt1) | Batch autoregistration of images. |
| [make_scriptF](make_scriptF) | run_script.b | LMRK_DISPLAY1.pgm for each landmark | [lithos](lithos) | Batch lithos processing of landmarks. |
| [make_scriptR](make_scriptR) | run_script.b | LMRK_DISPLAY.pgm for each image | [register](register) | Batch registration of images. |
| [make_scriptT](make_scriptT) | run_script.b | LMRK_DISPLAY1.pgm for each landmark | [lithos](lithos) | Tiling of a bigmap or shape with a suite of new landmarks. |



-----------

*(Compiled by DL)*
