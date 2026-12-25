# Initial review of the synthetic legacy batch importer

## OBS-01 Original documentation

The baseline README specifies positive integer cents and exact balance. It does not say whether both sides must be nonempty or how Python booleans should behave.

## OBS-02 Actual comparison

The implementation rejects nonpositive lines. It then uses debit total minus credit total less than or equal to one. The example [101] against [100] passes. So does [1] against [100]. Reversing the latter entry fails. Empty lists, [True] against [1] and [1.0] against [1] pass.

## OBS-03 Coverage gap

The original suite checks a balanced entry and a two-cent debit excess only. Both pass. Neither test distinguishes exact balance from the observed one-sided comparison.

## INF-01 Possible tolerance

A one-cent rounding allowance could explain one case. It cannot explain the unlimited credit excess. No business owner has approved a tolerance. Keep the inferred explanation separate from requirements.

## PROP-01 Candidate policy for review

For comparison only, try strict equality over two nonempty lists of positive built-in integer cents. This reproduces the Greenfield policy as a hypothesis. Confirm the empty-entry policy, boolean handling and any intended tolerance with the owner before changing the implementation.

## GAP-01 Open discrepancies

The eight probes yield six differences from PROP-01. The first three mismatches concern balance, two concern types and one concerns emptiness. The empty case is a decision gap even if the implementation is intentional. A successful report build establishes freshness only. Preserve the baseline until the policy is settled.
