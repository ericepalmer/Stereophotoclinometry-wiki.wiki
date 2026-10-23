# image_map_stereo
| Category D | Version 3.0 |
| --- | --- |


## Description
** ímage_map_stereo** creates an image from a [bigmap](bigmap) that shows the surface, using low-tech stereo -- two images side by side that you can get to cross if you defocus your eyes.

## Input Files
- Bigmap - filename given as stdin
- PICTFILES -

## Input stdin
 . /!\ No prompt is given for the name of the bigmap
- A 6 character filename of a bigmap (which needs to be in ./MAPFILES).  The program will append the required suffix "MAP" itself.
- The program asks for slant angle.  0 is straight down.  I assume it goes from 0 to 90 degrees.
 ```
 123456
 Enter slant angle (degrees)
 30
 Input PICNM
```
 . /!\  This input looks like the name of an image that has a SUMFILE with it. I am guessing that this image contains the sun position and view angle for the map specified.

### Output
- An output image, view.pgm

![](files/image_map_stereo/image_view_stereo.png)
