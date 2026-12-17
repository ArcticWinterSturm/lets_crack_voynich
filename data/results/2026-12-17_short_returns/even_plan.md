# Can the high-frequency parity class write all 17 letters?

The winning mask 87381 shifts the first, third and every other
letter by 17 positions at home 32. All displacements are even.
Starting on an odd outer position gives access to 53 on the same
parity half, while an even start cannot visit 53. This is the unique
fixed-pair lift with only even displacements for a given home.

At homes 19 and 32 use the fixed opposite pairs that preserve parity.
Start on the odd outer half. Use the complete I564 physical cuts and
also a version requiring qo whenever one copy can supply it. At each
position determine the maximum number of distinguishable inputs by
matching. Check closure of any nonempty group of states for 17 inputs.
Report whether the maximizing selector could implement a full cipher.
No claim for variable-length multi-cut emissions. For other lifts
remove mask 87381 from the exact phase-count search as a sensitivity
check. Report held rates, whole-excerpt maxima and how many lifts
reach the fallback thresholds at some phase and on both halves using
the same phase. Compare to the parity case. Keep the two schedules
separate. A ceiling on reachable qo counts is not a fitted frequency.
