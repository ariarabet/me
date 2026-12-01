# Methods and data contract

## Angles

`elbow_angle(shoulder, elbow, wrist)` computes the arccosine of the dot product
of normalized elbow-to-shoulder and elbow-to-wrist vectors, clamped to [-1, 1]
for floating-point rounding. Points must be finite, dimensionally consistent,
and nondegenerate. The straight-arm convention is 180 degrees.

Image coordinates need equal physical scales on both axes. Normalized x/y
coordinates from a nonsquare image must first be rescaled consistently. A 2D
angle is a projected angle and can differ substantially from the anatomical 3D
angle. This toolkit neither estimates pose nor corrects camera perspective.

The angle CSV requires `time_s,angle_deg`. Times must strictly increase; angles
must be between 0 and 180. Adjacent velocity is (angle[i+1]-angle[i]) divided by
(time[i+1]-time[i]). No smoothing, interpolation, outlier rejection, calibration,
confidence threshold, or cycle segmentation is applied. The observed angle range
is max(angle)-min(angle), not mean cycle range. Signed velocity range is
max(velocity)-min(velocity); peak absolute velocity is max(abs(velocity)).

## Paired responses

The CSV requires `subject_id,a_baseline,a_post,b_baseline,b_post`. One row is one
complete subject pair. Empty or duplicate IDs, missing fields, nonnumeric values,
nonfinite values, and nonpositive baselines are rejected. No rows are silently
dropped or imputed. Values in both conditions must use the same input units.

For each subject, change_A = post_A-baseline_A, change_B = post_B-baseline_B,
and difference = change_B-change_A. Percentage changes use each condition's
baseline. Reported mean percentage change is the average of subject-level
percentage changes, not a percentage computed from group means.

The sample SD of differences uses n-1. At least two pairs are required.
There is no confidence interval, hypothesis test, correlation, or equivalence
analysis. Baseline/post timing and aggregation windows must be chosen externally.
Crossover period, sequence, and carryover effects are not modeled. Failure to find
a difference elsewhere would not establish equivalence.

## Reproduction boundary

The examples exercise arithmetic on synthetic inputs. They do not establish
measurement reliability, biological validity, clinical utility, or agreement
with a manuscript's endpoints. Data from real participants require an appropriate
release decision and cannot be substituted casually into a public contribution.
