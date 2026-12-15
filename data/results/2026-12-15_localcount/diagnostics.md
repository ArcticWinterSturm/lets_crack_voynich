# Secondary checks added after the I514 main scores

The frozen tests are in criteria.md (a3384f9f). These checks were specified afterwards.

* Check against direct differences of every pair and direct cut means. Reverse every page, including its order of paragraph indicators. The two statistics and the lag curve must be identical. Their differences eliminate arbitrary page constants algebraically.
* Show the descriptive curve in eligible line steps 1 through 6, 8, 10, 12, 16, 20. Use the same design as continuity, weighting pages by actual pairs at each lag. Include pair counts and central 95% pointwise shuffle intervals. Do not select a lag for a new test.
* Repeat the maximum-cut average dropping the three largest values anew in each sample. Also report the least favorable tail after removing any one numerical folio, both sides together.
* Use a stationary Gaussian AR(1) process (rho 0.8, marginal SD 1) down eligible lines, independently per page. Add 0.20 times this process to the observed page probability, clip at 0 and 1 and draw fresh labels independently conditional on this rate. As for the jump plants, keep the fitted spelling probabilities fixed. Simulate 100 panels and use 199 stratified whole-line shuffles per panel with the original 0.025 rule. This checks how a smooth correlated source could score without a discrete switch.
