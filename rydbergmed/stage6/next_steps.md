# Next steps
1. Obtain the original 2023 Figure 13 on/off image arrays for runs 3 and 4. Each array expands to approximately 650 MB. Reduce locally to per-repeat spatial means (axis 2,3), preserve UCA voltages and the text-format power calibration arrays, and return only the small derived files. Do not upload the original archives to GitHub.
2. Refit the independently measured 2023 response, including its actual excitation configuration and power calibration. Do not equate source power with per-pixel incident power.
3. Obtain high-speed-camera frames and actual sampling metadata separately. Measure temporal and spatial noise and signal retention under filtering.
4. Verify the spatial reference design using signal-preservation constraints rather than noise reduction alone. Reassess biological uncertainty and conventional comparisons before manuscript.
5. Historical code and results are packaged separately in the repository bundle; merge its rydbergmed/ directory into the existing repository if needed. This avoids placing restricted third-party raw data in a public repository.
