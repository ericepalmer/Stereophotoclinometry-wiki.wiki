# locations.txt
<br>
## Description
This is the default output file from [batchCorrelation](batchCorrelation) and the expected input for [transStats.py](transStats.py). This file has six columns, an example is given below.

 - **Column 1:** Maplet name
 - **Column 2:** X location in truth bigmap (pixel)
 - **Column 3:** Y location in truth bigmap (line)
 - **Column 4:** dX from column 2 to correlated location
 - **Column 5:** dY from column 3 to correlated location 
 - **Column 6:** Correlation score

```

EE0115 418.922701 422.702211 -41.922701 4.297789 0.581474861539
EE0116 483.982388 423.084769 -41.982388 4.915231 0.639856208912
EE0117 548.601423 421.876840 -41.601423 5.123160 0.614924207279
EE0118 613.495868 421.842630 -41.495868 5.157370 0.628491826366
EE0119 678.212291 421.481308 -41.212291 5.518692 0.712803433206
EE0127 418.477308 486.697153 -41.477308 5.302847 0.684477417302
EE0128 483.250686 486.848114 -41.250686 6.151886 0.726919352398
EE0129 548.391471 487.054268 -41.391471 5.945732 0.724484632521
EE0130 613.216128 486.494451 -41.216128 5.505549 0.628573805562
EE0131 678.537180 485.872526 -41.537180 5.127474 0.609123715556

```
