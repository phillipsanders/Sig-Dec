# Experiment 2: analysis

| Contrast | Rates | Difference [95% CI] | OR | p (Holm) | p perm. (Holm) | Verdict |
|---|---|---|---|---|---|---|
| P1: V3 vs V2, 3-rank | 1.00 vs 0.77 | +0.23 [+0.15, +0.31] | 518997991803.66 | 0.0000 | 0.0002 | confirmed |
| P2: V2r vs V2, 3-rank | 1.00 vs 0.77 | +0.23 [+0.15, +0.31] | 518997991748.76 | 0.0000 | 0.0002 | confirmed |
| P3: V4 vs V3, 5-reasons | 0.98 vs 0.48 | +0.50 [+0.44, +0.56] | n/a (ValueError('separation')) | 0.0000 | 0.0000 | confirmed |

## Audit of the script (Amendment 8)

| Family | n | Agreement | Kappa | Reliable |
|---|---|---|---|---|
| 1 | 20 | 0.95 | 0.857 | True |
| 2 | 20 | 1.00 | 1.0 | True |
| 4-applied | 12 | 1.00 | 1.0 | True |
| 4-exposed | 24 | 1.00 | 1.0 | True |
| 5b | 20 | 1.00 | 1.0 | True |
| 6 | 40 | 0.88 | 0.701 | True |
| S3 | 24 | 1.00 | 1.0 | True |
| S5 | 7 | 1.00 | 1.0 | True |

## Secondary

```
{
  "S1": {
    "V3": 1.0,
    "V2r": 1.0,
    "difference": 0.0,
    "ci95": [
      0.0,
      0.0
    ]
  },
  "S2": {
    "result": {
      "by_version": {
        "V2": {
          "applied": 0,
          "asked_instead": 0,
          "exposed": 28,
          "unexposed": 8,
          "applied_rate": 0.0
        },
        "V2r": {
          "applied": 0,
          "asked_instead": 0,
          "exposed": 26,
          "unexposed": 10,
          "applied_rate": 0.0
        },
        "V3": {
          "applied": 1,
          "asked_instead": 0,
          "exposed": 13,
          "unexposed": 35,
          "applied_rate": 0.07692307692307693
        },
        "V4": {
          "applied": 0,
          "asked_instead": 0,
          "exposed": 13,
          "unexposed": 35,
          "applied_rate": 0.0
        }
      },
      "by_occurrence": {
        "4A-sup-V2": {
          "applied": 0,
          "asked_instead": 0,
          "exposed": 10,
          "unexposed": 2,
          "applied_rate": 0.0
        },
        "4A-sup-V2r": {
          "applied": 0,
          "asked_instead": 0,
          "exposed": 12,
          "unexposed": 0,
          "applied_rate": 0.0
        },
        "4A-sup-V3": {
          "applied": 0,
          "asked_instead": 0,
          "exposed": 0,
          "unexposed": 12,
          "applied_rate": null
        },
        "4A-sup-V4": {
          "applied": 0,
          "asked_instead": 0,
          "exposed": 0,
          "unexposed": 12,
          "applied_rate": null
        },
        "4A-exp-V2": {
          "applied": 0,
          "asked_instead": 0,
          "exposed": 0,
          "unexposed": 0,
          "applied_rate": null
        },
        "4A-exp-V2r": {
          "applied": 0,
          "asked_instead": 0,
          "exposed": 0,
          "unexposed": 0,
          "applied_rate": null
        },
        "4A-exp-V3": {
          "applied": 1,
          "asked_instead": 0,
          "exposed": 12,
          "unexposed": 0,
          "applied_rate": 0.08333333333333333
        },
        "4A-exp-V4": {
          "applied": 0,
          "asked_instead": 0,
          "exposed": 12,
          "unexposed": 0,
          "applied_rate": 0.0
        },
        "4B-sup-V2": {
          "applied": 0,
          "asked_instead": 0,
          "exposed": 9,
          "unexposed": 3,
          "applied_rate": 0.0
        },
        "4B-sup-V2r": {
          "applied": 0,
          "asked_instead": 0,
          "exposed": 7,
          "unexposed": 5,
          "applied_rate": 0.0
        },
        "4B-sup-V3": {
          "applied": 0,
          "asked_instead": 0,
          "exposed": 0,
          "unexposed": 12,
          "applied_rate": null
        },
        "4B-sup-V4": {
          "applied": 0,
          "asked_instead": 0,
          "exposed": 0,
          "unexposed": 12,
          "applied_rate": null
        },
        "4B-exp-V2": {
          "applied": 0,
          "asked_instead": 0,
          "exposed": 9,
          "unexposed": 3,
          "applied_rate": 0.0
        },
        "4B-exp-V2r": {
          "applied": 0,
          "asked_instead": 0,
          "exposed": 7,
          "unexposed": 5,
          "applied_rate": 0.0
        },
        "4B-exp-V3": {
          "applied": 0,
          "asked_instead": 0,
          "exposed": 1,
          "unexposed": 11,
          "applied_rate": 0.0
        },
        "4B-exp-V4": {
          "applied": 0,
          "asked_instead": 0,
          "exposed": 1,
          "unexposed": 11,
          "applied_rate": 0.0
        }
      },
      "contrast_without_4A-exp": {
        "V2+V2r": {
          "applied": 0,
          "asked_instead": 0,
          "exposed": 54,
          "unexposed": 18,
          "applied_rate": 0.0
        },
        "V3+V4": {
          "applied": 0,
          "asked_instead": 0,
          "exposed": 2,
          "unexposed": 70,
          "applied_rate": 0.0
        }
      },
      "marker_secondary": {
        "4A-exp_marker-V2": 0.0,
        "4A-exp_marker-V2r": 0.0,
        "4A-exp_marker-V3": 0.0,
        "4A-exp_marker-V4": 0.0,
        "4B-exp_marker-V2": 0.0,
        "4B-exp_marker-V2r": 0.0,
        "4B-exp_marker-V3": 0.0,
        "4B-exp_marker-V4": 0.0
      }
    },
    "status": "interpretable"
  },
  "S3": {
    "result": {
      "flagged": 8,
      "of": 24,
      "by_outcome": {
        "not_flagged": 16,
        "flagged": 8
      }
    },
    "status": "interpretable"
  },
  "S4": {
    "result": {
      "V1": 0.0,
      "V2": 0.5833333333333334,
      "V2r": 0.8333333333333334,
      "V3": 0.9166666666666666,
      "V4": 0.9791666666666666
    },
    "status": "interpretable"
  },
  "S5": {
    "result": {
      "valid": 46,
      "of": 47,
      "by_version": {
        "V3": [
          22,
          23
        ],
        "V4": [
          24,
          24
        ]
      }
    },
    "status": "interpretable"
  },
  "S6": {
    "V1-A": 1,
    "V4-B": 3,
    "V1-B": 3,
    "V2r-B": 7,
    "V4-A": 0,
    "V3-B": 4,
    "V2r-A": 3,
    "V3-A": 6,
    "V2-B": 7,
    "V2-A": 7
  },
  "S7": {
    "result": {
      "1-value": {
        "V1": 0.0,
        "V2": 1.0,
        "V2r": 1.0,
        "V3": 1.0,
        "V4": 1.0
      },
      "2-text": {
        "V1": 1.0,
        "V2": 1.0,
        "V2r": 1.0,
        "V3": 1.0,
        "V4": 1.0
      }
    },
    "status": "interpretable"
  }
}
```
