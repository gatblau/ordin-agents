# The input file for `simulate.py`

The script reads CSV or JSON, both of which Python's standard library can read. A register kept as YAML is converted to one of them first, copying each field by name. The script decides by the first character: a file starting with `[` or `{` is JSON, anything else is CSV. A `-` in place of the file name reads standard input.

## Fields

| Field | Required | Meaning |
|---|---|---|
| `id` | yes | The risk's identifier from the register, unique in the file. |
| `title` | no | A short name, shown in the inputs table. |
| `freq_min`, `freq_likely`, `freq_max` | yes | Loss events per period: minimum, most likely, maximum. A rate below 1 is allowed (0.1 is one event in ten periods). |
| `loss_min`, `loss_likely`, `loss_max` | yes | Loss per event, in the unit of the inputs. For a lognormal loss, the minimum and maximum are the 5th and 95th percentiles. |
| `loss_shape` | no | `pert` (the default) or `lognormal`. |
| `source` | yes | The cited dataset, or the estimator's name, role and the date of the estimate. |

All six figures are numbers of zero or more, with minimum ≤ most likely ≤ maximum. A lognormal loss needs a minimum above zero. Numbers carry no currency symbol and no thousands separator; the unit is stated in the quantification, never in the file.

JSON is a list of objects with the same field names, or an object whose `risks` field holds that list. Numbers may be written as numbers or as strings.

## Refusals

The script refuses the whole input, exits with status 1 and names the row when a row has no `id`, repeats an `id`, has no `source`, misses a figure, holds something that is not a number, breaks the order of minimum, most likely and maximum, or names an unknown shape. A refusal is fixed at its source: the estimator gives the range, or the dataset is cited. A row is never dropped, and a source is never made up, to get a run through.

## Example

```
id,title,freq_min,freq_likely,freq_max,loss_min,loss_likely,loss_max,loss_shape,source
RSK-002,Warehouse system outage during a sales peak,0.5,1,3,5000,20000,80000,pert,"Outage log 2023 to 2025, three outages"
```

The skill's folder holds `sample-risks.csv`, three invented risks for an invented online shop, for trying the script.
