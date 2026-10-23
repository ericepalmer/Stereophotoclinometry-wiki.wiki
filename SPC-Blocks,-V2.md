Standard SPC Processing

* Designed for SPC, version 3.0.2


[Cleaning States](Cleaning-States) - This defines that status of the level of cleaning that has gone on.

| [Block 1 - Setup v2](Block-1---Setup-v2) |
| --- |
| [Block 2 - Ingest v2](Block-2---Ingest-v2) |
| [Block 3 - Register v2](Block-3---Register-v2) |
| [Block 4 - Autoregister v2](Block-4---Autoregister-v2) |
| [Block 5 - Iterate v2](Block-5---Iterate-v2) |
| [Block 6A - Lat/Lon Tiling v2](Block-6A---Lat/Lon-Tiling-v2) |
| [Block 6B - Bigmap Tiling v2](Block-6B---Bigmap-Tiling-v2) |
| [Block 7 - Shift v2](Block-7---Shift-v2) |
| [Block 8 - Geometry/Residuals v2](Block-8---Geometry/Residuals-v2) |
| [Block 9 - Resize v2](Block-9---Resize-v2) |
| [Block 10 - Limber v2](Block-10---Limber-v2) |
| [Block 11 - Publish v2](Block-11---Publish-v2) |
| [Block 12 - Install new PCK/TPC](Block-12---Install-new-PCK/TPC) |
| [Block 12 - Install new PCK/TPC (from Bob)](<Block-12---Install-new-PCK/TPC-(from-Bob)>) |
| [Block 13 - BuildShape v2](Block-13---BuildShape-v2) |
| [Block 14 - Shift v2](Block-14---Shift-v2) |
| [Block 15 - Boulder v2](Block-15---Boulder-v2) |
| [Block 16 - Export Boulder v2](Block-16---Export-Boulder-v2) |
| [Block 17 - NFT Features](Block-17---NFT-Features) |
| * [NFT-1-setup](NFT-1-setup) - Builds the text input file and generates the scripts |
| * [NFT-2-tile](NFT-2-tile) |
| * [NFT-3-iterate](NFT-3-iterate) |
| * [NFT-4-clean](NFT-4-clean) |
| * [NFT-5-eval](NFT-5-eval) |
| * [NFT-6-publish](NFT-6-publish) |
| * [NFT-7-import](NFT-7-import) |
| * [NFT-change5to6](NFT-change5to6) |
| * [NFT-xmaps](NFT-xmaps) |




Stuff to make a sub-directory to run stuff in a non-interference bases

```
mkdir wk
cd wk
ln -s ../SHAPEFILES .
ln -s ../NOMINALS .
ln -s ../SUMFILES .
ln -s ../LMRKLIST .
ln -s ../MAPFILES .
ln -s ../LMKFILES .
ln -s ../IMAGEFILES .
ln -s ../BIGFILES .
ln -s ../BIGLIST.TXT .
ln -s ../PICTLIST.TXT .
ln -s ../LMRKLIST.TXT .
mkdir TESTFILES
mkdir TESTFILES1
ln -s ../DATA .
ln -s ../INIT_LITHOS.TXT .

```
