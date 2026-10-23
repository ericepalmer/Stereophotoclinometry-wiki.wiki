# Stage 1 - Initial Load
The first stage of building the shape model is to bring in the first set of images and generate landmarks from them.  The following figure illustrates the general process of this stage.

![](files/stage1_description/stage1_figure.jpg)

**Figure 00: Block Diagram for Startup**

First, the images are imported into the SPC system and converted into the SPC internal format.  Then the alignment of the images is improved.  Next, a set of initial landmarks is generated with a GSD of 120cm at a spacing of 20 degrees.  Batch processing then generates the topography and improves the landmark registration.

The following table details the blocks, the procedures and the programs used to accomplish this stage:

**Table 00: Procedures for Initial Start**

| **Block** | **Procedure Name** | **Executables** |
| --- | --- | --- |
| [Block 1](Block-1---Setup-Directory) | Setup Directory |  |
| [Block 2](Block-2---Ingest-v2) | Ingest | [process_fits](process_fits), [make_sumfiles](make_sumfiles) |
| [Block 3](Block-3---Register) | Register | [register](register), [make_scriptR](make_scriptR) |
| Block 6A | Lat/Lon Tiling | [make_scriptT](make_scriptT), [find_nofit](find_nofit) |
| [Block 5](Block-5---Iterate) | Iterate | [make_scriptP](make_scriptP) |
| Block 7 | Clean | [residuals](residuals), [find_nofitP](find_nofitP), [map_coverage](map_coverage) |
