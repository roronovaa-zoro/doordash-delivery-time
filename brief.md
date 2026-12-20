# Can we show a better delivery time?

## Background

When a customer is at checkout, we show how long the delivery will take. They use that number to decide whether to order, and they plan their evening around it.

We opened in a new city on September 1, 2026. There was no history to learn from, so checkout has shown the same time on every order: the average of the city's deliveries so far. A restaurant around the corner gets the same estimate as one across town, and customers have noticed.

By now we have 11 weeks of delivered orders.

## The question

Build a model that estimates the delivery time of each order, and find out how far off it is. **Should checkout show the model's estimate instead of the average?**

The data runs until November 15, 2026.

## The data

| File | What's in it |
| --- | --- |
| `orders.csv` | One row per delivered order, from September 1 to November 15, 2026. |

## What to hand in

1. **Your notebook**, with the model and its score. It should run from top to bottom.
2. **A short memo** to the product lead: your decision, how far off the new estimate is compared with today's, and one thing to watch after launch.

## What we look for

- You score today's estimate first, so there is something to compare with.
- You test the model on orders it has not seen.
- The model only uses what we know when the customer is at checkout.
