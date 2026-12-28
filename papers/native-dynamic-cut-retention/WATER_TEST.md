# Could water carry a record between two pulses?

**Proposal for H253. No measurements are reported here.**

The relevant question is whether a first excitation changes how the
same volume of liquid responds to a second excitation after a specified
delay. The sign and size of a late reading can depend on a transient
molecular distribution. The measurement must identify which variable
retains information and how it relaxes.

## What has been observed

- [Berger et al. (2019)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6377483/)
  measured a two-dimensional Raman–terahertz echo. For ordinary water
  the fitted diagonal decay time was $74\pm2$ fs at 293 K and
  $95\pm2$ fs at 276 K. These are decay constants of that signal,
  with a finite instrument response. They do not set a universal
  duration for water memory.
- A [terahertz Kerr experiment (2018)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5976729/)
  measured transient optical birefringence of liquid water. The authors
  separated an electronic contribution from a molecular contribution
  and fitted a relaxation time of about 1.1 ps in their model. This
  provides a possible directional readout. It measures a different
  quantity from the Raman–terahertz echo.

Neither experiment tested H253's two equal writes at three relative
angles. Its relaxation fraction must be measured independently for
the chosen readout. The published echo lifetime cannot be substituted
for it. A lasting, solute-specific imprint after removal of a solute
would require separate evidence. For context, an
[independent replication study](https://pubmed.ncbi.nlm.nih.gov/8255290/)
failed to reproduce a historical high-dilution result.

## Proposed measurement

1. Define a fixed optical receiver for **signed** induced anisotropy
   relative to a laboratory axis. Establish its linear range and measure
   both independent components in a calibration run. A squared intensity
   alone can lose the sign. The model assumes that, after calibration,
   the sample response can be represented by a real two-axis matrix.
   Three-dimensional rotations, extra modes and changing absorption
   can invalidate this assumption.
2. Apply equal, nonoverlapping write pulses with independently adjustable
   linear polarizations. Keep the first axis fixed and rotate the second.
   Use a separate weak read pulse after the same final delay. The angles
   in H253 are between the **writes**. A probe tilted at 45 degrees
   in a birefringence measurement is a different angle.
3. At each gap, randomize the eight [settings](THEOREM.md) in repeated
   blocks, keeping blank slots and their timing. Use a fresh volume
   or verify return to baseline between trials. Record measured pulse
   profiles and energy at the sample. Blind the labels during signal
   extraction. A write pair must address the same sample volume.
4. Use the first five settings $00,0A,A0,0B_{45},AB_{45}$ to estimate
   $S,D,E_{45}$. Check the single-pulse angular law and fix the signed
   calibration before opening the other settings. The ideal predictions
   for the three held-out means, with $y=Y(0,0)$, are

$$
 \begin{aligned}
 Y(A,A)&=y+S+D R_0,\\
 Y(0,B_{90})&=y-S,\\
 Y(A,B_{90})&=y-S+D R_{90}.
 \end{aligned}
$$

Use H253 (5) with $r=D/S$ and $k=E_{45}/D$.
Also check $Y(0,B_{45})=y$. Include the shared blank and common
single-pulse readings when propagating uncertainty. Resampling entire
randomized blocks preserves those dependencies. Predeclare resolution,
acceptable error and decision rules from independent calibration.
If the earlier signal $D$ is unresolved, report a sensitivity bound.
Ratios are then unreliable even if a residual in (6) is small.

## Locating the record

| Control | Interpretation |
| --- | --- |
| Repeat the sequence without the sample and with a matched optical reference | A similar signal can come from the windows, filters, pump leakage or detector history. A normalized optical filter even obeys H253 exactly. |
| Compare equal final pulses with and without the first pulse | Isolates the influence of the earlier visit. Swapping both visits changes the most recent input. |
| Scan the gap beyond pulse overlap, measure the instrument response and vary the read delay | Separates unresolved field overlap and electronic transients from candidate relaxation. If no resolvable interval remains, this setup cannot test the model. |
| Monitor temperature, absorbed energy, sample purity, dissolved ions, flow and cell surfaces | Heating, contaminants or persistent apparatus changes can create an apparent record. Compare with matched thermal controls. |
| Rotate both write axes and the analyzer together, then repeat with a fresh sample | Tests sensitivity to laboratory axes and carryover. |
| Vary pulse strength and compare with ordinary Kerr and relaxation models | Weak signals can be nearly additive. An angle fit alone cannot establish a unique mechanism. |

At fixed pulse strength and within the scalar relaxation assumption,
$R_{45}$ should be independent of the gap whenever $D$ is resolved.
As $D$ decays to zero, the experiment must lose sensitivity to the
earlier write. A significant residual under a verified reset would
reject the stated one-state model and require a search for other
state variables or an apparatus effect.

A successful fit would support an effective finite response law over
the tested range. Identifying a microscopic carrier, establishing
unusually long retention and connecting the result to gravity are
separate questions.
