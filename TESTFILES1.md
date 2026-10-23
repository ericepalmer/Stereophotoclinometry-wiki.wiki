# TESTFILES1
## Description
This directory stores display files for user inspection during batch processing.

The following table explains which script-makers and run scripts use the **TESTFILES1/** directory and the display files stored in the directory by their display file source programs:

**Table 00: Listing of Scripts Using the TESTFILES1 Directory**


| Script-Maker | Run Script | Display File | Display File Source | Batch Processing Description |
| --- | --- | --- | --- | --- |
| [make_scriptAP](make_scriptAP) | run_script*nn*.b | LMRK_DISPLAY*nn*.pgm for each image | [autoregisterP](autoregisterP) | Batch autoregistration of images using parallel processing. |
| [make_scriptF](make_scriptF) | run_script.b | tmpl.pgm for each landmark | [lithos](lithos) | Batch lithos processing of landmarks. |
| [make_scriptP](make_scriptP) | run_script*nn*.b | LMRK_DISPLAY*nn*.pgm for each landmark | [lithosP](lithosP) | Batch iteration of landmarks using parallel processing. |
| [make_scriptT](make_scriptT) | run_script.b | tmpl.pgm for each landmark | [lithos](lithos) | Tiling of a bigmap or shape with a suite of new landmarks. |


-----------

*(Compiled by DL)*
