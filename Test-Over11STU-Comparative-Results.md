# Spacecraft Zenith Variations
## Test Over11 S/T/U Comparative Results
The measures of accuracy are plotted for each test in figures ?? to ?? under Tables and Figures (below).

### Minima
Figure 1 illustrates the minimum uncertainty and RMSs for each test, and at which iteration each minimum occurs. The following patterns are apparent:
- Test U achieves either the minimum value or within 0.03 cm of the minimum value for every RMS measure in the least number of iterations: 5 to 15 iterations sooner than Test T; and 15 to 20 iterations sooner than Test S (excluding Test S - CompMapVec RMS).
- Test S consistently gives the largest RMS, with CompMapVec RMS showing no improvement from iterating.
- CompareOBJ RMS (with and without optimal translation and rotation varies across tests by less than 0.2cm.

### Formal Uncertainty and RMS
Residuals (Figure 2) maintain a value of approx.  3.1cm through the first 13 iterations, then decrease through the remainder of the first 50 iterations, seemingly forming an asymptote at approximately 1.4cm after approximately 55 iterations.

Despite the continuing decrease in formal uncertainties, the CompareOBJ RMSs (figure 4) achieve their minima around 1.0cm within the first 10 to 30 iterations and then increase monotonically with iterating, possibly beginning to round off at 2.2cm, a higher value than that achieved with the corresponding tiling step.

CompareOBJ with optimal translation and rotation (figure 5) achieves the minimum values around 0.5cm within 5 to 20 iterations. Increase in RMS is small with further iteration, remaining below 0.7cm. 

With such a differing behavior between CompareOBJ and CompareOBJ with optimal translation and rotation, the tilting and drifting behavior of the bigmap should be investigated.

### Tilt
Comparison of the transit and heat plots shows that tilting and drifting behavior is consistent in direction and magnitude across tests S, T and U. 

**Tiling:**

Before iterations begin, the North and West edges of the bigmap are low compared to the truth. South and East edges are on or below the truth. 

**Iterations 1 to 40:**

The tilt worsens from the start of iteration to iteration 40 with the bigmap surface low on the North and West edges and high on the South and East edges. The mechanism driving the tilt appears to be the heightening of the South and East edges, although the entire bigmap increases in height through the iterations.

**Iterations 41 to 100:**

The tilt decreases through the remainder of the iterations, with the North and West edges increasing in height, reaching and then surpassing the height of the North and West edges of the truth topography. By 100 iterations, there is no discernible tilt remaining in the solution, but the entire solution is 2-4cm higher than the truth topography.

## Tables and Figures
**Figure 1: Minima**

![](files/Test Over11STU Comparative Results/Minima-100-resized.png)

**Figure 2: Formal Uncertainty**

![](files/Test Over11STU Comparative Results/FormalUncertainty-100-resized.png)

**Figure 3: CompMapVec RMS**

![](files/Test Over11STU Comparative Results/CompMapVecRMS-100-resized.png)

**Figure 4: CompareOBJ RMS**

![](files/Test Over11STU Comparative Results/CompOBJRMS-100-resized.png)

**Figure 5: CompareOBJ With Opt Tran & Rot**

![](files/Test Over11STU Comparative Results/CompOBJwOptTranRotRMS-100-resized.png)

**Traces**

![](files/Test Over11STU Comparative Results/transitIt20200.png)
![](files/Test Over11STU Comparative Results/transposedTransitIt20200.png)

![](files/Test Over11STU Comparative Results/transitIt40200.png)
![](files/Test Over11STU Comparative Results/transposedTransitIt40200.png)

![](files/Test Over11STU Comparative Results/transitIt60200.png)
![](files/Test Over11STU Comparative Results/transposedTransitIt60200.png)

![](files/Test Over11STU Comparative Results/transitIt80200.png)
![](files/Test Over11STU Comparative Results/transposedTransitIt80200.png)

![](files/Test Over11STU Comparative Results/transitIt100200.png)
![](files/Test Over11STU Comparative Results/transposedTransitIt100200.png)



**Heat Plots**

![](files/Test Over11STU Comparative Results/heatPlot-T11RFS-05stepB020-1cm-4m.png)
![](files/Test Over11STU Comparative Results/heatPlot-T11RFT-05stepB020-1cm-4m.png)
![](files/Test Over11STU Comparative Results/heatPlot-T11RFU-05stepB020-1cm-4m.png)

![](files/Test Over11STU Comparative Results/heatPlot-T11RFS-05stepB040-1cm-4m.png)
![](files/Test Over11STU Comparative Results/heatPlot-T11RFT-05stepB040-1cm-4m.png)
![](files/Test Over11STU Comparative Results/heatPlot-T11RFU-05stepB040-1cm-4m.png)

![](files/Test Over11STU Comparative Results/heatPlot-T11RFS-05stepB060-1cm-4m.png)
![](files/Test Over11STU Comparative Results/heatPlot-T11RFT-05stepB060-1cm-4m.png)
![](files/Test Over11STU Comparative Results/heatPlot-T11RFU-05stepB060-1cm-4m.png)

![](files/Test Over11STU Comparative Results/heatPlot-T11RFS-05stepB080-1cm-4m.png)
![](files/Test Over11STU Comparative Results/heatPlot-T11RFT-05stepB080-1cm-4m.png)
![](files/Test Over11STU Comparative Results/heatPlot-T11RFU-05stepB080-1cm-4m.png)

![](files/Test Over11STU Comparative Results/heatPlot-T11RFS-05stepB100-1cm-4m.png)
![](files/Test Over11STU Comparative Results/heatPlot-T11RFT-05stepB100-1cm-4m.png)
![](files/Test Over11STU Comparative Results/heatPlot-T11RFU-05stepB100-1cm-4m.png)
