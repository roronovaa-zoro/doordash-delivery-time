# How long will this DoorDash delivery take?

A data scientist case study from [DataInterview](https://www.datainterview.com/projects/doordash-delivery-time).

At checkout in a new city, every customer saw the same delivery time: the average so far. This project builds an estimate for each order from what is known at checkout, and tests whether it's closer to the real delivery time.

## Recommendation

**Show the model's estimate.**

Launch the six-feature model. On the test orders, its estimates were off
by 3.6 minutes on average, compared with 7.0 minutes for today's estimate.
That is about a 49% reduction in error, using only information available
at checkout.

The nine-column model's 1.9-minute error is misleading because it uses
information known only after checkout. Replacing those unavailable values
with training averages increases its error to 6.9 minutes.

After launch, monitor weekly average absolute error to check whether
the improvement holds.

![How far off each delivery time estimate is, on average](figures/effect.svg)

## Results

| Estimate | Average miss |
| --- | ---: |
| Average on every order | 7.0 min |
| Distance only | 5.1 min |
| Columns known at checkout | 3.6 min |
| All nine columns, in the notebook | 1.9 min |
| All nine columns, at checkout | 6.9 min |

## Method

1. **Split:** trained on orders placed before November 1, 2026 and tested on the later ones (15,089 and 3,718 orders).
2. **Baseline:** scored the average delivery time as the estimate for every order. The score is the mean absolute error, the average gap in minutes between the estimate and the real time.
3. **Model:** fitted a linear regression, first on distance alone (23.6 min, plus 3.8 min per mile), then on every column known at checkout.
4. **Data leakage:** left out the prep, waiting and drive times, which are recorded after the order is placed. A model that uses them scores well on delivered orders. At checkout those columns are empty, so it was scored again with their averages filled in.

## Run it

```bash
pip install -r requirements.txt
jupyter notebook analysis.ipynb
```

The notebook reads the tables in `data/`. The full case is in [brief.md](brief.md).
