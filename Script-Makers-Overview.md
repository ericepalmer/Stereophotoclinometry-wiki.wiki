# Script Makers Overview
## Description
The script-maker routines are designed to help you set up batch processing of pictures or landmarks using the [autoregister](autoregister-alt1), [autoregisterP](autoregisterP), [lithos](lithos), [lithosP](lithosP) and [register](register) program suites. The following table summarizes the script-maker routines, input files, and programs invoked by the resulting run scripts. For further details, refer to the entry for a specific script maker.

**Table 00: Summary of Script Maker Routines**

| **Script-Maker** | **Type of Files Processed** | **Program Invoked** | **input file** | **seed file** | **serial/parallel processing** | **Description** |
| --- | --- | --- | --- | --- | --- | --- |
| [make_scriptA](make_scriptA) | image files | [autoregister](autoregister-alt1) | [make_script.in](make_script.in) | [make_scriptA.seed](make_scriptA.seed) | serial processing | Generates the run script and .INN files required to batch autoregister new images. |
| [make_scriptAP](make_scriptAP) | image files | [autoregisterP](autoregisterP) | [make_script.in](make_script.in) | [make_scriptA.seed](make_scriptA.seed) | parallel processing | Generates the run script and .INN files required to batch autoregister new images using parallel processing. |
| [make_scriptF](make_scriptF) | landmark files | [lithos](lithos) | [make_script.in](make_script.in) | [make_scriptF.seed](make_scriptF.seed) | serial processing | Generates the run script and .INN files required for batch processing using [lithos](lithos). The user generates a seed file containing the required [lithos](lithos) commands. |
| [make_scriptP](make_scriptP) | landmark files | [lithosP](lithosP) | [make_script.in](make_script.in) | [make_scriptP.seed](make_scriptP.seed) | parallel processing | Generates the run script and .INN files required to iterate maplets using [lithosP](lithosP). |
| [make_scriptR](make_scriptR) | image files | [register](register) | [make_script.in](make_script.in) | [make_scriptR.seed](make_scriptR.seed) | serial processing | Generates the run script and .INN files required to batch register new images. |
| [make_scriptT](make_scriptT) | new landmark files | [lithos](lithos) | [make_scriptT.in](make_scriptT.in) | [make_scriptT.seed](make_scriptT.seed) | serial processing | Generates the run script and .INN files required to tile a bigmap or shape with a suite of new maplets. |




----------
*(Compiled by DL)*
