# update_infiles
| Category ? | Version ? |
| --- | --- |

## Description
**update_infiles** reviews landmarks and builds files needed for batch processing.  Basically, it looks in the landmarks directory and builds a long list of the files that other programs need.  It generates files used by:
- [coverage.e](coverage)
- [map_coverage.e](map_coverage)

## Input Files
- LMKFILES/*


### Output Files
- densify.in
- maps2shape.in
- [view_maps.in](view_maps.in)
- maps2cube.in
