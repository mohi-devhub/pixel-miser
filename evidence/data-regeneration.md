<!-- Purpose: Verify exact regeneration from code without overwriting any frozen manifest. -->
<!-- Scope: machine-readable evidence; null means unmeasured. -->
```json
{
  "at": "2026-11-12T22:08:15.725680+00:00",
  "manifests": {
    "development": {
      "records": 48,
      "structural_sha256": "01720eda50f0857c0d94eb13e38f0e72f9c008082561bfa63a861ba3e407631e",
      "matches_frozen": true
    },
    "train": {
      "records": 2000,
      "structural_sha256": "72ea0a6a9a6970fe7c614671dcae8393dec8fa65693390c199677759e6231061",
      "matches_frozen": true
    },
    "test": {
      "records": 100,
      "structural_sha256": "98a630746113be1504d61010116f94eab82983e1bdd0e2a3ff58e754952897c7",
      "matches_frozen": true
    }
  }
}
```
